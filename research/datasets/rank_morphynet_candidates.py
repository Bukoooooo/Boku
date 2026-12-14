#!/usr/bin/env python3
"""Rank MorphyNet review candidates using Linguabase core as a weak signal only."""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

LINGUABASE_SOURCE = "Linguabase vocabulary core v1.1 (November 2026)"
LINGUABASE_LICENSE = "CC0 1.0 Universal"
LINGUABASE_URL = "https://huggingface.co/datasets/linguabase/linguabase"
LINGUABASE_DOI = "https://doi.org/10.5281/zenodo.20788427"


def norm(value: str | None) -> str:
    return re.sub(r"\s+", " ", (value or "").strip().casefold())


def rank_candidates(index_path: Path, core_words: set[str], output_path: Path) -> dict:
    rows = []
    with index_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            word = norm(row.get("candidate_word"))
            in_core = word in core_words
            status = row["review_status"]
            if status == "manual_review_multiword":
                band, rank = "manual_multiword_review", 4
            elif status == "already_in_vocabulary_family_review":
                band, rank = "existing_boku_family_link", 1
            elif in_core:
                band, rank = "linguabase_core_discovery", 2
            else:
                band, rank = "outside_core_discovery", 3
            source_pos = {x for x in row.get("source_pos_values", "").split(";") if x}
            target_pos = {x for x in row.get("target_pos_values", "").split(";") if x}
            row.update({
                "linguabase_core_match": "yes" if in_core else "no",
                "priority_band": band,
                "priority_rank": str(rank),
                "possible_pos_change": "yes" if source_pos != target_pos else "no",
                "linguabase_source": LINGUABASE_SOURCE,
                "linguabase_license": LINGUABASE_LICENSE,
                "linguabase_url": LINGUABASE_URL,
                "linguabase_doi": LINGUABASE_DOI,
            })
            rows.append(row)
    rows.sort(key=lambda r: (
        int(r["priority_rank"]),
        -int(r["relation_count"]),
        norm(r["candidate_word"]),
    ))
    fields = list(rows[0].keys()) if rows else [
        "candidate_word", "review_status", "relation_count", "priority_band",
        "priority_rank", "linguabase_core_match", "possible_pos_change",
        "linguabase_source", "linguabase_license", "linguabase_url", "linguabase_doi",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    bands = Counter(row["priority_band"] for row in rows)
    return {
        "unique_candidates_ranked": len(rows),
        "linguabase_core_matches": sum(row["linguabase_core_match"] == "yes" for row in rows),
        "linguabase_core_match_pct": round(
            100 * sum(row["linguabase_core_match"] == "yes" for row in rows) / len(rows), 2
        ) if rows else 0,
        "priority_band_counts": dict(sorted(bands.items())),
        "priority_policy": {
            "1": "Existing Boku vocabulary word not yet represented in a curated family.",
            "2": "New single-word candidate found in Linguabase core; weak familiarity signal only.",
            "3": "New single-word candidate outside Linguabase core.",
            "4": "Multiword candidate requiring manual review.",
        },
        "warning": (
            "Linguabase core membership is not a correctness, frequency, learner-level, "
            "or derivational-validity label. Relation counts are within-source evidence "
            "counts, not independent corroboration."
        ),
        "automatic_import": False,
        "production_files_modified": False,
        "linguabase_source": LINGUABASE_SOURCE,
        "linguabase_license": LINGUABASE_LICENSE,
        "linguabase_url": LINGUABASE_URL,
        "linguabase_doi": LINGUABASE_DOI,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", type=Path, default=Path("dataset-audit/morphynet-unique-candidate-index.csv"))
    parser.add_argument("--core-parquet", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/morphynet-prioritized-candidates.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/morphynet-priority-summary.json"))
    args = parser.parse_args()
    import pyarrow.parquet as pq
    table = pq.read_table(args.core_parquet, columns=["word"])
    core_words = {norm(word) for word in table.column("word").to_pylist() if norm(word)}
    summary = rank_candidates(args.index, core_words, args.output)
    summary["linguabase_core_unique_words"] = len(core_words)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "summary": str(args.summary), **summary}, indent=2))


if __name__ == "__main__":
    main()
