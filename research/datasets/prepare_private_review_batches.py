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
import shutil
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

try:
    from research.datasets.safe_output_path import ensure_distinct_output_paths
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_paths

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID


HEX64 = re.compile(r"^[a-f0-9]{64}$")
ALLOWED_STATUSES = {"needs_review", "pending", "unreviewed"}
MAX_METADATA_LENGTHS = {
    "dataset_id": 128,
    "dataset_version": 256,
    "transformation_id": 128,
    "source_file": 512,
    "source_record_locator": 1024,
    "tier": 64,
    "status": 32,
}


def reject_duplicate_json_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Reject ambiguous JSON objects instead of silently keeping the last key."""
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key in queue input")
        result[key] = value
    return result


def strict_json_loads(value: str) -> Any:
    return json.loads(value, object_pairs_hook=reject_duplicate_json_keys)


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def load_items(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    try:
        parsed = strict_json_loads(text)
    except json.JSONDecodeError:
        parsed = None
    if isinstance(parsed, dict):
        if "items" in parsed:
            items = parsed.get("items")
            if not isinstance(items, list):
                raise ValueError("JSON queue object items field must be an array")
        elif "source_record_locator" in parsed:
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
                item = strict_json_loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON on line {line_number}") from exc
            items.append(item)
    if any(not isinstance(item, dict) for item in items):
        raise ValueError("every queue item must be a JSON object")
    return items


def _metadata(value: Any, field: str, fallback: str | None = None) -> str:
    if value is None or value == "":
        value = fallback
    limit = MAX_METADATA_LENGTHS[field]
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"queue item has invalid {field} metadata")
    if any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError(f"queue item has invalid {field} metadata")
    return value.strip()


def reason_signature(item: dict[str, Any]) -> str:
    explicit = item.get("reason_code")
    if "reason_code" in item:
        if not isinstance(explicit, str) or not explicit.strip():
            raise ValueError("queue item contains invalid reason metadata")
        label = explicit.strip()
    else:
        reasons = item.get("reasons")
        if isinstance(reasons, list):
            if any(not isinstance(x, str) or not x.strip() for x in reasons):
                raise ValueError("queue item contains invalid reason metadata")
            label = "|".join(sorted(set(x.strip() for x in reasons)))
        else:
            fallback = item.get("reason") or item.get("reason_category") or "unclassified"
            if not isinstance(fallback, str):
                raise ValueError("queue item contains invalid reason metadata")
            label = fallback.strip()
    if not label or len(label) > 512 or any(ord(c) < 32 for c in label):
        raise ValueError("queue item contains invalid reason metadata")
    return digest(label)


def normalize_item(item: dict[str, Any], default_dataset: str | None,
                   default_version: str | None,
                   snapshot_digest_index: dict[str, str] | None = None,
                   dataset_version_index: dict[str, str] | None = None) -> dict[str, str]:
    dataset = _metadata(item.get("dataset_id"), "dataset_id", default_dataset)
    version = _metadata(item.get("dataset_version"), "dataset_version", default_version)
    transformation_id = _metadata(item.get("transformation_id"), "transformation_id")
    if transformation_id != TRANSFORMATION_ID:
        raise ValueError("queue item transformation_id does not match the supported normalization transformation")
    source_file = _metadata(item.get("source_file"), "source_file")
    locator = _metadata(item.get("source_record_locator"), "source_record_locator")
    record_hash = item.get("source_record_hash")
    if not isinstance(record_hash, str) or not HEX64.fullmatch(record_hash):
        raise ValueError("queue item contains a non-SHA-256 source_record_hash")
    snapshot_hash = item.get("source_snapshot_sha256")
    if not isinstance(snapshot_hash, str) or not HEX64.fullmatch(snapshot_hash):
        raise ValueError("queue item contains a non-SHA-256 source_snapshot_sha256")
    if snapshot_digest_index is not None:
        expected_snapshot = snapshot_digest_index.get(dataset)
        if expected_snapshot is None or snapshot_hash != expected_snapshot:
            raise ValueError("queue item source_snapshot_sha256 does not match the pinned source manifest")
    if dataset_version_index is not None:
        expected_version = dataset_version_index.get(dataset)
        if expected_version is None or version != expected_version:
            raise ValueError("queue item dataset_version does not match the pinned source manifest")
    transformation_id = item.get("transformation_id")
    if transformation_id != TRANSFORMATION_ID:
        raise ValueError("queue item transformation_id does not match pinned normalization policy")
    status = item.get("status", "needs_review")
    if status is None:
        status = "needs_review"
    if not isinstance(status, str) or status not in ALLOWED_STATUSES:
        raise ValueError("queue item has an unsupported review-queue status")
    tier_value = item.get("tier")
    result = {
        "dataset_id": dataset,
        "dataset_version": version,
        "transformation_id": transformation_id,
        "source_file": source_file,
        "source_record_locator": locator,
        "source_record_hash": record_hash,
        "source_snapshot_sha256": snapshot_hash,
        "transformation_id": transformation_id,
        "reason_bucket": reason_signature(item),
        "status": status,
    }
    if tier_value is not None:
        result["tier"] = _metadata(tier_value, "tier")
    group_hash = item.get("review_group_hash")
    if group_hash is not None:
        if not isinstance(group_hash, str) or not HEX64.fullmatch(group_hash):
            raise ValueError("queue item contains a non-SHA-256 review_group_hash")
        result["review_group_hash"] = group_hash
    return result


def prepare_batches(items: list[dict[str, Any]], batch_size: int,
                    default_dataset: str | None = None,
                    default_version: str | None = None,
                    snapshot_digest_index: dict[str, str] | None = None,
                    dataset_version_index: dict[str, str] | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if not 1 <= batch_size <= 50:
        raise ValueError("batch size must be between 1 and 50")
    groups: dict[tuple[str, ...], list[dict[str, str]]] = defaultdict(list)
    seen: set[tuple[str, str, str, str]] = set()
    for raw in items:
        item = normalize_item(raw, default_dataset, default_version, snapshot_digest_index, dataset_version_index)
        identity = (item["dataset_id"], item["dataset_version"], item["transformation_id"],
                    item["source_file"], item["source_record_locator"])
        if identity in seen:
            raise ValueError("duplicate source-row identity in input queue")
        seen.add(identity)
        key = (item["dataset_id"], item["dataset_version"], item["source_file"],
               item["source_snapshot_sha256"], item["transformation_id"], item["reason_bucket"], item.get("tier", ""))
        groups[key].append(item)

    batches: list[dict[str, Any]] = []
    group_summary = []
    for key in sorted(groups):
        records = sorted(groups[key], key=lambda x: (
            x["source_record_locator"], x["source_record_hash"]))
        for offset in range(0, len(records), batch_size):
            chunk = records[offset:offset + batch_size]
            batch_id = "BATCH-" + digest("|".join(key) + f"|{offset}")[:16].upper()
            batches.append({"batch_id": batch_id, "items": [
                {**record, "batch_id": batch_id} for record in chunk
            ]})
            group_summary.append({
                "batch_id": batch_id,
                "dataset_id": key[0],
                "dataset_version": key[1],
                "source_file": key[2],
                "source_snapshot_sha256": key[3],
                "transformation_id": key[4],
                "reason_bucket": key[5],
                "tier": key[6] or None,
                "item_count": len(chunk),
            })
    manifest = {
        "schema_version": "1.0.0",
        "input_queue_items": len(items),
        "distinct_source_rows": len(seen),
        "batch_count": len(batches),
        "batch_size_limit": batch_size,
        "reason_bucket_count": len({key[5] for key in groups}),
        "dataset_file_reason_groups": len(groups),
        "batches": group_summary,
        "raw_source_payloads_exported": False,
        "lexical_forms_or_definitions_exported": False,
        "source_record_locators_in_manifest": False,
        "source_record_hashes_in_manifest": False,
        "automatic_decisions_made": False,
    }
    return batches, manifest


def write_batches_atomically(output_dir: Path, queue_path: Path,
                             batches: list[dict[str, Any]],
                             manifest: dict[str, Any]) -> None:
    if output_dir.exists() or output_dir.is_symlink():
        raise ValueError("--output-dir must be a new directory; refusing to overwrite existing files")
    planned = [output_dir / f"batch-{i:04d}.jsonl"
               for i in range(1, len(batches) + 1)]
    manifest_path = output_dir / "manifest.json"
    ensure_distinct_output_paths([*planned, manifest_path], [queue_path])
    parent = output_dir.parent.resolve()
    parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{output_dir.name}.staging-", dir=parent))
    try:
        for index, batch in enumerate(batches, start=1):
            path = staging / f"batch-{index:04d}.jsonl"
            with path.open("x", encoding="utf-8") as handle:
                for item in batch["items"]:
                    handle.write(json.dumps(item, sort_keys=True) + "\n")
        with (staging / "manifest.json").open("x", encoding="utf-8") as handle:
            json.dump(manifest, handle, indent=2, sort_keys=True)
            handle.write("\n")
        staging.rename(output_dir)
    except Exception:
        shutil.rmtree(staging, ignore_errors=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queue", type=Path, help="Local JSON, JSONL, or {items:[...]} queue export")
    parser.add_argument("--output-dir", type=Path, required=True,
                        help="New private output directory; it must not already exist")
    parser.add_argument("--batch-size", type=int, default=50)
    parser.add_argument("--dataset-id", help="Fallback for queue formats without dataset_id")
    parser.add_argument("--dataset-version", help="Fallback for queue formats without dataset_version")
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    args = parser.parse_args()

    try:
        items = load_items(args.queue)
        source_manifest = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_json_keys)
        snapshot_digest_index = build_snapshot_digest_index(source_manifest)
        dataset_version_index = build_dataset_version_index(source_manifest)
        batches, manifest = prepare_batches(items, args.batch_size,
                                            args.dataset_id, args.dataset_version,
                                            snapshot_digest_index, dataset_version_index)
        write_batches_atomically(args.output_dir, args.queue, batches, manifest)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
