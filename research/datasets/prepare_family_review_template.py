#!/usr/bin/env python3
"""Create a human decision template for candidates linked to curated Boku families."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

DECISIONS = [
    "accept_derivational",
    "reject_inflection",
    "reject_non_derivational",
    "reject_lexical",
    "ambiguous",
    "defer",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def generate_template(group_index_path: Path, ranked_path: Path, output_path: Path, summary_path: Path, oewn_confirmed_only: bool = False) -> dict:
    ranked = {row["candidate_word"].casefold(): row for row in read_csv(ranked_path)}
    source_rows = read_csv(group_index_path)
    fields = [
        "family_base", "candidate_word", "review_status", "relation_count",
        "candidate_pos_values", "source_pos_values", "target_pos_values",
        "affix_types", "morphemes", "relation_directions", "anchor_statuses",
        "known_anchor_words", "source_words", "target_words", "morphynet_relation_evidence",
        "morphology_review_flags", "morphology_review_notes",
        "linguabase_core_match", "linguabase_familiarity_score",
        "linguabase_familiarity_rank", "oewn_headword_match", "oewn_pos_values",
        "oewn_pos_status", "oewn_derivation_matched_pos_values", "oewn_derivation_matched_pos_status", "oewn_derivation_pair_match",
        "oewn_derivation_curated_family_match", "oewn_derivation_matched_family_bases",
        "oewn_derivation_matched_anchor_words", "oewn_derivation_match_relation_count",
        "source_name", "source_license", "source_url", "source_citation",
        "review_decision", "accepted_family_base", "decision_evidence",
        "reviewer_notes", "override_inflection_flag", "reviewed_by", "reviewed_at",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    included_bases = set()
    rows_written = 0
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for group_row in source_rows:
            base = group_row["family_base"]
            word = group_row["candidate_word"]
            key = (base.casefold(), word.casefold())
            if key in seen:
                continue
            seen.add(key)
            ranked_row = ranked.get(word.casefold(), {})
            if oewn_confirmed_only:
                if (
                    group_row.get("oewn_derivation_curated_family_match") != "yes"
                    or group_row.get("oewn_pos_status") != "match"
                    or group_row.get("oewn_derivation_matched_pos_status") != "match"
                    or group_row.get("morphology_review_flags") != "no_common_inflection_pattern_flag"
                ):
                    continue
            row = {
                "family_base": base,
                "candidate_word": word,
                "review_status": group_row["review_status"],
                "relation_count": group_row["relation_count"],
                "candidate_pos_values": group_row.get("candidate_pos_values", ""),
                "source_pos_values": group_row.get("source_pos_values", ""),
                "target_pos_values": group_row.get("target_pos_values", ""),
                "affix_types": group_row.get("affix_types", ""),
                "morphemes": group_row.get("morphemes", ""),
                "relation_directions": group_row.get("relation_directions", ""),
                "anchor_statuses": group_row.get("anchor_statuses", ""),
                "known_anchor_words": group_row.get("known_anchor_words", ""),
                "source_words": group_row.get("source_words", ""),
                "target_words": group_row.get("target_words", ""),
                "morphynet_relation_evidence": group_row.get("morphynet_relation_evidence", ""),
                "morphology_review_flags": group_row.get("morphology_review_flags", ""),
                "morphology_review_notes": group_row.get("morphology_review_notes", ""),
                "linguabase_core_match": ranked_row.get("linguabase_core_match", ""),
                "linguabase_familiarity_score": ranked_row.get("linguabase_familiarity_score", ""),
                "linguabase_familiarity_rank": ranked_row.get("linguabase_familiarity_rank", ""),
                "oewn_headword_match": group_row.get("oewn_headword_match", ranked_row.get("oewn_headword_match", "")),
                "oewn_pos_values": group_row.get("oewn_pos_values", ranked_row.get("oewn_pos_values", "")),
                "oewn_pos_status": group_row.get("oewn_pos_status", ""),
                "oewn_derivation_matched_pos_values": group_row.get("oewn_derivation_matched_pos_values", ""),
                "oewn_derivation_matched_pos_status": group_row.get("oewn_derivation_matched_pos_status", ""),
                "oewn_derivation_pair_match": group_row.get("oewn_derivation_curated_family_match", ""),
                "oewn_derivation_curated_family_match": group_row.get("oewn_derivation_curated_family_match", ""),
                "oewn_derivation_matched_family_bases": group_row.get("oewn_derivation_matched_family_bases", ""),
                "oewn_derivation_matched_anchor_words": group_row.get("oewn_derivation_matched_anchor_words", ""),
                "oewn_derivation_match_relation_count": group_row.get("oewn_derivation_match_relation_count", ""),
                "source_name": group_row.get("source_name", ""),
                "source_license": group_row.get("source_license", ""),
                "source_url": group_row.get("source_url", ""),
                "source_citation": group_row.get("source_citation", ""),
                "review_decision": "",
                "accepted_family_base": "",
                "decision_evidence": "",
                "reviewer_notes": "",
                "override_inflection_flag": "false",
                "reviewed_by": "",
                "reviewed_at": "",
            }
            writer.writerow(row)
            included_bases.add(base)
            rows_written += 1
    summary = {
        "template_rows": rows_written,
        "family_group_count": len(included_bases),
        "oewn_confirmed_only": oewn_confirmed_only,
        "filter_policy": (
            "Requires a direct OEWN derivation match on this curated family base, an OEWN POS match, "
            "and no common inflection-pattern flag. Still requires human review."
            if oewn_confirmed_only else "All candidate-to-curated-family memberships."
        ),
        "allowed_decisions": DECISIONS,
        "automatic_import": False,
        "production_files_modified": False,
        "instructions": (
            "Fill review_decision and required evidence/notes. An accepted row remains a proposal; "
            "this template does not update Boku vocabulary or family data."
        ),
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--group-index", type=Path, default=Path("dataset-audit/morphynet-curated-family-review-index.csv"))
    parser.add_argument("--ranked", type=Path, default=Path("dataset-audit/morphynet-prioritized-candidates.csv"))
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/family-review-decisions-template.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/family-review-template-summary.json"))
    parser.add_argument("--oewn-confirmed-only", action="store_true")
    args = parser.parse_args()
    print(json.dumps(generate_template(
        args.group_index, args.ranked, args.output, args.summary, args.oewn_confirmed_only
    ), indent=2))


if __name__ == "__main__":
    main()
