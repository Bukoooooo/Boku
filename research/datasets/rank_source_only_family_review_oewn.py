#!/usr/bin/env python3
"""Rank source-only curated-family review rows by independent OEWN evidence."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def evidence_band(row: dict[str, str]) -> tuple[int, str, str]:
    pair = row.get("oewn_derivation_pair_match") == "yes"
    family = row.get("oewn_derivation_curated_family_match") == "yes"
    headword = row.get("oewn_headword_match") == "yes"
    pos = row.get("oewn_pos_status", "")
    if family and pos == "match":
        return 1, "family_base_relation_and_pos_match", "OEWN links the candidate directly to a curated family base and POS agrees."
    if pair and pos == "match":
        return 2, "anchor_pair_relation_and_pos_match", "OEWN contains the candidate/anchor derivation pair and POS agrees."
    if family and pos == "partial_match":
        return 3, "family_base_relation_partial_pos", "OEWN links the candidate to a curated family base, but POS evidence is partial."
    if pair and pos == "partial_match":
        return 4, "anchor_pair_relation_partial_pos", "OEWN contains the candidate/anchor pair, but POS evidence is partial."
    if headword and pos == "match":
        return 5, "headword_and_pos_only", "OEWN attests the headword and POS, but no direct derivation pair was found."
    if headword and pos == "partial_match":
        return 6, "headword_partial_pos_only", "OEWN attests the headword, but POS evidence is partial and no direct pair was found."
    if pair or family:
        return 7, "relation_match_pos_mismatch_or_unavailable", "A relation pair exists, but POS/headword evidence needs manual reconciliation."
    if headword and pos == "mismatch":
        return 8, "headword_pos_mismatch", "OEWN attests the headword but its POS conflicts with the source candidate POS."
    if headword and pos == "not_comparable":
        return 9, "headword_pos_unavailable", "OEWN attests the headword, but this source does not provide comparable POS."
    return 10, "no_oewn_headword_or_relation", "No OEWN headword or derivation-pair evidence was found."


def rank_review(input_path: Path, output_path: Path, summary_path: Path) -> dict:
    rows = []
    band_counts = Counter()
    source_band_counts = Counter()
    with input_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            rank, band, reason = evidence_band(row)
            row["oewn_evidence_priority_rank"] = str(rank)
            row["oewn_evidence_priority_band"] = band
            row["oewn_evidence_priority_reason"] = reason
            rows.append(row)
            band_counts[band] += 1
            source_band_counts[row.get("source_kind", "unknown") + ":" + band] += 1

    rows.sort(key=lambda row: (
        int(row["oewn_evidence_priority_rank"]),
        row.get("source_kind", ""),
        row.get("priority_band", ""),
        row.get("curated_family_bases", ""),
        row.get("candidate_words", ""),
        row.get("left_word", ""),
        row.get("right_word", ""),
    ))
    fields = list(rows[0].keys()) if rows else []
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "rows_ranked": len(rows),
        "evidence_priority_band_counts": dict(sorted(band_counts.items())),
        "source_evidence_priority_band_counts": dict(sorted(source_band_counts.items())),
        "priority_policy": {
            "1": "Direct OEWN derivation link to curated family base plus full POS match.",
            "2": "Direct OEWN candidate/anchor derivation pair plus full POS match.",
            "3-4": "Direct relation evidence with partial POS match; manual review required.",
            "5-6": "OEWN headword and POS attestation without a direct derivation pair.",
            "7-9": "Relation/POS conflict or incomplete evidence; manual review required.",
            "10": "No OEWN headword or derivation-pair evidence.",
        },
        "warning": "OEWN evidence prioritizes research only. It does not establish sense identity, synchronic derivation, learner suitability, or approval for Boku.",
        "automatic_import": False,
        "production_files_modified": False,
        "output_file": output_path.name,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-oewn-priority.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-oewn-priority-summary.json"))
    args = parser.parse_args()
    print(json.dumps(rank_review(args.input, args.output, args.summary), indent=2))


if __name__ == "__main__":
    main()
