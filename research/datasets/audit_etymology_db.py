#!/usr/bin/env python3
"""Audit Etymology-DB and create an attributed, review-only English/Boku crosswalk."""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

from morphynet_family_queue import load_family_map, load_words, norm

SOURCE_NAME = "Etymology-DB"
SOURCE_LICENSE = "CC BY-SA 3.0"
SOURCE_URL = "https://github.com/droher/etymology-db"
SOURCE_ASSET_URL = "https://github.com/droher/etymology-db/releases/download/2023-12/etymology.csv.gz"
SOURCE_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"
SOURCE_VERSION = "generated 2023-12-05; GitHub release tag 2023-12"
SOURCE_CITATION = "Droher, etymology-db (2023-12-05 snapshot); multilingual etymology relations parsed from Wiktionary."
LINEAGE_WARNING = (
    "Wiktionary-derived source. MorphyNet also derives from English Wiktionary, "
    "so Etymology-DB and MorphyNet are not independent validation sources."
)

AFFIX_COMPONENT_RELATIONS = {
    "has_prefix", "has_suffix", "has_confix", "has_affix",
}
LEXEME_DERIVATION_RELATIONS = {
    "has_prefix_with_root", "has_suffix_with_root", "back-formation_from",
}
WORD_FORMATION_RELATIONS = {
    "compound_of", "blend_of", "clipping_of", "abbreviation_of", "initialism_of",
}
AFFIXAL_RELATIONS = AFFIX_COMPONENT_RELATIONS | LEXEME_DERIVATION_RELATIONS
MORPHOLOGICAL_RELATIONS = AFFIXAL_RELATIONS | WORD_FORMATION_RELATIONS
HISTORICAL_RELATIONS = {
    "inherited_from", "borrowed_from", "learned_borrowing_from",
    "semi_learned_borrowing_from", "orthographic_borrowing_from",
    "unadapted_borrowing_from", "calque_of", "semantic_loan_of",
    "etymologically_related_to", "doublet_with", "cognate_of",
    "phono-semantic_matching_of", "named_after",
}
STRUCTURAL_RELATIONS = {
    "root", "group_affix_root", "group_related_root", "group_derived_root",
}


def classify_reltype(reltype: str) -> str:
    value = (reltype or "").strip()
    if value in AFFIX_COMPONENT_RELATIONS:
        return "affix_component_relation"
    if value in LEXEME_DERIVATION_RELATIONS:
        return "lexeme_derivation_relation"
    if value in WORD_FORMATION_RELATIONS:
        return "word_formation"
    if value == "derived_from":
        return "derived_from_requires_review"
    if value in HISTORICAL_RELATIONS:
        return "historical_or_semantic_etymology"
    if value in STRUCTURAL_RELATIONS:
        return "structural_node"
    if value == "is_onomatopoeic":
        return "lexical_property"
    return "unclassified_relation"


def term_shape(term: str) -> str:
    value = (term or "").strip()
    if not value:
        return "empty"
    if value.startswith("-") or value.endswith("-"):
        return "affix_or_bound_form"
    if any(character.isspace() for character in value):
        return "multiword"
    if any(character in value for character in "-‐‑‒–—"):
        return "hyphenated_compound"
    return "single_token"


def load_codes(path: Path) -> dict[str, str]:
    mapping = {}
    with path.open(encoding="utf-8", newline="") as handle:
        for line in handle:
            parts = line.rstrip("\r\n").split(",", 1)
            if len(parts) == 2:
                mapping[parts[0].strip()] = parts[1].strip()
    return mapping


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def audit_etymology_db(
    source: Path, vocabulary_path: Path, families_path: Path,
    codes_path: Path, output_dir: Path
) -> dict:
    vocabulary = load_words(vocabulary_path)
    family_map = load_family_map(families_path)
    family_words = set(family_map)
    known_words = vocabulary | family_words
    language_names = load_codes(codes_path)
    english_codes = {code for code, name in language_names.items() if name.casefold() == "english"}
    english_names = {name.casefold() for name in language_names.values() if name.casefold() == "english"}
    if "en" in language_names and language_names["en"].casefold() == "english":
        english_codes.add("en")

    required = {
        "term_id", "lang", "term", "reltype", "related_term_id",
        "related_lang", "related_term", "position", "group_tag",
        "parent_tag", "parent_position",
    }
    total_rows = 0
    malformed_rows = 0
    relation_types = Counter()
    language_values = Counter()
    related_language_values = Counter()
    english_rows = 0
    english_english_rows = 0
    english_cross_language_rows = 0
    english_terms = set()
    english_terms_in_boku = set()
    candidate_rows = 0
    candidate_words = set()
    candidate_reltypes = Counter()
    candidate_categories = Counter()
    candidate_anchor_types = Counter()
    candidate_statuses = Counter()
    candidate_shapes = Counter()
    boku_vocabulary_endpoint_rows = 0
    curated_family_endpoint_rows = 0
    output_dir.mkdir(parents=True, exist_ok=True)
    queue_path = output_dir / "etymology-db-english-candidate-review-queue.csv"
    fields = [
        "term_id", "related_term_id", "lang", "term", "related_lang", "related_term",
        "reltype", "relation_category", "position", "group_tag", "parent_tag",
        "parent_position", "candidate_term", "candidate_term_shape", "known_anchor",
        "anchor_status", "anchor_family_bases", "relation_direction", "review_status",
        "source_name", "source_license", "source_url", "source_asset_url", "source_commit",
        "source_version", "source_citation", "lineage_warning",
    ]

    with gzip.open(source, "rt", encoding="utf-8", newline="") as raw, queue_path.open(
        "w", encoding="utf-8", newline=""
    ) as output:
        reader = csv.DictReader(raw)
        header = set(reader.fieldnames or [])
        missing = sorted(required - header)
        if missing:
            raise ValueError(f"Etymology-DB schema is missing required columns: {missing}")
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()

        for row in reader:
            total_rows += 1
            lang = (row.get("lang") or "").strip()
            related_lang = (row.get("related_lang") or "").strip()
            reltype = (row.get("reltype") or "").strip()
            relation_types[reltype] += 1
            language_values[lang] += 1
            if related_lang:
                related_language_values[related_lang] += 1
            if not lang or not reltype or not row.get("term_id"):
                malformed_rows += 1

            term = (row.get("term") or "").strip()
            related_term = (row.get("related_term") or "").strip()
            term_norm = norm(term)
            related_norm = norm(related_term)
            is_english = lang in english_codes or lang.casefold() in english_names
            related_is_english = related_lang in english_codes or related_lang.casefold() in english_names

            if is_english:
                english_rows += 1
                if term_norm:
                    english_terms.add(term_norm)
                    if term_norm in known_words:
                        english_terms_in_boku.add(term_norm)
            if is_english and related_is_english:
                english_english_rows += 1
            elif (is_english and related_lang) or (related_is_english and lang):
                english_cross_language_rows += 1

            if not (is_english and related_is_english and term_norm and related_norm):
                continue
            if term_norm == related_norm:
                continue

            relation_category = classify_reltype(reltype)
            endpoints = []
            if term_norm in known_words and related_norm not in family_words:
                endpoints.append((related_term, term, "term_to_related"))
            if related_norm in known_words and term_norm not in family_words:
                endpoints.append((term, related_term, "related_to_term"))

            if term_norm in known_words or related_norm in known_words:
                boku_vocabulary_endpoint_rows += 1
            if term_norm in family_words or related_norm in family_words:
                curated_family_endpoint_rows += 1

            for candidate, anchor, direction in endpoints:
                candidate_norm = norm(candidate)
                anchor_norm = norm(anchor)
                if not candidate_norm or not anchor_norm:
                    continue
                anchor_status = (
                    "curated_family_anchor" if anchor_norm in family_words
                    else "vocabulary_only_anchor"
                )
                status = (
                    "already_in_vocabulary_relation_review"
                    if candidate_norm in vocabulary else "new_relation_candidate_review"
                )
                shape = term_shape(candidate)
                candidate_rows += 1
                candidate_words.add(candidate_norm)
                candidate_reltypes[reltype] += 1
                candidate_categories[relation_category] += 1
                candidate_anchor_types[anchor_status] += 1
                candidate_statuses[status] += 1
                candidate_shapes[shape] += 1
                writer.writerow({
                    **{key: row.get(key, "") for key in fields if key in row},
                    "candidate_term": candidate,
                    "candidate_term_shape": shape,
                    "known_anchor": anchor,
                    "anchor_status": anchor_status,
                    "anchor_family_bases": ";".join(family_map.get(anchor_norm, [])),
                    "relation_direction": direction,
                    "relation_category": relation_category,
                    "review_status": status,
                    "source_name": SOURCE_NAME,
                    "source_license": SOURCE_LICENSE,
                    "source_url": SOURCE_URL,
                    "source_asset_url": SOURCE_ASSET_URL,
                    "source_commit": SOURCE_COMMIT,
                    "source_version": SOURCE_VERSION,
                    "source_citation": SOURCE_CITATION,
                    "lineage_warning": LINEAGE_WARNING,
                })

    summary = {
        "source_name": SOURCE_NAME,
        "source_license": SOURCE_LICENSE,
        "source_url": SOURCE_URL,
        "source_asset_url": SOURCE_ASSET_URL,
        "source_commit": SOURCE_COMMIT,
        "source_version": SOURCE_VERSION,
        "source_sha256": sha256_file(source),
        "source_size_bytes": source.stat().st_size,
        "english_language_codes": sorted(english_codes),
        "english_language_names": sorted(english_names),
        "english_language_name": language_names.get("en", "unknown"),
        "total_relation_rows": total_rows,
        "malformed_rows": malformed_rows,
        "unique_relation_types": len(relation_types),
        "relation_type_counts": dict(sorted(relation_types.items())),
        "unique_language_values_in_term_column": len(language_values),
        "top_term_language_values": [
            {"value": value, "rows": count} for value, count in language_values.most_common(30)
        ],
        "top_related_language_values": [
            {"value": value, "rows": count} for value, count in related_language_values.most_common(30)
        ],
        "english_term_rows": english_rows,
        "unique_english_term_surfaces": len(english_terms),
        "unique_english_terms_overlapping_boku_vocabulary_or_families": len(english_terms_in_boku),
        "english_to_english_relation_rows": english_english_rows,
        "english_cross_language_relation_rows": english_cross_language_rows,
        "english_rows_with_boku_endpoint": boku_vocabulary_endpoint_rows,
        "english_rows_with_curated_family_endpoint": curated_family_endpoint_rows,
        "candidate_relation_rows": candidate_rows,
        "unique_candidate_term_surfaces": len(candidate_words),
        "candidate_relation_type_counts": dict(sorted(candidate_reltypes.items())),
        "candidate_relation_category_counts": dict(sorted(candidate_categories.items())),
        "candidate_anchor_type_counts": dict(sorted(candidate_anchor_types.items())),
        "candidate_review_status_counts": dict(sorted(candidate_statuses.items())),
        "candidate_term_shape_counts": dict(sorted(candidate_shapes.items())),
        "candidate_queue_file": queue_path.name,
        "automatic_import": False,
        "production_files_modified": False,
        "lineage_warning": LINEAGE_WARNING,
        "limitations": [
            "Etymology-DB parses Wiktionary etymology templates and the publisher states that results were not systematically validated.",
            "Etymology-DB and MorphyNet share Wiktionary lineage and are not independent validation sources.",
            "A morphological template relation is not automatically a synchronic derivational family relation.",
            "derived_from is deliberately kept ambiguous; historical borrowing, inheritance, cognates, and structural nodes remain separate.",
            "English-English filtering is limited to the English language code mapped by the pinned wiktionary_codes.csv.",
        ],
    }
    summary_path = output_dir / "etymology-db-audit-summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--vocabulary", type=Path, default=Path("vocabulary.json"))
    parser.add_argument("--families", type=Path, default=Path("word-families.json"))
    parser.add_argument("--codes", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("dataset-audit/etymology-db"))
    args = parser.parse_args()
    print(json.dumps(audit_etymology_db(
        args.source, args.vocabulary, args.families, args.codes, args.output_dir
    ), indent=2))


if __name__ == "__main__":
    main()
