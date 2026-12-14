#!/usr/bin/env python3
"""Build Boku-anchored Etymology-DB/MorphyNet reconciliation queues."""
from __future__ import annotations

import argparse
import csv
import gzip
import json
from collections import Counter
from pathlib import Path

from audit_etymology_db import LEXEME_DERIVATION_RELATIONS, load_codes
from morphynet_family_queue import build_queue, load_families, load_family_map, load_words, norm

ETYMOLOGY_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"
MORPHYNET_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"


def pair_key(left: str, right: str) -> tuple[str, str] | None:
    a, b = norm(left), norm(right)
    if not a or not b or a == b:
        return None
    return tuple(sorted((a, b)))


def load_english_lexeme_pairs(source: Path, codes_path: Path) -> set[tuple[str, str]]:
    names = load_codes(codes_path)
    english_codes = {code for code, name in names.items() if name.casefold() == "english"}
    english_names = {name.casefold() for name in names.values() if name.casefold() == "english"}
    pairs = set()
    with gzip.open(source, "rt", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            lang = (row.get("lang") or "").strip()
            related_lang = (row.get("related_lang") or "").strip()
            if not (
                (lang in english_codes or lang.casefold() in english_names)
                and (related_lang in english_codes or related_lang.casefold() in english_names)
            ):
                continue
            if (row.get("reltype") or "").strip() not in LEXEME_DERIVATION_RELATIONS:
                continue
            key = pair_key(row.get("term", ""), row.get("related_term", ""))
            if key:
                pairs.add(key)
    return pairs


def build_reconciliation(
    etymology_source: Path,
    etymology_queue: Path,
    morphynet_source: Path,
    vocabulary_path: Path,
    families_path: Path,
    codes_path: Path,
    output_dir: Path,
) -> dict:
    vocabulary = load_words(vocabulary_path)
    family_words = load_families(families_path)
    family_map = load_family_map(families_path)
    known_words = vocabulary | family_words
    etymology_pairs = load_english_lexeme_pairs(etymology_source, codes_path)

    output_dir.mkdir(parents=True, exist_ok=True)
    morphynet_raw_queue = output_dir / "_morphynet-boku-candidate-queue.csv"
    build_counts = build_queue(
        morphynet_source, known_words, family_words, family_map, morphynet_raw_queue
    )
    morphynet_pairs = set()
    with morphynet_source.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.reader(handle, delimiter="\t"):
            if len(row) == 6:
                key = pair_key(row[0], row[1])
                if key:
                    morphynet_pairs.add(key)

    etymology_output = output_dir / "etymology-db-lexeme-derivation-boku-crosscheck.csv"
    etymology_fields = None
    edb_rows = 0
    edb_pairs = set()
    edb_words = set()
    edb_family_memberships = set()
    edb_statuses = Counter()
    edb_unique_status_pairs: dict[str, set[tuple[str, str]]] = {}
    with etymology_queue.open(encoding="utf-8", newline="") as src, etymology_output.open(
        "w", encoding="utf-8", newline=""
    ) as dst:
        reader = csv.DictReader(src)
        etymology_fields = list(reader.fieldnames or []) + ["morphynet_pair_status"]
        writer = csv.DictWriter(dst, fieldnames=etymology_fields)
        writer.writeheader()
        for row in reader:
            if row.get("relation_category") != "lexeme_derivation_relation":
                continue
            key = pair_key(row.get("candidate_term", ""), row.get("known_anchor", ""))
            if not key:
                continue
            status = "shared_with_morphynet" if key in morphynet_pairs else "etymology_db_only_vs_morphynet"
            row["morphynet_pair_status"] = status
            writer.writerow(row)
            edb_rows += 1
            edb_pairs.add(key)
            edb_words.add(norm(row.get("candidate_term", "")))
            edb_statuses[status] += 1
            edb_unique_status_pairs.setdefault(status, set()).add(key)
            for base in (row.get("anchor_family_bases") or "").split(";"):
                if base.strip():
                    edb_family_memberships.add((norm(base), norm(row.get("candidate_term", ""))))

    morphynet_output = output_dir / "morphynet-boku-lexeme-pair-crosscheck.csv"
    morphynet_rows = 0
    morphynet_candidate_pairs = set()
    morphynet_candidate_words = set()
    morphynet_family_memberships = set()
    morphynet_statuses = Counter()
    morphynet_unique_status_pairs: dict[str, set[tuple[str, str]]] = {}
    with morphynet_raw_queue.open(encoding="utf-8", newline="") as src, morphynet_output.open(
        "w", encoding="utf-8", newline=""
    ) as dst:
        reader = csv.DictReader(src)
        fields = list(reader.fieldnames or []) + ["etymology_db_pair_status"]
        writer = csv.DictWriter(dst, fieldnames=fields)
        writer.writeheader()
        for row in reader:
            key = pair_key(row.get("candidate_word", ""), row.get("known_anchor", ""))
            if not key:
                continue
            status = "shared_with_etymology_db" if key in etymology_pairs else "morphynet_only_vs_etymology_db"
            row["etymology_db_pair_status"] = status
            writer.writerow(row)
            morphynet_rows += 1
            morphynet_candidate_pairs.add(key)
            morphynet_candidate_words.add(norm(row.get("candidate_word", "")))
            morphynet_statuses[status] += 1
            morphynet_unique_status_pairs.setdefault(status, set()).add(key)
            for base in (row.get("anchor_family_bases") or "").split(";"):
                if base.strip():
                    morphynet_family_memberships.add((norm(base), norm(row.get("candidate_word", ""))))

    morphynet_raw_queue.unlink(missing_ok=True)
    summary = {
        "etymology_db_source_commit": ETYMOLOGY_COMMIT,
        "morphynet_dataset_revision": MORPHYNET_REVISION,
        "etymology_db_global_english_lexeme_pairs": len(etymology_pairs),
        "morphynet_global_english_pairs": len(morphynet_pairs),
        "etymology_db_boku_candidate_rows": edb_rows,
        "etymology_db_boku_unique_candidate_anchor_pairs": len(edb_pairs),
        "etymology_db_boku_unique_candidate_words": len(edb_words),
        "etymology_db_boku_family_candidate_memberships": len(edb_family_memberships),
        "etymology_db_boku_pair_status_row_counts": dict(sorted(edb_statuses.items())),
        "etymology_db_boku_unique_pair_status_counts": {
            status: len(pairs) for status, pairs in sorted(edb_unique_status_pairs.items())
        },
        "morphynet_boku_candidate_rows": morphynet_rows,
        "morphynet_boku_unique_candidate_anchor_pairs": len(morphynet_candidate_pairs),
        "morphynet_boku_unique_candidate_words": len(morphynet_candidate_words),
        "morphynet_boku_family_candidate_memberships": len(morphynet_family_memberships),
        "morphynet_boku_pair_status_row_counts": dict(sorted(morphynet_statuses.items())),
        "morphynet_boku_unique_pair_status_counts": {
            status: len(pairs) for status, pairs in sorted(morphynet_unique_status_pairs.items())
        },
        "morphynet_queue_build_counts": build_counts,
        "pair_policy": "Undirected normalized lexical pairs; relation direction, POS, sense, and derivational correctness still require review.",
        "lineage_warning": "Both sources are Wiktionary-derived and are not independent corroboration.",
        "automatic_import": False,
        "production_files_modified": False,
        "outputs": [etymology_output.name, morphynet_output.name],
    }
    (output_dir / "etymology-morphynet-boku-reconciliation-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--etymology-source", type=Path, required=True)
    parser.add_argument("--etymology-queue", type=Path, required=True)
    parser.add_argument("--morphynet-source", type=Path, required=True)
    parser.add_argument("--vocabulary", type=Path, default=Path("vocabulary.json"))
    parser.add_argument("--families", type=Path, default=Path("word-families.json"))
    parser.add_argument("--codes", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("dataset-audit/etymology-db"))
    args = parser.parse_args()
    result = build_reconciliation(
        args.etymology_source, args.etymology_queue, args.morphynet_source,
        args.vocabulary, args.families, args.codes, args.output_dir
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
