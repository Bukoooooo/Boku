"""Flatten a private relation-pair audit into source-row review records.

The output contains row locators and SHA-256 identifiers only, never lexical forms.
Hashes are linkage identifiers, not anonymization. Keep generated JSONL private.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Any

try:
    from .safe_output_path import ensure_distinct_output_path
except ImportError:  # pragma: no cover - direct script execution
    from safe_output_path import ensure_distinct_output_path

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID


_SHA1 = re.compile(r"^[0-9a-f]{40}$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ROW_LOCATOR = re.compile(r"^row:([1-9][0-9]*)$")
_SOURCE_PATH_KEYS = {
    "morphynet": "morphynet",
    "unimorph": "unimorph_derivations",
    "fixie": "fixie_derivations",
}
_ALLOWED_PAIR_KEYS = {"pair_hash", "reason_codes", "sources", "status"}
_ALLOWED_SOURCE_KEYS = {"row_locators", "source_record_hashes"}


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=_reject_duplicate_keys)


def _safe_relative_source_path(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value or len(value) > 1024:
        raise ValueError(f"{label} must be a non-empty relative path")
    if any(ord(char) < 32 for char in value):
        raise ValueError(f"{label} contains control characters")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"{label} must be a safe relative path")
    return value


def flatten_relation_queue(lineage: dict[str, Any], queue: dict[str, Any],
                           snapshot_digest_index: dict[str, str] | None = None,
                           dataset_version_index: dict[str, str] | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Return source-row queue records and a privacy-safe aggregate summary."""
    if not isinstance(lineage, dict) or not isinstance(queue, dict):
        raise ValueError("lineage and queue must be JSON objects")
    if set(queue) - {"items", "note", "source_revision"}:
        raise ValueError("queue contains unexpected top-level fields")
    if "note" in queue and not isinstance(queue["note"], str):
        raise ValueError("queue note must be text")

    revision = lineage.get("source_revision")
    if not isinstance(revision, str) or not _SHA1.fullmatch(revision):
        raise ValueError("lineage source_revision must be a 40-character Git SHA")
    if queue.get("source_revision") != revision:
        raise ValueError("queue and lineage source_revision do not match")

    source_paths: dict[str, str] = {}
    for source_key, lineage_key in _SOURCE_PATH_KEYS.items():
        source_meta = lineage.get(lineage_key)
        if not isinstance(source_meta, dict):
            raise ValueError(f"lineage is missing {lineage_key}")
        source_paths[source_key] = _safe_relative_source_path(source_meta.get("path"), f"{lineage_key}.path")

    items = queue.get("items")
    if not isinstance(items, list):
        raise ValueError("queue items must be a list")

    records: list[dict[str, Any]] = []
    identities: set[tuple[str, str, str, str]] = set()
    source_counts: Counter[str] = Counter()
    source_files: set[str] = set()
    multi_source_pairs = 0
    reason_signatures: set[str] = set()

    for index, pair in enumerate(items):
        if not isinstance(pair, dict) or set(pair) != _ALLOWED_PAIR_KEYS:
            raise ValueError(f"queue item {index} has unexpected or missing fields")
        pair_hash = pair.get("pair_hash")
        if not isinstance(pair_hash, str) or not _SHA256.fullmatch(pair_hash):
            raise ValueError(f"queue item {index} has an invalid pair_hash")
        reasons = pair.get("reason_codes")
        if not isinstance(reasons, list) or not reasons or any(not isinstance(x, str) or not x or len(x) > 128 for x in reasons):
            raise ValueError(f"queue item {index} has invalid reason_codes")
        normalized_reasons = sorted(set(reasons))
        reason_signatures.add("|".join(normalized_reasons))
        if pair.get("status") != "needs_review":
            raise ValueError(f"queue item {index} is not marked needs_review")

        sources = pair.get("sources")
        if not isinstance(sources, dict) or not sources:
            raise ValueError(f"queue item {index} has no sources")
        unknown_sources = set(sources) - set(source_paths)
        if unknown_sources:
            raise ValueError(f"queue item {index} has unknown sources")
        pair_nonempty_sources = 0
        for source_key, source_meta in sources.items():
            if not isinstance(source_meta, dict) or set(source_meta) != _ALLOWED_SOURCE_KEYS:
                raise ValueError(f"queue item {index} has invalid {source_key} metadata")
            locators = source_meta.get("row_locators")
            hashes = source_meta.get("source_record_hashes")
            if not isinstance(locators, list) or not isinstance(hashes, list):
                raise ValueError(f"queue item {index} has invalid {source_key} row metadata")
            if len(locators) != len(hashes):
                raise ValueError(f"queue item {index} has mismatched {source_key} locator/hash counts")
            if locators:
                pair_nonempty_sources += 1

            source_file = source_paths[source_key]
            for locator, source_hash in zip(locators, hashes):
                if not isinstance(locator, str) or not _ROW_LOCATOR.fullmatch(locator):
                    raise ValueError(f"queue item {index} has an invalid {source_key} row locator")
                if not isinstance(source_hash, str) or not _SHA256.fullmatch(source_hash):
                    raise ValueError(f"queue item {index} has an invalid {source_key} source hash")
                identity = (source_key, revision, source_file, locator)
                if identity in identities:
                    raise ValueError(f"duplicate source-row identity for {source_key} {locator}")
                identities.add(identity)
                record = {
                    "dataset_id": source_key,
                    "dataset_version": revision,
                    "transformation_id": TRANSFORMATION_ID,
                    "source_file": source_file,
                    "source_record_locator": locator,
                    "source_record_hash": source_hash,
                    "transformation_id": TRANSFORMATION_ID,
                    "review_group_hash": pair_hash,
                    "reasons": normalized_reasons,
                    "status": "needs_review",
                }
                if snapshot_digest_index is not None:
                    snapshot_digest = snapshot_digest_index.get(source_key)
                    if snapshot_digest is None:
                        raise ValueError(f"no pinned source snapshot digest for {source_key}")
                    record["source_snapshot_sha256"] = snapshot_digest
                if dataset_version_index is not None:
                    expected_version = dataset_version_index.get(source_key)
                    if expected_version is None or revision != expected_version:
                        raise ValueError(f"source revision does not match pinned dataset version for {source_key}")
                records.append(record)
                source_counts[source_key] += 1
                source_files.add(source_file)
        if pair_nonempty_sources == 0:
            raise ValueError(f"queue item {index} has no source-row locators")
        if pair_nonempty_sources > 1:
            multi_source_pairs += 1

    summary = {
        "pair_review_items": len(items),
        "source_row_review_records": len(records),
        "source_row_records_by_dataset": dict(sorted(source_counts.items())),
        "source_file_count": len(source_files),
        "multi_source_pair_items": multi_source_pairs,
        "reason_group_count": len(reason_signatures),
        "source_row_identities_unique": len(identities) == len(records),
        "raw_lexical_fields_exported": False,
        "group_hashes_exported_to_private_queue": True,
    }
    return records, summary


def write_jsonl_exclusive(output: str | Path, records: list[dict[str, Any]], protected: list[str | Path]) -> Path:
    raw_output_path = Path(output)
    if raw_output_path.is_symlink():
        raise ValueError("refusing to write through a symlink output path")
    output_path = ensure_distinct_output_path(raw_output_path, protected)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists() or output_path.is_symlink():
        raise FileExistsError(f"refusing to overwrite existing output: {output_path}")

    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    descriptor = os.open(output_path, flags, 0o600)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            for record in records:
                handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    except Exception:
        try:
            output_path.unlink(missing_ok=True)
        finally:
            raise
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Flatten a private relation audit queue into private source-row review records.")
    parser.add_argument("--lineage", required=True, help="Path to relation-lineage.json")
    parser.add_argument("--queue", required=True, help="Path to relation-review-queue.json")
    parser.add_argument("--output", required=True, help="New private JSONL output path; existing files are never overwritten")
    parser.add_argument("--manifest", default="data/research/dataset_source_manifest_2026-12-12.json")
    args = parser.parse_args()

    lineage_path = Path(args.lineage)
    queue_path = Path(args.queue)
    lineage = load_json(lineage_path)
    queue = load_json(queue_path)
    manifest = load_json(args.manifest)
    if lineage.get("source_revision") != manifest["snapshot"]["revision"]:
        parser.error("lineage source_revision does not match pinned source manifest revision")
    snapshot_digest_index = build_snapshot_digest_index(manifest)
    dataset_version_index = build_dataset_version_index(manifest)
    records, summary = flatten_relation_queue(lineage, queue, snapshot_digest_index, dataset_version_index)
    write_jsonl_exclusive(args.output, records, [lineage_path, queue_path, args.manifest])
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
