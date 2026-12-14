#!/usr/bin/env python3
"""Validate private OEWN sense-POS review decisions without exporting lexical data."""
from __future__ import annotations

import argparse
import csv
import json
import re
from datetime import datetime
from collections import Counter
from pathlib import Path

ALLOWED = {
    "accept_morphynet_pos",
    "accept_oewn_sense_pos",
    "accept_both_as_alternatives",
    "reject_morphynet_relation",
    "ambiguous",
    "defer",
}
REASONS = {
    "candidate_sense_pos_conflict",
    "candidate_sense_pos_mixed",
    "unmapped_morphynet_candidate_pos",
    "missing_candidate_sense_pos",
}
UTC_PATTERN = re.compile(r"^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z$")


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate(queue_path: Path, decisions_path: Path) -> dict:
    queue = read_rows(queue_path)
    decisions = read_rows(decisions_path)
    queue_ids = set()
    for row in queue:
        try:
            row_id = int(row["morphynet_queue_row"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("Queue contains a missing or invalid row locator") from exc
        if row_id in queue_ids:
            raise ValueError("Queue contains duplicate row locators")
        if row.get("review_reason") not in REASONS:
            raise ValueError("Queue contains an unsupported review reason")
        queue_ids.add(row_id)

    seen = set()
    decision_counts = Counter()
    pending = 0
    for row in decisions:
        raw_id = row.get("morphynet_queue_row", "")
        try:
            row_id = int(raw_id)
        except (TypeError, ValueError) as exc:
            raise ValueError("Decision contains a missing or invalid row locator") from exc
        if row_id not in queue_ids:
            raise ValueError("Decision references a row outside the private review queue")
        if row_id in seen:
            raise ValueError("More than one decision exists for a queue row")
        seen.add(row_id)
        decision = (row.get("review_decision") or "").strip()
        reviewer = (row.get("reviewer_id") or "").strip()
        timestamp = (row.get("reviewed_at_utc") or "").strip()
        rationale = (row.get("evidence_or_rationale") or "").strip()
        if not decision:
            if reviewer or timestamp or rationale:
                raise ValueError("Pending row contains partial reviewer metadata")
            pending += 1
            continue
        if decision not in ALLOWED:
            raise ValueError("Decision uses an unsupported disposition")
        if not reviewer:
            raise ValueError("Completed decision is missing reviewer_id")
        if not UTC_PATTERN.fullmatch(timestamp):
            raise ValueError("Completed decision requires a strict UTC timestamp ending in Z")
        try:
            datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError as exc:
            raise ValueError("Completed decision timestamp is not a valid UTC date-time") from exc
        if not rationale:
            raise ValueError("Completed decision is missing evidence_or_rationale")
        decision_counts[decision] += 1

    return {
        "queue_rows": len(queue),
        "decision_rows": len(decisions),
        "completed_decisions": sum(decision_counts.values()),
        "pending_rows": pending,
        "decision_counts": dict(sorted(decision_counts.items())),
        "queue_rows_without_decision_record": len(queue_ids - seen),
        "validation_status": "valid",
        "automatic_import": False,
        "production_files_modified": False,
        "lexical_forms_or_sense_locators_exported": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--decisions", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    result = validate(args.queue, args.decisions)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
