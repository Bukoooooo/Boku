#!/usr/bin/env python3
"""Build a ranked review sample of high-priority Linguabase core vocabulary.

This creates a human-review worklist, not a dictionary import. Core rank is a
source prioritization signal only. It does not prove lexical validity, POS,
meaning, safety, or learner suitability.
"""
import argparse
import csv
import gzip
import heapq
import json
import re
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path


def surface_flags(word):
    lower = word.casefold()
    flags = []
    if word != word.lower():
        flags.append("capitalization_or_proper_name_review")
    if "-" in word:
        flags.append("hyphenated_form_review")
    if "'" in word:
        flags.append("apostrophe_or_contraction_review")
    if any(char.isdigit() for char in word):
        flags.append("contains_digit_review")
    if re.search(r"(?:n't|'re|'ve|'ll|'d|'m|'s)$", lower):
        flags.append("possible_contraction_review")
    if lower.endswith("ing"):
        flags.append("possible_ing_inflection_or_lexeme_review")
    if lower.endswith("ed"):
        flags.append("possible_ed_inflection_or_lexeme_review")
    if lower.endswith("s") and not lower.endswith(("ss", "us", "is")):
        flags.append("possible_plural_or_third_person_s_review")
    if lower.endswith(("er", "est")):
        flags.append("possible_comparative_or_lexeme_review")
    if lower.endswith(("ly", "ness", "ment", "tion", "able", "ible", "ful", "less")):
        flags.append("possible_derivational_morphology_review")
    return flags


def content_safety_triage(rating):
    """Flag source-rating review priority without making a safety decision."""
    if rating == "G":
        return "source_G_rating_pending_human_review"
    if rating == "PG":
        return "source_PG_rating_pending_human_review"
    if rating in {"PG-13", "R", "X"}:
        return "elevated_source_rating_hold_pending_human_review"
    if rating == "missing_scores_labels":
        return "missing_source_labels_hold_pending_human_review"
    if rating == "rating_missing":
        return "missing_rating_hold_pending_human_review"
    if rating == "conflicting_duplicate_ratings":
        return "conflicting_ratings_hold_pending_human_review"
    return "unrecognized_rating_hold_pending_human_review"


def build(args):
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    required = {
        "word", "in_core", "core_rank", "familiarity_rank",
        "in_boku_vocabulary", "is_mwe", "review_priority",
        "source_row_id", "source_revision", "morphynet_pos", "wordnet_pos",
        "scowl_attested", "scores_labels_match_status",
        "content_rating_values", "sensitivity_values",
        "content_rating_review_bucket", "content_safety_review_status",
    }

    with tempfile.TemporaryDirectory(prefix="boku-core-word-review-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "core.sqlite"))
        db.execute(
            "CREATE TABLE candidates (core_rank INTEGER NOT NULL, familiarity_rank INTEGER, "
            "word TEXT NOT NULL, row_json TEXT NOT NULL, PRIMARY KEY(core_rank, word))"
        )
        with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source, delimiter="\t")
            missing = required - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"Input is missing columns: {sorted(missing)}")
            input_fields = list(reader.fieldnames)
            for row in reader:
                stats["input_rows"] += 1
                if row.get("in_core", "").lower() != "true":
                    stats["non_core_rows_excluded"] += 1
                    continue
                if row.get("in_boku_vocabulary", "").lower() == "true":
                    stats["existing_boku_rows_excluded"] += 1
                    continue
                if row.get("is_mwe", "").lower() == "true" or " " in row.get("word", ""):
                    stats["multiword_rows_excluded"] += 1
                    continue
                try:
                    core_rank = int(row.get("core_rank", ""))
                except (TypeError, ValueError):
                    stats["missing_or_invalid_core_rank_excluded"] += 1
                    continue
                try:
                    familiarity_rank = int(row.get("familiarity_rank", ""))
                except (TypeError, ValueError):
                    familiarity_rank = None
                db.execute(
                    "INSERT OR IGNORE INTO candidates VALUES (?, ?, ?, ?)",
                    (core_rank, familiarity_rank, row["word"],
                     json.dumps(row, ensure_ascii=False, separators=(",", ":"))),
                )
                stats["eligible_core_single_word_rows"] += 1
        db.commit()
        stats["eligible_unique_core_single_word_candidates"] = db.execute(
            "SELECT COUNT(*) FROM candidates"
        ).fetchone()[0]

        query = db.execute(
            "SELECT core_rank, familiarity_rank, word, row_json FROM candidates "
            "ORDER BY core_rank ASC, "
            "CASE WHEN familiarity_rank IS NULL THEN 1 ELSE 0 END ASC, "
            "familiarity_rank ASC, word COLLATE BINARY ASC LIMIT ?",
            (args.limit,),
        )
        counts = Counter()
        rating_counts = Counter()
        safety_triage_counts = Counter()
        pos_counts = Counter()
        output_fields = list(dict.fromkeys(input_fields + [
            "core_review_rank", "selection_rule", "surface_review_flags",
            "core_review_status", "core_review_approved", "content_safety_triage",
        ]))
        with gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=output_fields, delimiter="\t",
                                     lineterminator="\n")
            writer.writeheader()
            for sample_rank, (core_rank, familiarity_rank, word, row_json) in enumerate(query, 1):
                row = json.loads(row_json)
                flags = surface_flags(word)
                row.update({
                    "core_review_rank": sample_rank,
                    "selection_rule": f"lowest {args.limit} core_rank values among single-word candidates not already in Boku",
                    "surface_review_flags": "|".join(flags),
                    "core_review_status": "pending_human_review",
                    "core_review_approved": "false",
                })
                writer.writerow(row)
                counts["selected_candidates"] += 1
                counts["with_direct_pos_evidence"] += int(bool(
                    row.get("morphynet_pos", "").strip() or row.get("wordnet_pos", "").strip()
                ))
                counts["without_direct_pos_evidence"] += int(not bool(
                    row.get("morphynet_pos", "").strip() or row.get("wordnet_pos", "").strip()
                ))
                counts["scowl_attested"] += int(row.get("scowl_attested", "").lower() == "true")
                counts["capitalization_or_proper_name_review"] += int(
                    "capitalization_or_proper_name_review" in flags
                )
                counts["possible_contraction_review"] += int(
                    "possible_contraction_review" in flags
                )
                counts["possible_inflection_review"] += int(any(
                    flag in flags for flag in (
                        "possible_ing_inflection_or_lexeme_review",
                        "possible_ed_inflection_or_lexeme_review",
                        "possible_plural_or_third_person_s_review",
                        "possible_comparative_or_lexeme_review",
                    )
                ))
                rating = row.get("content_rating_review_bucket", "missing_scores_labels")
                rating_counts[rating] += 1
                triage = content_safety_triage(rating)
                row["content_safety_triage"] = triage
                safety_triage_counts[triage] += 1
                priority = row.get("review_priority", "unknown")
                pos_counts[priority] += 1

        stats.update(counts)
        summary = {
            "schema_version": 1,
            "generated_by": "scripts/build_linguabase_core_word_review_sample.py",
            "source": "build/linguabase-vocabulary-safety-review.tsv.gz",
            "selection": {
                "limit": args.limit,
                "sort": ["core_rank ascending", "familiarity_rank ascending", "word binary ascending"],
                "filters": [
                    "in_core=true",
                    "in_boku_vocabulary!=true",
                    "single-word form only",
                ],
                "core_rank_is_prioritization_not_validity": True,
                "source_rows_are_not_dictionary_approvals": True,
            },
            "policy": {
                "all_selected_entries_pending_human_review": True,
                "no_pos_inferred": True,
                "surface_flags_are_review_hints_only": True,
                "source_content_ratings_are_not_safety_approvals": True,
                "elevated_or_missing_rating_labels_receive_explicit_review_hold": True,
                "rating_triage_does_not_exclude_or_approve_entries": True,
                "no_vocabulary_entries_approved": True,
                "no_production_approvals": True,
            },
            "stats": dict(stats),
            "review_priority_counts": dict(sorted(pos_counts.items())),
            "content_rating_review_bucket_counts": dict(sorted(rating_counts.items())),
            "content_safety_triage_counts": dict(sorted(safety_triage_counts.items())),
        }
        args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
                                encoding="utf-8")
        lines = [
            "# Linguabase top-core vocabulary review sample", "",
            "This is a ranked human-review sample, not a dictionary import or an approval list.", "",
            f"- Selected entries: **{counts['selected_candidates']:,}**",
            f"- Eligible core single-word candidates in source queue: **{stats['eligible_unique_core_single_word_candidates']:,}**",
            f"- Direct MorphyNet/WordNet POS evidence: **{counts['with_direct_pos_evidence']:,}**",
            f"- No direct MorphyNet/WordNet POS evidence: **{counts['without_direct_pos_evidence']:,}**",
            f"- SCOWL-attested: **{counts['scowl_attested']:,}**",
            f"- Capitalization/proper-name review flags: **{counts['capitalization_or_proper_name_review']:,}**",
            f"- Possible contraction flags: **{counts['possible_contraction_review']:,}**",
            f"- Possible inflection/degree-form flags: **{counts['possible_inflection_review']:,}**", "",
            "## Review constraints", "",
            "- Core rank is a prioritization signal, not proof of frequency, lexical validity, or learner value.",
            "- MorphyNet and WordNet POS fields are source evidence only; this script does not infer POS.",
            "- Surface-form flags identify cases needing attention; they do not classify a form as inflection or derivation.",
            "- Linguabase content ratings and sensitivity labels remain screening signals. Every entry is pending human safety review.",
            "- No entries are approved for Boku or production.", "",
            "## Content-rating review buckets", "",
            "| Source bucket | Entries |", "|---|---:|",
        ]
        lines.extend(f"| {key} | {value:,} |" for key, value in sorted(rating_counts.items()))
        lines += ["", "## Safety-triage interpretation", "",
                  "Source ratings are screening labels only. PG-13, R, X, missing, conflicting, and unrecognized labels receive an explicit review hold. G and PG labels also remain pending human review. No rating is treated as a safety approval, and no entry is removed from this research sample solely by rating.", "",
                  "| Safety-triage bucket | Entries |", "|---|---:|"]
        lines.extend(f"| {key} | {value:,} |" for key, value in sorted(safety_triage_counts.items()))
        lines += ["", "## Source content-rating buckets", "", "| Source bucket | Entries |", "|---|---:|"]
        lines.extend(f"| {key} | {value:,} |" for key, value in sorted(rating_counts.items()))
        lines += ["", "## Candidate review priority tiers", "",
                  "| Existing queue tier | Entries |", "|---|---:|"]
        lines.extend(f"| {key} | {value:,} |" for key, value in sorted(pos_counts.items()))
        lines += ["", "The compressed TSV contains the complete selected review sample and retains original source row IDs, rank fields, lexical evidence, and content-label evidence.", ""]
        args.report.write_text("\n".join(lines), encoding="utf-8")
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-core-word-review-sample.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-core-word-review-sample.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-core-word-review-sample.md"))
    parser.add_argument("--limit", type=int, default=5000)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    build(args)


if __name__ == "__main__":
    main()
