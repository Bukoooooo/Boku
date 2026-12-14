#!/usr/bin/env python3
"""Rank MorphyNet review candidates using Linguabase familiarity metadata as a weak signal."""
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


def rank_candidates(index_path: Path, core_metadata: dict[str, dict], output_path: Path) -> dict:
    rows = []
    with index_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            word = norm(row.get("candidate_word"))
            metadata = core_metadata.get(word)
            in_core = metadata is not None
            status = row["review_status"]
            anchor_types = {x for x in row.get("anchor_statuses", "").split(";") if x}
            has_curated_family_anchor = "curated_family_anchor" in anchor_types
            if status == "manual_review_multiword":
                band, rank = "manual_multiword_review", 6
            elif status == "already_in_vocabulary_family_review" and has_curated_family_anchor:
                band, rank = "existing_word_curated_family_link", 1
            elif status == "new_vocabulary_candidate_review" and has_curated_family_anchor:
                band, rank = "new_word_curated_family_extension", 2
            elif status == "already_in_vocabulary_family_review":
                band, rank = "existing_word_vocabulary_relation_review", 3
            elif in_core:
                band, rank = "linguabase_core_discovery", 4
            else:
                band, rank = "outside_core_discovery", 5
            source_pos = {x for x in row.get("source_pos_values", "").split(";") if x}
            target_pos = {x for x in row.get("target_pos_values", "").split(";") if x}
            row.update({
                "linguabase_core_match": "yes" if in_core else "no",
                "linguabase_familiarity_score": str(metadata.get("familiarity_score", "")) if metadata else "",
                "linguabase_familiarity_rank": str(metadata.get("familiarity_rank", "")) if metadata else "",
                "linguabase_is_mwe": str(metadata.get("is_mwe", "")) if metadata else "",
                "linguabase_n_words": str(metadata.get("n_words", "")) if metadata else "",
                "priority_band": band,
                "priority_rank": str(rank),
                "possible_pos_change": "yes" if source_pos != target_pos else "no",
                "linguabase_source": LINGUABASE_SOURCE,
                "linguabase_license": LINGUABASE_LICENSE,
                "linguabase_url": LINGUABASE_URL,
                "linguabase_doi": LINGUABASE_DOI,
            })
            rows.append(row)

    def sort_key(row):
        band = int(row["priority_rank"])
        if band == 2:
            familiarity_rank = row.get("linguabase_familiarity_rank", "")
            try:
                familiar_order = int(float(familiarity_rank))
            except (TypeError, ValueError):
                familiar_order = 2**63 - 1
            return (band, familiar_order, -int(row["relation_count"]), norm(row["candidate_word"]))
        return (band, 0, -int(row["relation_count"]), norm(row["candidate_word"]))

    rows.sort(key=sort_key)
    fields = list(rows[0].keys()) if rows else [
        "candidate_word", "review_status", "relation_count", "priority_band",
        "priority_rank", "linguabase_core_match", "linguabase_familiarity_score",
        "linguabase_familiarity_rank", "linguabase_is_mwe", "linguabase_n_words",
        "possible_pos_change", "linguabase_source", "linguabase_license",
        "linguabase_url", "linguabase_doi",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    bands = Counter(row["priority_band"] for row in rows)
    core_matches = sum(row["linguabase_core_match"] == "yes" for row in rows)
    return {
        "unique_candidates_ranked": len(rows),
        "linguabase_core_matches": core_matches,
        "linguabase_core_match_pct": round(100 * core_matches / len(rows), 2) if rows else 0,
        "priority_band_counts": dict(sorted(bands.items())),
        "priority_policy": {
            "1": "Existing Boku word directly linked to a curated family anchor.",
            "2": "New single-word candidate directly linked to a curated family anchor.",
            "3": "Existing Boku word linked only to a vocabulary-only anchor; family root/group needs review.",
            "4": "New single-word candidate found in Linguabase core; sort by publisher familiarity rank, then relation count.",
            "5": "New single-word candidate outside Linguabase core.",
            "6": "Multiword candidate requiring manual review.",
        },
        "warning": (
            "Linguabase familiarity score/rank is a weak publisher-provided signal, not "
            "a correctness, frequency, CEFR, or derivational-validity label. Relation "
            "counts are within-source evidence counts, not independent corroboration."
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
    table = pq.read_table(
        args.core_parquet,
        columns=["word", "familiarity_score", "familiarity_rank", "is_mwe", "n_words"],
    )
    core_metadata = {}
    for word, score, rank, is_mwe, n_words in zip(
        table.column("word").to_pylist(),
        table.column("familiarity_score").to_pylist(),
        table.column("familiarity_rank").to_pylist(),
        table.column("is_mwe").to_pylist(),
        table.column("n_words").to_pylist(),
    ):
        key = norm(word)
        if key:
            core_metadata[key] = {
                "familiarity_score": score,
                "familiarity_rank": rank,
                "is_mwe": is_mwe,
                "n_words": n_words,
            }
    summary = rank_candidates(args.index, core_metadata, args.output)
    summary["linguabase_core_unique_words"] = len(core_metadata)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "summary": str(args.summary), **summary}, indent=2))


if __name__ == "__main__":
    main()
