#!/usr/bin/env python3
"""Validate human family-review decisions without importing them into production."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ALLOWED_DECISIONS = {
    "accept_derivational",
    "reject_inflection",
    "reject_non_derivational",
    "reject_lexical",
    "ambiguous",
    "defer",
}
INFLECTION_FLAGS = {
    "possible_inflection",
    "possible_inflection_or_gerund",
    "possible_inflection_or_derivation",
}


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_decisions(decision_path: Path, group_index_path: Path) -> dict:
    group_rows = read_rows(group_index_path)
    valid_bases = {row["family_base"] for row in group_rows}
    valid_pairs = {
        (row["family_base"].casefold(), row["candidate_word"].casefold())
        for row in group_rows
    }
    rows = read_rows(decision_path)
    errors = []
    pair_counts = Counter(
        (row.get("family_base", "").strip().casefold(), row.get("candidate_word", "").strip().casefold())
        for row in rows
    )
    duplicate_pairs = {pair for pair, count in pair_counts.items() if count > 1}
    decision_counts = Counter()

    for line_number, row in enumerate(rows, 2):
        line_error_start = len(errors)
        base = row.get("family_base", "").strip()
        word = row.get("candidate_word", "").strip()
        decision = row.get("review_decision", "").strip()
        pair = (base.casefold(), word.casefold())

        if pair in duplicate_pairs:
            errors.append({"line": line_number, "field": "candidate_word", "error": "duplicate family/candidate row"})

        if base not in valid_bases:
            errors.append({"line": line_number, "field": "family_base", "error": "family base is not in the current curated family index"})
        if pair not in valid_pairs:
            errors.append({"line": line_number, "field": "candidate_word", "error": "candidate is not linked to this family in the current review index"})
        if not word:
            errors.append({"line": line_number, "field": "candidate_word", "error": "candidate word is required"})
        if decision not in ALLOWED_DECISIONS:
            errors.append({"line": line_number, "field": "review_decision", "error": "missing or unsupported decision"})
            continue

        if not row.get("reviewed_by", "").strip():
            errors.append({"line": line_number, "field": "reviewed_by", "error": "reviewer identifier is required"})
        reviewed_at = row.get("reviewed_at", "").strip()
        if not reviewed_at:
            errors.append({"line": line_number, "field": "reviewed_at", "error": "review timestamp is required"})
        else:
            from datetime import datetime
            try:
                datetime.fromisoformat(reviewed_at.replace("Z", "+00:00"))
            except ValueError:
                errors.append({"line": line_number, "field": "reviewed_at", "error": "timestamp must be ISO 8601"})
        accepted_base = row.get("accepted_family_base", "").strip()
        evidence = row.get("decision_evidence", "").strip()
        notes = row.get("reviewer_notes", "").strip()
        override = row.get("override_inflection_flag", "false").strip().casefold() in {"true", "1", "yes"}
        flags = {x for x in row.get("morphology_review_flags", "").split(";") if x}

        if decision == "accept_derivational":
            if any(ch.isspace() for ch in word):
                errors.append({"line": line_number, "field": "review_decision", "error": "multiword candidates cannot be accepted into single-word family groups"})
            if accepted_base != base:
                errors.append({"line": line_number, "field": "accepted_family_base", "error": "accepted family base must equal the reviewed family base"})
            if not evidence:
                errors.append({"line": line_number, "field": "decision_evidence", "error": "acceptance requires explicit derivational evidence"})
            if flags.intersection(INFLECTION_FLAGS) and not (override and notes):
                errors.append({"line": line_number, "field": "override_inflection_flag", "error": "possible inflection requires an explicit override and reviewer explanation"})
            if "missing_pos_review" in flags and not notes:
                errors.append({"line": line_number, "field": "reviewer_notes", "error": "missing POS requires reviewer explanation"})
            if row.get("oewn_pos_status") == "mismatch" and not notes:
                errors.append({"line": line_number, "field": "reviewer_notes", "error": "OEWN POS mismatch requires reviewer explanation"})
        else:
            if accepted_base:
                errors.append({"line": line_number, "field": "accepted_family_base", "error": "only accepted rows may set accepted_family_base"})
            if decision in {"reject_inflection", "reject_non_derivational", "reject_lexical"} and not (evidence or notes):
                errors.append({"line": line_number, "field": "decision_evidence", "error": "rejection requires evidence or reviewer notes"})
            if decision in {"ambiguous", "defer"} and not notes:
                errors.append({"line": line_number, "field": "reviewer_notes", "error": "ambiguous/deferred rows require reviewer notes"})
            if override:
                errors.append({"line": line_number, "field": "override_inflection_flag", "error": "override flag is only valid on accepted rows"})
        if row.get("oewn_pos_status") == "mismatch" and decision != "accept_derivational" and not notes:
            errors.append({"line": line_number, "field": "reviewer_notes", "error": "OEWN POS mismatch should be explained in reviewer notes"})
        if len(errors) == line_error_start:
            decision_counts[decision] += 1

    return {
        "rows_checked": len(rows),
        "valid_rows": len(rows) - len({e["line"] for e in errors}),
        "decision_counts": dict(sorted(decision_counts.items())),
        "error_count": len(errors),
        "errors": errors,
        "automatic_import": False,
        "production_files_modified": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--decisions", type=Path, required=True)
    parser.add_argument("--group-index", type=Path, default=Path("dataset-audit/morphynet-curated-family-review-index.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/family-review-validation-summary.json"))
    args = parser.parse_args()
    summary = validate_decisions(args.decisions, args.group_index)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if summary["error_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
