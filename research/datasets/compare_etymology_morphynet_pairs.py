#!/usr/bin/env python3
"""Compare English Etymology-DB and MorphyNet lexical pairs without treating them as independent evidence."""
from __future__ import annotations

import argparse
import csv
import gzip
import json
from pathlib import Path

from audit_etymology_db import AFFIX_COMPONENT_RELATIONS, LEXEME_DERIVATION_RELATIONS, WORD_FORMATION_RELATIONS, load_codes
from morphynet_family_queue import norm

SOURCE_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"


def pair_key(left: str, right: str) -> tuple[str, str] | None:
    a, b = norm(left), norm(right)
    if not a or not b or a == b:
        return None
    return tuple(sorted((a, b)))


def compare_pairs(etymology_path: Path, morphynet_path: Path, codes_path: Path) -> dict:
    names = load_codes(codes_path)
    english_codes = {code for code, name in names.items() if name.casefold() == "english"}
    english_names = {name.casefold() for name in names.values() if name.casefold() == "english"}
    if names.get("en", "").casefold() == "english":
        english_codes.add("en")

    morphynet_pairs = set()
    with morphynet_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        for row in reader:
            if len(row) != 6:
                continue
            key = pair_key(row[0], row[1])
            if key:
                morphynet_pairs.add(key)

    etymology_affix_components = set()
    etymology_lexeme_derivation = set()
    etymology_word_formation = set()
    etymology_derived_from = set()
    total_rows = 0
    english_english_rows = 0
    with gzip.open(etymology_path, "rt", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            total_rows += 1
            lang = (row.get("lang") or "").strip()
            related_lang = (row.get("related_lang") or "").strip()
            is_en = lang in english_codes or lang.casefold() in english_names
            related_is_en = related_lang in english_codes or related_lang.casefold() in english_names
            if not (is_en and related_is_en):
                continue
            english_english_rows += 1
            key = pair_key(row.get("term", ""), row.get("related_term", ""))
            if not key:
                continue
            reltype = (row.get("reltype") or "").strip()
            if reltype in AFFIX_COMPONENT_RELATIONS:
                etymology_affix_components.add(key)
            elif reltype in LEXEME_DERIVATION_RELATIONS:
                etymology_lexeme_derivation.add(key)
            elif reltype in WORD_FORMATION_RELATIONS:
                etymology_word_formation.add(key)
            elif reltype == "derived_from":
                etymology_derived_from.add(key)

    etymology_all = etymology_lexeme_derivation | etymology_word_formation | etymology_derived_from

    def metrics(pairs: set[tuple[str, str]]) -> dict:
        shared = pairs & morphynet_pairs
        return {
            "etymology_db_unique_pairs": len(pairs),
            "shared_undirected_pairs_with_morphynet": len(shared),
            "etymology_db_only_pairs": len(pairs - morphynet_pairs),
            "morphynet_only_pairs_within_comparison": len(morphynet_pairs - pairs),
            "etymology_db_pair_overlap_pct": round(100 * len(shared) / len(pairs), 2) if pairs else 0.0,
        }

    return {
        "etymology_db_source_commit": SOURCE_COMMIT,
        "total_etymology_db_rows_scanned": total_rows,
        "english_english_rows_scanned": english_english_rows,
        "morphynet_unique_undirected_pairs": len(morphynet_pairs),
        "affix_component_relations": {
            "unique_component_edges": len(etymology_affix_components),
            "morphynet_comparison": "not_comparable_as_lexeme_pairs",
            "reason": "These relation types connect a word to an affix/bound component, not necessarily to a lexical base word.",
        },
        "lexeme_derivation_pairs": metrics(etymology_lexeme_derivation),
        "word_formation": metrics(etymology_word_formation),
        "derived_from_requires_review": metrics(etymology_derived_from),
        "all_comparable_lexical_pairs": metrics(etymology_all),
        "pair_direction_policy": "Undirected normalized lexical pairs; source direction is not asserted to be equivalent.",
        "lineage_warning": (
            "Both datasets are Wiktionary-derived. Pair overlap measures redundancy/coverage, "
            "not independent corroboration or derivational correctness."
        ),
        "automatic_import": False,
        "production_files_modified": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--etymology-db", type=Path, required=True)
    parser.add_argument("--morphynet", type=Path, required=True)
    parser.add_argument("--codes", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/morphynet-pair-comparison.json"))
    args = parser.parse_args()
    result = compare_pairs(args.etymology_db, args.morphynet, args.codes)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
