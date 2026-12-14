#!/usr/bin/env python3
"""Prepare a compact human-review template for source-only curated-family pairs."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

DECISIONS = [
    "accept_derivational",
    "reject_inflection",
    "reject_non_derivational",
    "reject_lexical",
    "ambiguous",
    "defer",
]


def eligible(row: dict[str, str], source_kind: str) -> bool:
    anchors = {x for x in (row.get("anchor_statuses") or "").split(";") if x}
    if "curated_family_anchor" not in anchors:
        return False
    shapes = {x for x in (row.get("candidate_shapes") or "").split(";") if x}
    statuses = {x for x in (row.get("review_statuses") or "").split(";") if x}
    if shapes.intersection({"affix_or_bound_form", "multiword", "hyphenated_compound"}):
        return False
    if statuses.intersection({"manual_review_multiword", "manual_review_hyphenated_compound"}):
        return False
    if source_kind == "etymology_db" and shapes and "single_token" not in shapes:
        return False
    return True


def prepare_template(
    etymology_path: Path,
    morphynet_path: Path,
    output_path: Path,
    summary_path: Path,
) -> dict:
    fields = [
        "source_kind", "left_word", "right_word", "candidate_words",
        "known_anchors", "curated_family_bases", "relation_types",
        "source_pos_values", "target_pos_values", "candidate_pos_values",
        "affix_types", "morphemes", "relation_directions",
        "morphology_review_flags", "morphology_review_notes",
        "candidate_shapes", "review_statuses", "source_record_count",
        "source_license", "source_url", "source_citation",
        "priority_band", "priority_rank",
        "review_decision", "accepted_family_base", "decision_evidence",
        "reviewer_notes", "override_inflection_flag", "reviewed_by", "reviewed_at",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    source_counts = Counter()
    priority_counts = Counter()
    with output_path.open("w", encoding="utf-8", newline="") as dst:
        writer = csv.DictWriter(dst, fieldnames=fields)
        writer.writeheader()
        for source_kind, path in [("etymology_db", etymology_path), ("morphynet", morphynet_path)]:
            with path.open(encoding="utf-8", newline="") as src:
                for row in csv.DictReader(src):
                    if not eligible(row, source_kind):
                        continue
                    writer.writerow({
                        "source_kind": source_kind,
                        **{field: row.get(field, "") for field in fields if field in row},
                        "review_decision": "",
                        "accepted_family_base": "",
                        "decision_evidence": "",
                        "reviewer_notes": "",
                        "override_inflection_flag": "false",
                        "reviewed_by": "",
                        "reviewed_at": "",
                    })
                    source_counts[source_kind] += 1
                    priority_counts[source_kind + ":" + row.get("priority_band", "unknown")] += 1

    summary = {
        "template_rows": sum(source_counts.values()),
        "rows_by_source": dict(sorted(source_counts.items())),
        "priority_band_counts": dict(sorted(priority_counts.items())),
        "allowed_decisions": DECISIONS,
        "scope": "Only single-token source-only candidate/anchor pairs connected to an existing curated Boku family base. Bound forms, whitespace-separated multiword candidates, and hyphenated compounds are excluded from this compact shortlist and remain in the full queues for manual review.",
        "review_requirements": [
            "Confirm the candidate is a valid standalone English lexical item.",
            "Confirm synchronic derivational relationship, spelling, direction, POS, and sense.",
            "Check inflectional lookalikes and lexicalization.",
            "Record evidence, reviewer, and ISO 8601 timestamp.",
            "A valid decision remains a proposal and does not update production data.",
        ],
        "automatic_import": False,
        "production_files_modified": False,
        "output_file": output_path.name,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--etymology-db", type=Path, required=True)
    parser.add_argument("--morphynet", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-template.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-template-summary.json"))
    args = parser.parse_args()
    print(json.dumps(prepare_template(args.etymology_db, args.morphynet, args.output, args.summary), indent=2))


if __name__ == "__main__":
    main()
