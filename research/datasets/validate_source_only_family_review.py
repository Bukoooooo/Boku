#!/usr/bin/env python3
"""Validate human decisions for the compact source-only curated-family shortlist."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

from prepare_source_only_family_review import eligible, DECISIONS
from prioritize_source_only_pair_queues import pair_key

INFLECTION_FLAGS = {
    "possible_inflection",
    "possible_inflection_or_gerund",
    "possible_inflection_or_derivation",
}


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def valid_pairs(etymology_path: Path, morphynet_path: Path) -> set[tuple[str, tuple[str, str]]]:
    pairs = set()
    for source_kind, path in [("etymology_db", etymology_path), ("morphynet", morphynet_path)]:
        for row in read_rows(path):
            if eligible(row, source_kind):
                key = pair_key(row.get("left_word", ""), row.get("right_word", ""))
                if key:
                    pairs.add((source_kind, key))
    return pairs


def validate_decisions(
    decisions_path: Path, etymology_path: Path, morphynet_path: Path
) -> dict:
    allowed_pairs = valid_pairs(etymology_path, morphynet_path)
    rows = read_rows(decisions_path)
    errors = []
    counts = Counter()
    identity_counts = Counter(
        (row.get("source_kind", "").strip(), pair_key(row.get("left_word", ""), row.get("right_word", "")))
        for row in rows
    )
    duplicate_identities = {identity for identity, count in identity_counts.items() if count > 1}
    for line, row in enumerate(rows, 2):
        line_error_start = len(errors)
        source_kind = row.get("source_kind", "").strip()
        key = pair_key(row.get("left_word", ""), row.get("right_word", ""))
        identity = (source_kind, key)
        decision = row.get("review_decision", "").strip()
        if identity in duplicate_identities:
            errors.append({"line": line, "field": "left_word/right_word", "error": "duplicate source/pair row"})
        if source_kind not in {"etymology_db", "morphynet"}:
            errors.append({"line": line, "field": "source_kind", "error": "unsupported source kind"})
        if key is None or identity not in allowed_pairs:
            errors.append({"line": line, "field": "left_word/right_word", "error": "pair is not in the curated-family single-token shortlist"})
        if decision not in DECISIONS:
            errors.append({"line": line, "field": "review_decision", "error": "missing or unsupported decision"})
            continue
        if not row.get("reviewed_by", "").strip():
            errors.append({"line": line, "field": "reviewed_by", "error": "reviewer identifier is required"})
        reviewed_at = row.get("reviewed_at", "").strip()
        if not reviewed_at:
            errors.append({"line": line, "field": "reviewed_at", "error": "ISO 8601 review timestamp is required"})
        else:
            try:
                datetime.fromisoformat(reviewed_at.replace("Z", "+00:00"))
            except ValueError:
                errors.append({"line": line, "field": "reviewed_at", "error": "timestamp must be ISO 8601"})

        accepted_base = row.get("accepted_family_base", "").strip()
        evidence = row.get("decision_evidence", "").strip()
        notes = row.get("reviewer_notes", "").strip()
        override = row.get("override_inflection_flag", "false").strip().casefold() in {"true", "1", "yes"}
        flags = {x for x in (row.get("morphology_review_flags") or "").split(";") if x}
        shapes = {x for x in (row.get("candidate_shapes") or "").split(";") if x}
        statuses = {x for x in (row.get("review_statuses") or "").split(";") if x}
        family_bases = {x for x in (row.get("curated_family_bases") or "").split(";") if x}

        if decision == "accept_derivational":
            if shapes.intersection({"affix_or_bound_form", "multiword"}) or "manual_review_multiword" in statuses:
                errors.append({"line": line, "field": "review_decision", "error": "bound forms and multiword candidates cannot be accepted as single-word derivations"})
            if not accepted_base or accepted_base not in family_bases:
                errors.append({"line": line, "field": "accepted_family_base", "error": "accepted family base must be one of the pair's curated Boku family bases"})
            if not evidence:
                errors.append({"line": line, "field": "decision_evidence", "error": "acceptance requires explicit derivational evidence"})
            if flags.intersection(INFLECTION_FLAGS) and not (override and notes):
                errors.append({"line": line, "field": "override_inflection_flag", "error": "possible inflection requires an explicit override and reviewer explanation"})
            if override and not flags.intersection(INFLECTION_FLAGS):
                errors.append({"line": line, "field": "override_inflection_flag", "error": "override is only valid when a possible-inflection flag exists"})
        else:
            if accepted_base:
                errors.append({"line": line, "field": "accepted_family_base", "error": "only accepted rows may set accepted_family_base"})
            if decision in {"reject_inflection", "reject_non_derivational", "reject_lexical"} and not (evidence or notes):
                errors.append({"line": line, "field": "decision_evidence", "error": "rejection requires evidence or reviewer notes"})
            if decision in {"ambiguous", "defer"} and not notes:
                errors.append({"line": line, "field": "reviewer_notes", "error": "ambiguous/deferred rows require reviewer notes"})
            if override:
                errors.append({"line": line, "field": "override_inflection_flag", "error": "override is only valid on accepted rows"})

        if len(errors) == line_error_start:
            counts[decision] += 1

    return {
        "rows_checked": len(rows),
        "valid_rows": sum(counts.values()),
        "decision_counts": dict(sorted(counts.items())),
        "error_count": len(errors),
        "errors": errors,
        "automatic_import": False,
        "production_files_modified": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--decisions", type=Path, required=True)
    parser.add_argument("--etymology-db", type=Path, required=True)
    parser.add_argument("--morphynet", type=Path, required=True)
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/source-only-review-validation.json"))
    args = parser.parse_args()
    result = validate_decisions(args.decisions, args.etymology_db, args.morphynet)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if result["error_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
