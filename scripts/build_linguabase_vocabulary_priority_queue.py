#!/usr/bin/env python3
"""Build a deduplicated, evidence-tiered Linguabase single-word review queue.

This is prioritization only. It does not infer POS, assess content safety, or
approve vocabulary entries.
"""
import argparse
import csv
import gzip
import json
from collections import Counter
from pathlib import Path


PRIORITY = {
    (True, True): ("P1_core_with_lexical_pos_evidence", 1),
    (True, False): ("P2_core_without_lexical_pos_evidence", 2),
    (False, True): ("P3_full_with_lexical_pos_evidence", 3),
    (False, False): ("P4_full_without_lexical_pos_evidence", 4),
}


def build_queue(args):
    stats = Counter()
    seen = set()
    input_fields = None
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source, \
         gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
        reader = csv.DictReader(source, delimiter="\t")
        required = {"word", "in_core", "is_mwe", "in_boku_vocabulary", "morphynet_pos", "wordnet_pos"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Input is missing columns: {sorted(required - set(reader.fieldnames or []))}")
        input_fields = list(reader.fieldnames)
        fields = list(dict.fromkeys(input_fields + ["review_priority", "review_priority_rank", "pos_evidence_sources"]))
        writer = csv.DictWriter(target, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in reader:
            word = row.get("word", "")
            if not word:
                stats["rows_missing_word"] += 1
                continue
            is_mwe = row.get("is_mwe", "").lower() == "true" or " " in word
            in_boku = row.get("in_boku_vocabulary", "").lower() == "true"
            if is_mwe:
                stats["multiword_rows_excluded"] += 1
                continue
            if in_boku:
                stats["existing_boku_rows_excluded"] += 1
                continue
            stats["single_word_missing_boku_rows"] += 1
            key = word.casefold()
            if key in seen:
                stats["duplicate_casefolded_candidate_rows_excluded"] += 1
                continue
            seen.add(key)
            in_core = row.get("in_core", "").lower() == "true"
            morphynet_pos = row.get("morphynet_pos", "").strip()
            wordnet_pos = row.get("wordnet_pos", "").strip()
            has_morphynet = bool(morphynet_pos)
            has_wordnet = bool(wordnet_pos)
            has_pos = has_morphynet or has_wordnet
            label, rank = PRIORITY[(in_core, has_pos)]
            stats[label] += 1
            scowl_attested = row.get("scowl_attested", "").strip().lower() == "true"
            stats[f"{label}_scowl_attested"] += int(scowl_attested)
            stats[f"{label}_not_scowl_attested"] += int(not scowl_attested)
            out = dict(row)
            out["review_priority"] = label
            out["review_priority_rank"] = rank
            out["pos_evidence_sources"] = "|".join(
                source for source, present in (("MorphyNet", has_morphynet), ("WordNet", has_wordnet))
                if present
            )
            writer.writerow(out)

    stats["unique_single_word_candidates"] = len(seen)
    stats["human_approvals"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/build_linguabase_vocabulary_priority_queue.py",
        "source": "build/linguabase-vocabulary-candidates.tsv.gz",
        "policy": {
            "prioritization_only": True,
            "no_pos_inferred": True,
            "no_content_safety_assessed": True,
            "no_vocabulary_entry_approved": True,
            "deduplication_key": "casefolded_word; first source row retained",
        },
        "priority_definitions": {
            "P1_core_with_lexical_pos_evidence": "Core single-word candidates with direct MorphyNet or WordNet POS evidence; POS still requires review.",
            "P2_core_without_lexical_pos_evidence": "Core single-word candidates without direct MorphyNet or WordNet POS evidence.",
            "P3_full_with_lexical_pos_evidence": "Non-core single-word candidates with direct MorphyNet or WordNet POS evidence.",
            "P4_full_without_lexical_pos_evidence": "Non-core single-word candidates without direct MorphyNet or WordNet POS evidence.",
        },
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Linguabase single-word vocabulary priority queue", "",
        "This queue prioritizes review effort only. It does not establish lexical validity, infer POS, assess content safety, or approve entries.", "",
        "## Priority tiers", "",
        "| Tier | Meaning |", "|---|---|",
        "| P1 | Core, with MorphyNet or WordNet POS evidence |",
        "| P2 | Core, without MorphyNet or WordNet POS evidence |",
        "| P3 | Full-only, with MorphyNet or WordNet POS evidence |",
        "| P4 | Full-only, without MorphyNet or WordNet POS evidence |", "",
        "Familiarity and core ranks remain in each row for sorting within a tier. Direct POS evidence from MorphyNet and WordNet is a review signal, not a final POS assignment. The first source row for each case-folded spelling is retained; all original rows remain in the upstream audit export.", "",
        "## Counts", "",
    ]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in sorted(stats.items()))
    lines += ["", "Human approvals: **0**", "Production approvals: **0**", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-vocabulary-priority-queue.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-vocabulary-priority-queue.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-vocabulary-priority-queue.md"))
    build_queue(parser.parse_args())


if __name__ == "__main__":
    main()
