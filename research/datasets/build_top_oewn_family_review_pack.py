#!/usr/bin/env python3
"""Build a focused, still-unreviewed pack of the strongest OEWN-backed family leads."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

QUALIFYING_BANDS = {
    "anchor_pair_relation_and_pos_match",
    "family_base_relation_and_pos_match",
}
def build_pack(evidence_path: Path, output_path: Path, summary_path: Path) -> dict:
    with evidence_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    selected = []
    for row in rows:
        if row.get("oewn_evidence_priority_band") not in QUALIFYING_BANDS:
            continue
        has_relation_evidence = (
            row.get("oewn_derivation_pair_match") == "yes"
            or row.get("oewn_derivation_curated_family_match") == "yes"
        )
        if not has_relation_evidence:
            raise ValueError("A qualifying priority row is missing direct OEWN relation evidence to its anchor or family base.")
        if row.get("oewn_pos_status") != "match":
            raise ValueError("A qualifying priority row does not have a full POS match.")
        selected.append(row)

    fields = list(rows[0].keys()) if rows else []
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(selected)

    source_counts = Counter(row.get("source_kind", "unknown") for row in selected)
    family_bases = {
        base.strip()
        for row in selected
        for base in (row.get("curated_family_bases") or "").split(";")
        if base.strip()
    }
    summary = {
        "template_rows": len(selected),
        "source_counts": dict(sorted(source_counts.items())),
        "unique_curated_family_bases": len(family_bases),
        "rows_with_linguabase_core_match": sum(
            row.get("linguabase_core_match") == "yes" for row in selected
        ),
        "priority_band_counts": dict(sorted(Counter(
            row.get("oewn_evidence_priority_band", "") for row in selected
        ).items())),
        "anchor_pair_priority_rows": sum(
            row.get("oewn_evidence_priority_band") == "anchor_pair_relation_and_pos_match"
            for row in selected
        ),
        "family_base_priority_rows": sum(
            row.get("oewn_evidence_priority_band") == "family_base_relation_and_pos_match"
            for row in selected
        ),
        "direct_candidate_anchor_pair_evidence_rows": sum(
            row.get("oewn_derivation_pair_match") == "yes" for row in selected
        ),
        "direct_curated_family_base_evidence_rows": sum(
            row.get("oewn_derivation_curated_family_match") == "yes" for row in selected
        ),
        "all_rows_have_direct_oewn_relation_evidence": all(
            row.get("oewn_derivation_pair_match") == "yes"
            or row.get("oewn_derivation_curated_family_match") == "yes"
            for row in selected
        ),
        "all_rows_have_full_oewn_pos_match": all(
            row.get("oewn_pos_status") == "match" for row in selected
        ),
        "review_decisions_filled": sum(
            bool(row.get("review_decision", "").strip()) for row in selected
        ),
        "automatic_import": False,
        "production_files_modified": False,
        "instructions": (
            "This is a focused human-review template. Every decision field remains blank. "
            "OEWN relation/POS evidence prioritizes review but does not approve a family link."
        ),
        "output_file": output_path.name,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/top-oewn-family-review-pack.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/top-oewn-family-review-pack-summary.json"))
    args = parser.parse_args()
    print(json.dumps(build_pack(args.evidence, args.output, args.summary), indent=2))


if __name__ == "__main__":
    main()
