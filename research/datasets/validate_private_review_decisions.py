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
    from research.datasets.safe_output_path import ensure_distinct_output_path
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_path

from jsonschema import Draft202012Validator, FormatChecker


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


def validate_decisions(records: list[dict[str, Any]], schema: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    statuses: Counter[str] = Counter()
    reasons: Counter[str] = Counter()
    datasets: Counter[str] = Counter()
    source_files: set[tuple[str, str, str]] = set()
    identities: set[tuple[str, str, str, str, str, str]] = set()
    errors: list[dict[str, Any]] = []
    duplicate_identities = 0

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

        identity = (
            record["dataset_id"],
            record["dataset_version"],
            record["source_file"],
            record["source_record_locator"],
            record["source_record_hash"],
            record["policy_version"],
        )
        if identity in identities:
            duplicate_identities += 1
            errors.append({"line_number": line_number, "category": "duplicate_decision_identity"})
            continue
        identities.add(identity)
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
    args = parser.parse_args()

    # The aggregate output must be a new file and must not alias private inputs.
    try:
        summary_path = ensure_distinct_output_path(
            args.summary, [args.decisions_jsonl, args.schema]
        )
    except ValueError as exc:
        parser.error(str(exc))
    if summary_path.exists() or args.summary.is_symlink():
        parser.error("--summary must be a new file; refusing to overwrite existing output")

    schema = strict_json_loads(args.schema.read_text(encoding="utf-8"))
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

    summary, validation_errors = validate_decisions(records, schema)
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
