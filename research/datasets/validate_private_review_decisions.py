#!/usr/bin/env python3
"""Validate private human-review decisions and emit aggregate-only summaries."""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

try:
    from research.datasets.prepare_private_review_batches import load_items, normalize_item
except ModuleNotFoundError:
    from prepare_private_review_batches import load_items, normalize_item

try:
    from research.datasets.safe_output_path import ensure_distinct_output_path
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_path

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError


def reject_duplicate_json_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Reject ambiguous JSON objects instead of silently keeping the last key."""
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str) -> Any:
    return json.loads(value, object_pairs_hook=reject_duplicate_json_keys)


def validate_decisions(records: list[dict[str, Any]], schema: dict[str, Any],
                       source_rows: set[tuple[str, str, str, str, str, str, str]] | None = None
                       ) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    statuses: Counter[str] = Counter()
    reasons: Counter[str] = Counter()
    datasets: Counter[str] = Counter()
    source_files: set[tuple[str, str, str]] = set()
    errors: list[dict[str, Any]] = []
    identity_fields = (
        "dataset_id", "dataset_version", "source_file", "source_record_locator",
        "source_snapshot_sha256", "transformation_id", "reviewer_role", "policy_version",
    )
    identity_counts = Counter(
        tuple(record.get(field) for field in identity_fields)
        for record in records
        if isinstance(record, dict) and all(isinstance(record.get(field), str) for field in identity_fields)
    )
    duplicate_identity_set = {
        identity for identity, count in identity_counts.items() if count > 1
    }
    duplicate_identities = len(duplicate_identity_set)
    source_queue_matches = 0

    for line_number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append({"line_number": line_number, "category": "record_not_object"})
            continue
        validation_errors = sorted(validator.iter_errors(record), key=lambda e: (list(e.path), e.message))
        if validation_errors:
            for error in validation_errors:
                errors.append({
                    "line_number": line_number,
                    "category": "schema_validation",
                    "field_path": ".".join(str(part) for part in error.path),
                })
            continue

        source_identity = (
            record["dataset_id"], record["dataset_version"], record["source_file"],
            record["source_record_locator"], record["source_record_hash"],
            record["source_snapshot_sha256"], record["transformation_id"],
        )
        identity = (
            record["dataset_id"],
            record["dataset_version"],
            record["source_file"],
            record["source_record_locator"],
            record["source_snapshot_sha256"],
            record["transformation_id"],
            record["reviewer_role"],
            record["policy_version"],
        )
        if identity in duplicate_identity_set:
            errors.append({"line_number": line_number, "category": "duplicate_decision_identity"})
            continue
        if source_rows is not None and source_identity not in source_rows:
            errors.append({"line_number": line_number, "category": "source_row_not_in_queue"})
            continue
        if source_rows is not None:
            source_queue_matches += 1

        statuses[record["status"]] += 1
        reasons[record["reason_code"]] += 1
        datasets[record["dataset_id"]] += 1
        source_files.add((record["dataset_id"], record["dataset_version"], record["source_file"]))

    valid_count = sum(statuses.values())
    summary = {
        "decision_records_seen": len(records),
        "valid_unique_decisions": valid_count,
        "schema_or_record_errors": sum(1 for e in errors if e["category"] != "duplicate_decision_identity"),
        "duplicate_decision_identities": duplicate_identities,
        "status_counts": dict(sorted(statuses.items())),
        "reason_code_counts": dict(sorted(reasons.items())),
        "dataset_counts": dict(sorted(datasets.items())),
        "distinct_dataset_source_files": len(source_files),
        "source_queue_checked": source_rows is not None,
        "decisions_matching_source_queue": source_queue_matches,
        "raw_decisions_exported": False,
        "source_record_locators_exported": False,
        "source_record_hashes_exported": False,
        "raw_source_payloads_exported": False,
    }
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("decisions_jsonl", type=Path)
    parser.add_argument("--schema", type=Path, default=Path("schemas/human-review-decision.schema.json"))
    parser.add_argument("--summary", type=Path, default=Path("private-review-decision-summary.json"))
    parser.add_argument("--source-queue", type=Path,
                        help="Optional original private queue; every decision must match its exact row locator and hash")
    parser.add_argument("--dataset-id", help="Fallback dataset ID used by queue preparation")
    parser.add_argument("--dataset-version", help="Fallback dataset version used by queue preparation")
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    args = parser.parse_args()

    # The aggregate output must be a new file and must not alias private inputs.
    try:
        protected_inputs = [args.decisions_jsonl, args.schema]
        if args.source_queue is not None:
            protected_inputs.extend([args.source_queue, args.manifest])
        summary_path = ensure_distinct_output_path(args.summary, protected_inputs)
    except ValueError as exc:
        parser.error(str(exc))
    if summary_path.exists() or args.summary.is_symlink():
        parser.error("--summary must be a new file; refusing to overwrite existing output")

    try:
        schema = strict_json_loads(args.schema.read_text(encoding="utf-8"))
        if not isinstance(schema, dict):
            raise ValueError("schema must be a JSON object")
        Draft202012Validator.check_schema(schema)
    except (OSError, ValueError, SchemaError):
        parser.error("invalid decision schema")

    records: list[dict[str, Any]] = []
    parse_errors: list[dict[str, Any]] = []
    with args.decisions_jsonl.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                records.append(strict_json_loads(line))
            except ValueError:
                parse_errors.append({"line_number": line_number, "category": "invalid_json"})

    source_rows = None
    if args.source_queue is not None:
        try:
            source_manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
            snapshot_digest_index = build_snapshot_digest_index(source_manifest)
            dataset_version_index = build_dataset_version_index(source_manifest)
            source_rows = set()
            seen_source_locators = set()
            for raw in load_items(args.source_queue):
                item = normalize_item(raw, args.dataset_id, args.dataset_version, snapshot_digest_index, dataset_version_index)
                locator_identity = (
                    item["dataset_id"], item["dataset_version"], item["source_file"],
                    item["source_record_locator"],
                )
                if locator_identity in seen_source_locators:
                    raise ValueError("duplicate source-row identity in original queue")
                seen_source_locators.add(locator_identity)
                source_rows.add((*locator_identity, item["source_record_hash"], item["source_snapshot_sha256"], item["transformation_id"]))
        except (OSError, ValueError) as exc:
            parser.error(f"invalid --source-queue: {exc}")
    summary, validation_errors = validate_decisions(records, schema, source_rows)
    summary["invalid_json_lines"] = len(parse_errors)
    summary["error_categories"] = dict(sorted(Counter(
        error["category"] for error in parse_errors + validation_errors
    ).items()))
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=summary_path.parent,
            prefix=f".{summary_path.name}.", suffix=".tmp", delete=False
        ) as handle:
            temporary_path = Path(handle.name)
            handle.write(json.dumps(summary, indent=2) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        # Atomic publication that fails rather than replacing a concurrent file.
        os.link(temporary_path, summary_path)
    except FileExistsError:
        parser.error("--summary appeared during validation; refusing to overwrite existing output")
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    print(json.dumps(summary, indent=2))
    return 1 if parse_errors or validation_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
