#!/usr/bin/env python3
"""Verify private review batches against their manifest without exposing row data."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

try:
    from research.datasets.prepare_private_review_batches import load_items, normalize_item
except ModuleNotFoundError:
    from prepare_private_review_batches import load_items, normalize_item

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index

HEX64 = re.compile(r"^[a-f0-9]{64}$")
ALLOWED_STATUSES = {"needs_review", "pending", "unreviewed"}
ITEM_FIELDS = {"dataset_id", "dataset_version", "source_file", "source_record_locator",
               "source_record_hash", "source_snapshot_sha256", "transformation_id", "reason_bucket", "status", "tier", "batch_id",
               "review_group_hash"}
MANIFEST_FIELDS = {"schema_version", "input_queue_items", "distinct_source_rows", "batch_count",
                   "batch_size_limit", "reason_bucket_count", "dataset_file_reason_groups",
                   "batches", "raw_source_payloads_exported",
                   "lexical_forms_or_definitions_exported",
                   "source_record_locators_in_manifest", "source_record_hashes_in_manifest",
                   "automatic_decisions_made"}


def fail(message: str) -> None:
    raise ValueError(message)


def load_json(path: Path) -> Any:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                fail("duplicate JSON object key")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def verify_batch_directory(directory: Path, source_queue: Path | None = None,
                           default_dataset: str | None = None,
                           default_version: str | None = None,
                           snapshot_digest_index: dict[str, str] | None = None,
                           dataset_version_index: dict[str, str] | None = None) -> dict[str, Any]:
    if not directory.is_dir() or directory.is_symlink():
        fail("batch directory must be a real directory")
    manifest_path = directory / "manifest.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        fail("manifest must be a regular file")
    manifest = load_json(manifest_path)
    if not isinstance(manifest, dict) or set(manifest) != MANIFEST_FIELDS:
        fail("manifest fields do not match the required schema")
    if not isinstance(manifest["schema_version"], str) or manifest["schema_version"] != "1.0.0":
        fail("unsupported manifest schema version")
    for field in ("input_queue_items", "distinct_source_rows", "batch_count",
                  "reason_bucket_count", "dataset_file_reason_groups"):
        value = manifest[field]
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            fail("manifest count fields must be non-negative integers")
    if any(manifest[k] is not False for k in (
        "raw_source_payloads_exported", "lexical_forms_or_definitions_exported",
        "source_record_locators_in_manifest", "source_record_hashes_in_manifest",
        "automatic_decisions_made"
    )):
        fail("manifest privacy or decision gate is not false")
    limit = manifest["batch_size_limit"]
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 50:
        fail("invalid manifest batch size limit")
    descriptors = manifest["batches"]
    if not isinstance(descriptors, list):
        fail("manifest batches must be an array")
    expected_files = {f"batch-{i:04d}.jsonl" for i in range(1, len(descriptors) + 1)}
    entries = list(directory.iterdir())
    if any(p.is_symlink() or not p.is_file() for p in entries):
        fail("batch directory may contain only regular files")
    actual_names = {p.name for p in entries}
    if actual_names != expected_files | {"manifest.json"}:
        fail("batch directory file inventory does not match manifest")
    seen = set()
    seen_ids = set()
    observed_descriptors = []
    total = 0
    group_offsets = {}
    previous_group = None
    for index, descriptor in enumerate(descriptors, start=1):
        if not isinstance(descriptor, dict) or set(descriptor) != {
            "batch_id", "dataset_id", "dataset_version", "source_file",
            "source_snapshot_sha256", "transformation_id", "reason_bucket", "tier", "item_count"
        }:
            fail("invalid batch descriptor schema")
        for field in ("batch_id", "dataset_id", "dataset_version", "source_file", "source_snapshot_sha256", "transformation_id", "reason_bucket"):
            if not isinstance(descriptor[field], str) or not descriptor[field]:
                fail("invalid batch descriptor metadata")
        if not HEX64.fullmatch(descriptor["source_snapshot_sha256"]):
            fail("invalid batch descriptor source snapshot digest")
        if snapshot_digest_index is not None:
            expected_snapshot = snapshot_digest_index.get(descriptor["dataset_id"])
            if expected_snapshot is None or descriptor["source_snapshot_sha256"] != expected_snapshot:
                fail("batch descriptor snapshot does not match pinned source manifest")
        if dataset_version_index is not None:
            expected_version = dataset_version_index.get(descriptor["dataset_id"])
            if expected_version is None or descriptor["dataset_version"] != expected_version:
                fail("batch descriptor version does not match pinned source manifest")
        if descriptor["transformation_id"] != "boku-dataset-assertion-normalization-v1":
            fail("batch descriptor transformation ID is invalid")
        if not HEX64.fullmatch(descriptor["reason_bucket"]):
            fail("invalid batch descriptor reason digest")
        if descriptor["tier"] is not None and (
            not isinstance(descriptor["tier"], str) or not descriptor["tier"]
        ):
            fail("invalid batch descriptor tier")
        if (not isinstance(descriptor["item_count"], int)
                or isinstance(descriptor["item_count"], bool)
                or descriptor["item_count"] < 1 or descriptor["item_count"] > limit):
            fail("invalid batch descriptor item count")
        path = directory / f"batch-{index:04d}.jsonl"
        if path.is_symlink() or not path.is_file():
            fail("batch entries must be regular files")
        records = []
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                fail("blank line in batch file")
            try:
                item = json.loads(line, object_pairs_hook=lambda pairs: _unique_pairs(pairs))
            except (json.JSONDecodeError, ValueError) as exc:
                raise ValueError(f"invalid JSON in batch file {index}, line {line_no}") from exc
            if not isinstance(item, dict) or set(item) - ITEM_FIELDS or not ITEM_FIELDS - {"tier", "review_group_hash"} <= set(item):
                fail("batch item contains unknown or missing fields")
            for field in ("dataset_id", "dataset_version", "source_file", "source_record_locator",
                          "reason_bucket", "batch_id"):
                if not isinstance(item[field], str) or not item[field]:
                    fail("invalid batch item metadata")
            if (not isinstance(item["source_record_hash"], str)
                    or not HEX64.fullmatch(item["source_record_hash"])
                    or not isinstance(item["source_snapshot_sha256"], str)
                    or not HEX64.fullmatch(item["source_snapshot_sha256"])
                    or item["transformation_id"] != "boku-dataset-assertion-normalization-v1"
                    or not HEX64.fullmatch(item["reason_bucket"])):
                fail("invalid batch item digest")
            if snapshot_digest_index is not None:
                expected_snapshot = snapshot_digest_index.get(item["dataset_id"])
                if expected_snapshot is None or item["source_snapshot_sha256"] != expected_snapshot:
                    fail("batch item snapshot does not match pinned source manifest")
            if dataset_version_index is not None:
                expected_version = dataset_version_index.get(item["dataset_id"])
                if expected_version is None or item["dataset_version"] != expected_version:
                    fail("batch item version does not match pinned source manifest")
            if "review_group_hash" in item and (
                not isinstance(item["review_group_hash"], str)
                or not HEX64.fullmatch(item["review_group_hash"])
            ):
                fail("invalid batch item review-group digest")
            if not isinstance(item["status"], str) or item["status"] not in ALLOWED_STATUSES:
                fail("invalid batch item status")
            if "tier" in item and (not isinstance(item["tier"], str) or not item["tier"]):
                fail("invalid batch item tier")
            identity = (item["dataset_id"], item["dataset_version"], item["source_file"],
                        item["source_record_locator"])
            if identity in seen:
                fail("duplicate source-row identity across batches")
            seen.add(identity)
            records.append(item)
        if not records or len(records) > limit:
            fail("empty or oversized batch")
        first = records[0]
        group = (first["dataset_id"], first["dataset_version"], first["source_file"],
                 first["source_snapshot_sha256"], first["transformation_id"], first["reason_bucket"], first.get("tier", ""))
        if any((x["dataset_id"], x["dataset_version"], x["source_file"],
                x["source_snapshot_sha256"], x["transformation_id"], x["reason_bucket"], x.get("tier", "")) != group for x in records):
            fail("batch contains mixed review groups")
        if any(x["batch_id"] != descriptor["batch_id"] for x in records):
            fail("batch ID mismatch")
        if previous_group is not None and group < previous_group:
            fail("manifest batches are not in canonical group order")
        previous_group = group
        offset = group_offsets.get(group, 0)
        expected_id = "BATCH-" + digest("|".join(group) + f"|{offset}")[:16].upper()
        if descriptor["batch_id"] != expected_id or expected_id in seen_ids:
            fail("batch ID is invalid or duplicated")
        seen_ids.add(expected_id)
        if records != sorted(records, key=lambda x: (x["source_record_locator"], x["source_record_hash"])):
            fail("batch records are not in canonical order")
        observed = {
            "batch_id": expected_id, "dataset_id": group[0], "dataset_version": group[1],
            "source_file": group[2], "source_snapshot_sha256": group[3],
            "transformation_id": group[4], "reason_bucket": group[5],
            "tier": group[6] or None, "item_count": len(records)
        }
        if descriptor != observed:
            fail("manifest descriptor does not match batch contents")
        observed_descriptors.append(observed)
        group_offsets[group] = offset + len(records)
        total += len(records)
    if total != manifest["input_queue_items"] or total != manifest["distinct_source_rows"]:
        fail("manifest record totals do not match verified batches")
    if manifest["batch_count"] != len(descriptors):
        fail("manifest batch count mismatch")
    if manifest["reason_bucket_count"] != len({x["reason_bucket"] for x in descriptors}):
        fail("manifest reason bucket count mismatch")
    if manifest["dataset_file_reason_groups"] != len({
        (x["dataset_id"], x["dataset_version"], x["source_file"], x["source_snapshot_sha256"], x["transformation_id"], x["reason_bucket"], x["tier"])
        for x in descriptors
    }):
        fail("manifest group count mismatch")
    source_match = None
    if source_queue is not None:
        source_items = load_items(source_queue)
        expected = {}
        for raw in source_items:
            normalized = normalize_item(raw, default_dataset, default_version, snapshot_digest_index, dataset_version_index)
            identity = (normalized["dataset_id"], normalized["dataset_version"],
                        normalized["source_file"], normalized["source_record_locator"])
            if identity in expected:
                fail("duplicate source-row identity in original queue")
            expected[identity] = normalized
        observed = {}
        for index in range(1, len(descriptors) + 1):
            path = directory / f"batch-{index:04d}.jsonl"
            for line in path.read_text(encoding="utf-8").splitlines():
                record = json.loads(line, object_pairs_hook=_unique_pairs)
                record.pop("batch_id", None)
                identity = (record["dataset_id"], record["dataset_version"],
                            record["source_file"], record["source_record_locator"])
                observed[identity] = record
        if expected != observed:
            fail("prepared batches do not exactly match original source queue")
        source_match = True
    return {"verified": True, "batch_count": len(descriptors), "record_count": total,
            "reason_bucket_count": manifest["reason_bucket_count"],
            "source_queue_compared": source_queue is not None,
            "source_queue_exact_match": source_match,
            "raw_source_payloads_read": False, "lexical_forms_or_definitions_read": False,
            "automatic_decisions_made": False}


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch_directory", type=Path)
    parser.add_argument("--source-queue", type=Path,
                        help="Optional original private queue for exact row/hash reconciliation")
    parser.add_argument("--dataset-id", help="Fallback dataset ID used by batch preparation")
    parser.add_argument("--dataset-version", help="Fallback dataset version used by batch preparation")
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    args = parser.parse_args()
    try:
        source_manifest = load_json(args.manifest)
        snapshot_digest_index = build_snapshot_digest_index(source_manifest)
        dataset_version_index = build_dataset_version_index(source_manifest)
        report = verify_batch_directory(args.batch_directory, args.source_queue,
                                        args.dataset_id, args.dataset_version, snapshot_digest_index, dataset_version_index)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
