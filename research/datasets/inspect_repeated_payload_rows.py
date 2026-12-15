#!/usr/bin/env python3
"""Build a small, source-verified repeated-payload sample for private human review.

Raw lexical source rows are written only to a versioned private Hugging Face packet.
The public summary contains aggregate counts only. No decision is made by this tool.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import tempfile
from collections import defaultdict
from pathlib import Path
import sys

# Running this file directly sets sys.path[0] to research/datasets, not the
# repository root. Add the root so the package imports below work in Actions.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download

from research.datasets.build_candidate_graph import canonical, edge_identity
from research.datasets.normalize_etymology_db import (
    COLUMNS as ETYMOLOGY_COLUMNS,
    UPSTREAM_COMMIT as ETYMOLOGY_COMMIT,
    download_verified as download_etymology_source,
)

PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_BRANCH = "research-repeated-payload-review-2026-12-15"
UNIMORPH_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
UNIMORPH_FILE = "UniMorph/eng-master/eng"
ETYMOLOGY_FILE = "upstream:etymology-db.parquet"
SOURCES = {
    "etymology_db": {
        "source_file": ETYMOLOGY_FILE,
        "licence": "CC-BY-SA-3.0",
        "attribution": "Etymology-DB project; Wiktionary-derived data",
    },
    "unimorph": {
        "source_file": UNIMORPH_FILE,
        "licence": "CC-BY-SA-3.0",
        "attribution": "UniMorph English repository and source attribution in its README",
    },
}


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def parse_locator(value: str) -> int:
    if not isinstance(value, str) or not value.startswith("row:"):
        raise ValueError("Unsupported source locator in repeated-payload group.")
    try:
        row_no = int(value[4:])
    except ValueError as error:
        raise ValueError("Invalid source locator in repeated-payload group.") from error
    if row_no < 1:
        raise ValueError("Source row locators must be one-based.")
    return row_no


def collect_repeated_groups(assertion_paths: list[str]) -> list[dict]:
    groups: dict[tuple, dict] = {}
    for path in assertion_paths:
        with Path(path).open(encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                assertion = json.loads(line)
                source = assertion.get("source") or {}
                dataset_id = source.get("dataset_id")
                if dataset_id not in SOURCES:
                    continue
                if source.get("source_file") != SOURCES[dataset_id]["source_file"]:
                    continue
                identity = edge_identity(assertion)
                if identity is None:
                    continue
                version = source.get("dataset_version")
                source_hash = source.get("source_record_hash")
                locator = source.get("source_record_locator")
                if not version or not source_hash or not locator:
                    raise ValueError("A repeated-payload assertion is missing provenance.")
                edge_id = sha256_text(canonical(identity))
                key = (dataset_id, version, source["source_file"], edge_id, source_hash)
                item = groups.setdefault(key, {
                    "dataset_id": dataset_id,
                    "dataset_version": version,
                    "source_file": source["source_file"],
                    "edge_id": edge_id,
                    "source_record_hash": source_hash,
                    "locators": set(),
                })
                item["locators"].add(locator)
    result = []
    for item in groups.values():
        if len(item["locators"]) > 1:
            result.append({
                **{key: value for key, value in item.items() if key != "locators"},
                "locators": sorted(item["locators"], key=parse_locator),
                "multiplicity": len(item["locators"]),
            })
    return result


def _sample_order(group: dict) -> str:
    return sha256_text(group["edge_id"] + "|" + group["source_record_hash"])


def select_groups(groups: list[dict], limit: int = 20) -> list[dict]:
    if limit < 1:
        raise ValueError("Sample limit must be positive.")
    selected = []
    for dataset_id in sorted(SOURCES):
        source_groups = [g for g in groups if g["dataset_id"] == dataset_id]
        if not source_groups:
            continue
        high_multiplicity = sorted(
            (g for g in source_groups if g["multiplicity"] >= 3),
            key=_sample_order,
        )
        pairs = sorted(
            (g for g in source_groups if g["multiplicity"] == 2),
            key=_sample_order,
        )
        high_slots = min(len(high_multiplicity), max(1, limit // 5))
        chosen = high_multiplicity[:high_slots] + pairs[: max(0, limit - high_slots)]
        if len(chosen) < limit:
            chosen_keys = {(g["edge_id"], g["source_record_hash"]) for g in chosen}
            remaining = [
                g for g in sorted(source_groups, key=_sample_order)
                if (g["edge_id"], g["source_record_hash"]) not in chosen_keys
            ]
            chosen.extend(remaining[: limit - len(chosen)])
        selected.extend(chosen[:limit])
    return selected


def resolve_unimorph_rows(path: str, groups: list[dict]) -> dict[tuple, dict]:
    requested = {}
    for group in groups:
        if group["dataset_id"] != "unimorph":
            continue
        for locator in group["locators"]:
            requested[parse_locator(locator)] = group["source_record_hash"]
    found = {}
    with Path(path).open(encoding="utf-8", errors="replace", newline="") as handle:
        for row_no, row in enumerate(csv.reader(handle, delimiter="\t"), 1):
            expected = requested.get(row_no)
            if expected is None:
                continue
            raw = "\t".join(row)
            actual = sha256_text(raw)
            if actual != expected:
                raise ValueError("A selected UniMorph source row failed its pinned source-record hash check.")
            if len(row) != 3:
                raise ValueError("A selected UniMorph row does not match the audited three-field format.")
            found[row_no] = {
                "source_record_locator": f"row:{row_no}",
                "source_record_hash": actual,
                "record": {"lemma": row[0], "form": row[1], "features": row[2]},
                "raw_tsv": raw,
            }
    if set(requested) != set(found):
        raise ValueError("One or more selected UniMorph source rows could not be resolved.")
    return found


def etymology_record_hash(record: dict) -> str:
    raw = json.dumps(record, ensure_ascii=False, default=str, sort_keys=True)
    return sha256_text(raw)


def resolve_etymology_rows(path: str, groups: list[dict]) -> dict[int, dict]:
    requested = {}
    for group in groups:
        if group["dataset_id"] != "etymology_db":
            continue
        for locator in group["locators"]:
            requested[parse_locator(locator)] = group["source_record_hash"]
    found = {}
    parquet = pq.ParquetFile(path)
    row_no = 0
    for batch in parquet.iter_batches(batch_size=50000, columns=ETYMOLOGY_COLUMNS):
        columns = batch.to_pydict()
        for values in zip(*(columns[column] for column in ETYMOLOGY_COLUMNS)):
            row_no += 1
            expected = requested.get(row_no)
            if expected is None:
                continue
            record = dict(zip(ETYMOLOGY_COLUMNS, values))
            actual = etymology_record_hash(record)
            if actual != expected:
                raise ValueError("A selected Etymology-DB source row failed its pinned source-record hash check.")
            found[row_no] = {
                "source_record_locator": f"row:{row_no}",
                "source_record_hash": actual,
                "record": record,
            }
    if set(requested) != set(found):
        raise ValueError("One or more selected Etymology-DB source rows could not be resolved.")
    return found


def assemble_private_packet(groups: list[dict], unimorph_rows: dict, etymology_rows: dict) -> dict:
    packet_groups = []
    for group in groups:
        if group["dataset_id"] == "unimorph":
            row_map = unimorph_rows
        else:
            row_map = etymology_rows
        records = []
        for locator in group["locators"]:
            row_no = parse_locator(locator)
            if row_no not in row_map:
                raise ValueError("A selected source row is missing from the private review packet.")
            records.append(row_map[row_no])
        packet_groups.append({
            "dataset_id": group["dataset_id"],
            "dataset_version": group["dataset_version"],
            "source_file": group["source_file"],
            "edge_id": group["edge_id"],
            "source_record_hash": group["source_record_hash"],
            "multiplicity": group["multiplicity"],
            "review_status": "needs_review",
            "decision": None,
            "source_records": records,
        })
    return {
        "schema_version": "1.0.0",
        "packet_type": "private_repeated_source_payload_review",
        "purpose": "Human inspection of repeated source payload rows; no deduplication or linguistic decision is implied.",
        "sources": {
            dataset_id: {
                **metadata,
                "dataset_version": (
                    ETYMOLOGY_COMMIT if dataset_id == "etymology_db" else UNIMORPH_REVISION
                ),
            }
            for dataset_id, metadata in SOURCES.items()
        },
        "groups": packet_groups,
    }


def public_summary(groups: list[dict], selected: list[dict], verified_rows: int) -> dict:
    by_source = {}
    for dataset_id in sorted(SOURCES):
        all_source = [g for g in groups if g["dataset_id"] == dataset_id]
        chosen = [g for g in selected if g["dataset_id"] == dataset_id]
        by_source[dataset_id] = {
            "repeated_payload_groups_detected": len(all_source),
            "groups_selected_for_private_review": len(chosen),
            "rows_selected_for_private_review": sum(g["multiplicity"] for g in chosen),
            "selected_pair_groups": sum(g["multiplicity"] == 2 for g in chosen),
            "selected_three_or_more_groups": sum(g["multiplicity"] >= 3 for g in chosen),
        }
    return {
        "schema_version": "1.0.0",
        "report_type": "aggregate_only_repeated_payload_row_review",
        "private_packet_created": True,
        "private_source_rows_hash_verified": verified_rows,
        "raw_lexical_values_in_public_report": False,
        "source_hashes_or_row_locators_in_public_report": False,
        "automatic_decisions": 0,
        "by_source": by_source,
    }


def publish_private_packet(packet_path: Path, token: str, commit_sha: str) -> dict:
    api = HfApi(token=token)
    api.create_branch(
        repo_id=PRIVATE_REPO,
        repo_type="dataset",
        branch=PRIVATE_BRANCH,
        revision=UNIMORPH_REVISION,
        exist_ok=True,
    )
    remote_path = f"review-queues/repeated-payload-row-sample-{commit_sha}.json"
    payload_bytes = packet_path.read_bytes()
    if api.file_exists(
        repo_id=PRIVATE_REPO,
        repo_type="dataset",
        filename=remote_path,
        revision=PRIVATE_BRANCH,
    ):
        existing = hf_hub_download(
            repo_id=PRIVATE_REPO,
            repo_type="dataset",
            filename=remote_path,
            revision=PRIVATE_BRANCH,
            token=token,
            force_download=True,
        )
        if Path(existing).read_bytes() != payload_bytes:
            raise RuntimeError("A different private repeated-payload packet already exists at this versioned path.")
        status = "already_published_identical"
    else:
        api.upload_file(
            path_or_fileobj=packet_path,
            path_in_repo=remote_path,
            repo_id=PRIVATE_REPO,
            repo_type="dataset",
            revision=PRIVATE_BRANCH,
            commit_message="Publish private repeated-payload source-row sample",
            token=token,
        )
        status = "published"
    verified = hf_hub_download(
        repo_id=PRIVATE_REPO,
        repo_type="dataset",
        filename=remote_path,
        revision=PRIVATE_BRANCH,
        token=token,
        force_download=True,
    )
    if Path(verified).read_bytes() != payload_bytes:
        raise RuntimeError("Private repeated-payload packet failed byte verification.")
    return {
        "status": status,
        "private_repository": PRIVATE_REPO,
        "private_branch": PRIVATE_BRANCH,
        "private_path": remote_path,
        "packet_bytes": len(payload_bytes),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--general-jsonl", required=True)
    parser.add_argument("--etymology-jsonl", required=True)
    parser.add_argument("--output-dir", default="private-repeated-payload-row-audit")
    parser.add_argument("--max-groups-per-source", type=int, default=20)
    args = parser.parse_args()

    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is not configured.")
    commit_sha = os.environ.get("GITHUB_SHA", "manual")
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    packet_path = output_dir / "private-review-packet.json"
    etymology_path = None
    unimorph_path = None

    try:
        groups = collect_repeated_groups([args.general_jsonl, args.etymology_jsonl])
        selected = select_groups(groups, args.max_groups_per_source)
        if not selected:
            raise RuntimeError("No repeated payload groups were available for private source-row review.")
        etymology_path, etymology_sha, _ = download_etymology_source()
        if etymology_sha != "8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1":
            raise RuntimeError("Pinned Etymology-DB source checksum changed.")
        unimorph_path = hf_hub_download(
            repo_id=PRIVATE_REPO,
            repo_type="dataset",
            filename=UNIMORPH_FILE,
            revision=UNIMORPH_REVISION,
            token=token,
        )
        unimorph_rows = resolve_unimorph_rows(unimorph_path, selected)
        etymology_rows = resolve_etymology_rows(etymology_path, selected)
        verified_rows = len(unimorph_rows) + len(etymology_rows)
        packet = assemble_private_packet(selected, unimorph_rows, etymology_rows)
        packet_path.write_text(
            json.dumps(packet, ensure_ascii=False, indent=2, default=str) + "\n",
            encoding="utf-8",
        )
        publish_result = publish_private_packet(packet_path, token, commit_sha)
        summary = public_summary(groups, selected, verified_rows)
        summary["private_packet_byte_verified"] = True
        summary["private_packet_review_status"] = "needs_review"
        summary["source_checksum_verified"] = {
            "etymology_db": True,
            "unimorph": True,
        }
        output_json = output_dir / "summary.json"
        output_md = output_dir / "summary.md"
        output_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        lines = [
            "# Repeated source-payload private row review",
            "",
            "- Private source rows were hash-verified and uploaded to the private review repository.",
            "- Public report contains aggregate counts only; no words, hashes or row locators.",
            "- All selected groups remain pending human review; no rows were merged or removed.",
            "",
            "| Dataset | Groups found | Groups sampled | Rows sampled | Pair groups | 3+ groups |",
            "|---|---:|---:|---:|---:|---:|",
        ]
        for dataset_id, row in summary["by_source"].items():
            lines.append(
                f"| {dataset_id} | {row['repeated_payload_groups_detected']:,} | "
                f"{row['groups_selected_for_private_review']:,} | "
                f"{row['rows_selected_for_private_review']:,} | "
                f"{row['selected_pair_groups']:,} | {row['selected_three_or_more_groups']:,} |"
            )
        lines += [
            "",
            f"- Hash-verified private source rows: {verified_rows:,}",
            f"- Private packet bytes: {publish_result['packet_bytes']:,}",
            "- Automatic decisions: 0",
        ]
        output_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(json.dumps(summary, indent=2))
        print(json.dumps({
            "private_packet_status": publish_result["status"],
            "private_repository": publish_result["private_repository"],
            "private_branch": publish_result["private_branch"],
            "private_packet_byte_verified": True,
        }, indent=2))
    finally:
        packet_path.unlink(missing_ok=True)
        if etymology_path:
            Path(etymology_path).unlink(missing_ok=True)
        if unimorph_path:
            Path(unimorph_path).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
