#!/usr/bin/env python3
"""Prepare private, locator/hash-only human-review batches from local queue exports.

The input queue and output batches must stay in the controlled review environment.
This tool never copies arbitrary queue fields or source payloads into its outputs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

try:
    from research.datasets.safe_output_path import ensure_distinct_output_paths
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_paths


HEX64 = re.compile(r"^[a-f0-9]{64}$")


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def load_items(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        parsed = None
    if isinstance(parsed, dict):
        if "items" in parsed:
            items = parsed.get("items")
            if not isinstance(items, list):
                raise ValueError("JSON queue object items field must be an array")
        elif "source_record_locator" in parsed:
            # A one-record JSONL file is also valid JSON as a whole.
            items = [parsed]
        else:
            raise ValueError("JSON queue object must contain an items array or one queue record")
    elif isinstance(parsed, list):
        items = parsed
    else:
        items = []
        for line_number, line in enumerate(text.splitlines(), start=1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON on line {line_number}") from exc
            items.append(item)
    if any(not isinstance(item, dict) for item in items):
        raise ValueError("every queue item must be a JSON object")
    return items


def reason_signature(item: dict[str, Any]) -> str:
    explicit = item.get("reason_code")
    if isinstance(explicit, str) and explicit.strip():
        label = explicit.strip()
    else:
        reasons = item.get("reasons")
        if isinstance(reasons, list):
            labels = sorted({str(x).strip() for x in reasons if str(x).strip()})
            label = "|".join(labels)
        else:
            label = str(item.get("reason") or item.get("reason_category") or "unclassified").strip()
    return digest(label or "unclassified")


def normalize_item(item: dict[str, Any], default_dataset: str | None,
                   default_version: str | None) -> dict[str, str]:
    dataset = item.get("dataset_id") or default_dataset
    version = item.get("dataset_version") or default_version
    source_file = item.get("source_file")
    locator = item.get("source_record_locator")
    record_hash = item.get("source_record_hash")
    if not all(isinstance(x, str) and x.strip()
               for x in (dataset, version, source_file, locator, record_hash)):
        raise ValueError("queue item is missing dataset/version/file/locator/hash metadata")
    if not HEX64.fullmatch(record_hash):
        raise ValueError("queue item contains a non-SHA-256 source_record_hash")
    tier = item.get("tier")
    status = item.get("status") or "needs_review"
    result = {
        "dataset_id": dataset,
        "dataset_version": version,
        "source_file": source_file,
        "source_record_locator": locator,
        "source_record_hash": record_hash,
        "reason_bucket": reason_signature(item),
        "status": str(status),
    }
    if isinstance(tier, str) and tier:
        result["tier"] = tier
    return result


def prepare_batches(items: list[dict[str, Any]], batch_size: int,
                    default_dataset: str | None = None,
                    default_version: str | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if not 1 <= batch_size <= 50:
        raise ValueError("batch size must be between 1 and 50")
    groups: dict[tuple[str, ...], list[dict[str, str]]] = defaultdict(list)
    seen: set[tuple[str, str, str, str, str]] = set()
    for raw in items:
        item = normalize_item(raw, default_dataset, default_version)
        identity = (item["dataset_id"], item["dataset_version"], item["source_file"],
                    item["source_record_locator"], item["source_record_hash"])
        if identity in seen:
            raise ValueError("duplicate source-row identity in input queue")
        seen.add(identity)
        key = (item["dataset_id"], item["dataset_version"], item["source_file"],
               item["reason_bucket"], item.get("tier", ""))
        groups[key].append(item)

    batches: list[dict[str, Any]] = []
    batch_number = 0
    group_summary = []
    for key in sorted(groups):
        records = sorted(groups[key], key=lambda x: (
            x["source_record_locator"], x["source_record_hash"]))
        for offset in range(0, len(records), batch_size):
            chunk = records[offset:offset + batch_size]
            batch_number += 1
            batch_id = "BATCH-" + digest("|".join(key) + f"|{offset}")[:16].upper()
            batches.append({"batch_id": batch_id, "items": [
                {**record, "batch_id": batch_id} for record in chunk
            ]})
            group_summary.append({
                "batch_id": batch_id,
                "dataset_id": key[0],
                "dataset_version": key[1],
                "source_file": key[2],
                "reason_bucket": key[3],
                "tier": key[4] or None,
                "item_count": len(chunk),
            })
    manifest = {
        "schema_version": "1.0.0",
        "input_queue_items": len(items),
        "distinct_source_rows": len(seen),
        "batch_count": len(batches),
        "batch_size_limit": batch_size,
        "reason_bucket_count": len({key[3] for key in groups}),
        "dataset_file_reason_groups": len(groups),
        "batches": group_summary,
        "raw_source_payloads_exported": False,
        "lexical_forms_or_definitions_exported": False,
        "source_record_locators_in_manifest": False,
        "source_record_hashes_in_manifest": False,
        "automatic_decisions_made": False,
    }
    return batches, manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queue", type=Path, help="Local JSON, JSONL, or {items:[...]} queue export")
    parser.add_argument("--output-dir", type=Path, required=True,
                        help="New private output directory; it must not already exist")
    parser.add_argument("--batch-size", type=int, default=50)
    parser.add_argument("--dataset-id", help="Fallback for queue formats without dataset_id")
    parser.add_argument("--dataset-version", help="Fallback for queue formats without dataset_version")
    args = parser.parse_args()

    if args.output_dir.exists():
        parser.error("--output-dir must be a new directory; refusing to overwrite existing files")
    try:
        items = load_items(args.queue)
        batches, manifest = prepare_batches(items, args.batch_size,
                                            args.dataset_id, args.dataset_version)
        planned = [args.output_dir / f"batch-{i:04d}.jsonl"
                   for i in range(1, len(batches) + 1)]
        manifest_path = args.output_dir / "manifest.json"
        ensure_distinct_output_paths([*planned, manifest_path], [args.queue])
        args.output_dir.mkdir(parents=True, exist_ok=False)
        for path, batch in zip(planned, batches):
            with path.open("x", encoding="utf-8") as handle:
                for item in batch["items"]:
                    handle.write(json.dumps(item, sort_keys=True) + "\n")
        with manifest_path.open("x", encoding="utf-8") as handle:
            json.dump(manifest, handle, indent=2, sort_keys=True)
            handle.write("\n")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
