#!/usr/bin/env python3
"""Add Linguabase core familiarity signals to source-only family review evidence."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from morphynet_family_queue import norm

LINGUABASE_SOURCE = "Linguabase vocabulary core v1.1 (November 2026)"
LINGUABASE_LICENSE = "CC0 1.0 Universal"
LINGUABASE_URL = "https://huggingface.co/datasets/linguabase/linguabase"
LINGUABASE_DOI = "https://doi.org/10.5281/zenodo.20788427"


def format_value(value) -> str:
    return "" if value is None else str(value)


def enrich_with_linguabase(
    evidence_path: Path, core_metadata: dict[str, dict],
    output_path: Path, summary_path: Path,
) -> dict:
    with evidence_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    enriched = []
    source_counts = Counter()
    match_rows = Counter()
    matched_words = set()
    unique_words = set()

    for row in rows:
        candidates = {
            norm(value) for value in (row.get("candidate_words") or "").split(";")
            if norm(value)
        }
        unique_words.update(candidates)
        matches = {
            word: core_metadata[word] for word in sorted(candidates) if word in core_metadata
        }
        matched_words.update(matches)
        source_kind = row.get("source_kind", "unknown")
        source_counts[source_kind] += 1
        match_rows[source_kind] += int(bool(matches))
        ordered = list(matches.items())
        row.update({
            "linguabase_core_match": "yes" if matches else "no",
            "linguabase_core_candidate_words": ";".join(word for word, _ in ordered),
            "linguabase_familiarity_scores": ";".join(
                format_value(meta.get("familiarity_score")) for _, meta in ordered
            ),
            "linguabase_familiarity_ranks": ";".join(
                format_value(meta.get("familiarity_rank")) for _, meta in ordered
            ),
            "linguabase_is_mwe_values": ";".join(
                format_value(meta.get("is_mwe")) for _, meta in ordered
            ),
            "linguabase_n_words_values": ";".join(
                format_value(meta.get("n_words")) for _, meta in ordered
            ),
            "linguabase_source": LINGUABASE_SOURCE,
            "linguabase_license": LINGUABASE_LICENSE,
            "linguabase_url": LINGUABASE_URL,
            "linguabase_doi": LINGUABASE_DOI,
        })
        enriched.append(row)

    fields = list(enriched[0].keys()) if enriched else []
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(enriched)

    summary = {
        "review_rows_enriched": len(enriched),
        "unique_candidate_words": len(unique_words),
        "unique_candidate_words_in_linguabase_core": len(matched_words),
        "rows_with_any_core_match": sum(match_rows.values()),
        "rows_without_core_match": len(enriched) - sum(match_rows.values()),
        "rows_with_core_match_by_source": dict(sorted(match_rows.items())),
        "rows_by_source": dict(sorted(source_counts.items())),
        "linguabase_source": LINGUABASE_SOURCE,
        "linguabase_license": LINGUABASE_LICENSE,
        "linguabase_url": LINGUABASE_URL,
        "linguabase_doi": LINGUABASE_DOI,
        "interpretation": (
            "Core presence and familiarity metadata are weak discovery/editorial signals only. "
            "They do not validate spelling, POS, derivation, sense identity, or learner suitability."
        ),
        "automatic_import": False,
        "production_files_modified": False,
        "output_file": output_path.name,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def load_core_metadata(parquet_path: Path) -> dict[str, dict]:
    import pyarrow.parquet as pq

    table = pq.read_table(
        parquet_path,
        columns=["word", "familiarity_score", "familiarity_rank", "is_mwe", "n_words"],
    )
    metadata = {}
    for word, score, rank, is_mwe, n_words in zip(
        table.column("word").to_pylist(),
        table.column("familiarity_score").to_pylist(),
        table.column("familiarity_rank").to_pylist(),
        table.column("is_mwe").to_pylist(),
        table.column("n_words").to_pylist(),
    ):
        key = norm(word)
        if key:
            metadata[key] = {
                "familiarity_score": score,
                "familiarity_rank": rank,
                "is_mwe": is_mwe,
                "n_words": n_words,
            }
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--core-parquet", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-evidence-with-linguabase.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-linguabase-summary.json"))
    args = parser.parse_args()
    summary = enrich_with_linguabase(
        args.evidence, load_core_metadata(args.core_parquet), args.output, args.summary
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
