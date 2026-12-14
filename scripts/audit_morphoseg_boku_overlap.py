#!/usr/bin/env python3
"""Research-only MorphoSeg-to-Boku coverage and segmentation audit.

This script preserves raw MorphoSeg rows. It does not infer lexical parentage,
approve derivational edges, or modify learner-facing data.
"""
from __future__ import annotations

import argparse
import collections
import csv
import gzip
import hashlib
import json
import pathlib
import unicodedata
import urllib.request

DATASET_REVISION = "b09130939d0e3fa453e50e80617f9383a0e6fd29"
DATASET_BASE_URL = (
    "https://huggingface.co/datasets/browndw/morphoseg-en/resolve/"
    + DATASET_REVISION + "/data/"
)
LICENSE = "CC BY-SA 3.0"
UPSTREAM_LINEAGE = [
    "Brown, David West (2025), browndw/morphoseg-en",
    "Prazak et al. (2021), Wiktionary morphology segmentation dataset, "
    "Zenodo DOI 10.5281/zenodo.5172856",
]
SPLITS = {
    "train": {
        "file": "train-00000-of-00001.parquet",
        "rows": 291315,
        "sha256": "71da0f94b1844029f2214b364eea6294280193849076f14001fec007670e0d6f",
    },
    "validation": {
        "file": "validation-00000-of-00001.parquet",
        "rows": 36417,
        "sha256": "d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0",
    },
    "test": {
        "file": "test-00000-of-00001.parquet",
        "rows": 36421,
        "sha256": "6268a6db402741ee8cef0c1e71fa29135d62eed4f827e2a424870ca0b196bf60",
    },
}
EXPECTED_COLUMNS = {
    "word", "segments", "segment_roles", "segment_pos",
    "original_segments", "source", "subcategory",
}
SEGMENT_ROLE_MAP = {
    "Base": "base",
    "Prefix": "prefix",
    "Suffix": "suffix",
    "Infix": "infix",
    "Interfix": "interfix",
    "Interifix": "unknown",
    "None": "unknown",
}
ATTRIBUTION = (
    "Brown, David West (2025), browndw/morphoseg-en; "
    "Prazak et al. (2021), Wiktionary morphology segmentation dataset, "
    "Zenodo DOI 10.5281/zenodo.5172856."
)
FIXIE_REVISION = "fd619a80317b66db947ca4a2b86b62dcb657c1ea"
FIXIE_FILE = "fixie-morpheme-segmentations.csv"
FIXIE_SHA256 = "b2f0f6213cd735e0472e6fb97d6bd9c89cd3d6a56ba6ab407437775a0fbdf29f"
FIXIE_BYTES = 434767
FIXIE_ROWS = 8740
FIXIE_URL = (
    "https://huggingface.co/datasets/rodrigolmirco/"
    "english-morpheme-segmentation/resolve/" + FIXIE_REVISION +
    "/data/" + FIXIE_FILE
)
MORPHOSEG_TO_FIXIE_ROLE = {
    "Base": "root", "Prefix": "prefix", "Suffix": "suffix",
    "Infix": "infix", "Interfix": "interfix",
}
FIXIE_COLUMNS = {"word", "segmentation", "morphemes", "structure", "n_morphemes"}


def parse_morpheme_sequence(value: str) -> list[str]:
    return [part.strip() for part in value.split(" + ") if part.strip()]


def download_pinned_fixie(directory: pathlib.Path) -> pathlib.Path:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / FIXIE_FILE
    if not path.exists():
        request = urllib.request.Request(
            FIXIE_URL, headers={"User-Agent": "Boku-research-audit/1.0"}
        )
        with urllib.request.urlopen(request, timeout=120) as response:
            path.write_bytes(response.read())
    if path.stat().st_size != FIXIE_BYTES:
        raise ValueError(
            f"Fixie byte-size mismatch: expected {FIXIE_BYTES}, got {path.stat().st_size}"
        )
    verify_sha256(path, FIXIE_SHA256)
    return path



def strip_affix_markers(value: str) -> str:
    return value.strip("-").casefold()


def classify_fixie_morphoseg_comparison(record: dict) -> str:
    status = record["comparison_status"]
    if status == "underlying_and_role_agreement":
        return "both_agree_no_conflict"
    if status == "no_morphoseg_word_match":
        return "coverage_gap"
    if status == "incomplete_morphoseg_underlying_alignment":
        return "source_alignment_gap"
    if status in {
        "underlying_agreement_role_metadata_incomplete",
        "underlying_agreement_role_disagreement_or_unknown",
    }:
        return "role_metadata_gap"
    fixie = record.get("fixie_morphemes", [])
    morphoseg = (
        record.get("morphoseg_original_segment_sequences") or [[]]
    )[0]
    roles = record.get("fixie_roles", [])
    if status == "role_agreement_underlying_disagreement":
        if any("_" in token for token in morphoseg):
            return "underscore_encoding"
        if len(fixie) != len(morphoseg):
            return "segment_count_difference"
        differences = [
            index for index, (left, right) in enumerate(zip(fixie, morphoseg))
            if left.casefold() != right.casefold()
        ]
        if differences and all(
            strip_affix_markers(fixie[index]) == strip_affix_markers(morphoseg[index])
            for index in differences
        ):
            return "hyphen_marker_only"
        changed_roles = {roles[index] for index in differences if index < len(roles)}
        if changed_roles == {"suffix"}:
            return "suffix_form_or_allomorph"
        if changed_roles == {"root"}:
            return "root_form_or_allomorph"
        return "mixed_token_difference"
    if status == "underlying_and_role_disagreement":
        if any("_" in token for token in morphoseg):
            return "underscore_encoding"
        return (
            "segmentation_depth_difference"
            if len(fixie) != len(morphoseg)
            else "same_segment_count_structural_difference"
        )
    return "unclassified_review"



def load_boku_pos_metadata(path: pathlib.Path) -> tuple[dict[str, list[str]], dict]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    source_notes = raw.get("_sources", {}) if isinstance(raw, dict) else {}
    metadata = {}
    for word, details in raw.items():
        if word.startswith("_") or not isinstance(details, dict):
            continue
        pos = details.get("pos")
        if isinstance(pos, list):
            metadata[normalize_form(word)] = sorted({
                value.strip() for value in pos
                if isinstance(value, str) and value.strip()
            })
    return metadata, source_notes


def audit_fixie_morphoseg(
    rows_by_split: dict[str, list[dict]],
    fixie_rows: list[dict],
    boku_words: set[str],
    boku_pos_metadata: dict[str, list[str]] | None = None,
) -> tuple[dict, list[dict]]:
    boku_pos_metadata = boku_pos_metadata or {}
    morphoseg_by_word = collections.defaultdict(list)
    for split in ("train", "validation", "test"):
        for row_index, row in enumerate(rows_by_split.get(split, [])):
            word = row.get("word")
            if isinstance(word, str) and word.strip():
                morphoseg_by_word[normalize_form(word)].append(
                    (split, row_index, row)
                )

    comparisons = []
    boku_review_queue = []
    overlap_forms = set()
    fixie_words = set()
    duplicate_fixie_words = collections.Counter()
    counts = collections.Counter()
    boku_status_counts = collections.Counter()
    for fixie_row_index, fixie_row in enumerate(fixie_rows):
        word = fixie_row.get("word", "")
        key = normalize_form(word) if word else ""
        if not key:
            counts["malformed_fixie_rows"] += 1
            continue
        fixie_words.add(key)
        duplicate_fixie_words[key] += 1
        fixie_morphemes = parse_morpheme_sequence(fixie_row.get("morphemes", ""))
        fixie_roles = [
            part.strip().casefold()
            for part in fixie_row.get("structure", "").split("+")
            if part.strip()
        ]
        source_rows = morphoseg_by_word.get(key, [])
        valid_underlying = []
        valid_roles = []
        partial_roles = []
        source_ids = []
        raw_underlying = []
        raw_roles = []
        source_labels = []
        source_subcategories = []
        for split, row_index, row in source_rows:
            source_ids.append(f"{split}:{row_index}")
            source_labels.append(row.get("source"))
            source_subcategories.append(row.get("subcategory"))
            originals = row.get("original_segments")
            segments = row.get("segments")
            positions = row.get("segment_pos")
            if (
                isinstance(originals, list) and isinstance(segments, list)
                and len(originals) == len(segments)
                and all(isinstance(item, str) and item for item in originals)
            ):
                normalized = tuple(normalize_form(item) for item in originals)
                valid_underlying.append(normalized)
                raw_underlying.append(originals)
            if (
                isinstance(positions, list) and isinstance(segments, list)
                and len(positions) == len(segments)
            ):
                mapped = [MORPHOSEG_TO_FIXIE_ROLE.get(item) for item in positions]
                if all(mapped):
                    normalized_roles = tuple(item.casefold() for item in mapped)
                    valid_roles.append(normalized_roles)
                    raw_roles.append(positions)
                elif any(mapped):
                    partial_roles.append(tuple(mapped))
                    raw_roles.append(positions)

        fixie_underlying = tuple(normalize_form(item) for item in fixie_morphemes)
        fixie_role_sequence = tuple(fixie_roles)
        underlying_match = bool(valid_underlying) and fixie_underlying in set(valid_underlying)
        role_match = bool(valid_roles) and fixie_role_sequence in set(valid_roles)
        partial_role_match = any(
            len(fixie_role_sequence) == len(candidate)
            and all(expected == actual for expected, actual in zip(fixie_role_sequence, candidate) if actual)
            for candidate in partial_roles
        )
        if not source_rows:
            status = "no_morphoseg_word_match"
            counts["no_morphoseg_word_match"] += 1
        elif not valid_underlying:
            status = "incomplete_morphoseg_underlying_alignment"
            counts["incomplete_morphoseg_underlying_alignment"] += 1
        elif underlying_match and role_match:
            status = "underlying_and_role_agreement"
            counts["underlying_and_role_agreement"] += 1
        elif underlying_match and partial_role_match:
            status = "underlying_agreement_role_metadata_incomplete"
            counts["underlying_agreement_role_metadata_incomplete"] += 1
        elif underlying_match:
            status = "underlying_agreement_role_disagreement_or_unknown"
            counts["underlying_agreement_role_disagreement_or_unknown"] += 1
        elif role_match:
            status = "role_agreement_underlying_disagreement"
            counts["role_agreement_underlying_disagreement"] += 1
        else:
            status = "underlying_and_role_disagreement"
            counts["underlying_and_role_disagreement"] += 1

        if source_rows:
            counts["word_overlap"] += 1
            overlap_forms.add(key)
            counts["morphoseg_rows_for_overlapping_words"] += len(source_rows)
        if key in boku_words:
            counts["fixie_words_in_boku_vocabulary"] += 1
            if source_rows:
                counts["boku_words_in_all_three_sources"] += 1
                boku_status_counts[status] += 1
                if underlying_match:
                    counts["boku_three_source_underlying_agreements"] += 1
                if role_match:
                    counts["boku_three_source_role_agreements"] += 1
                if partial_role_match:
                    counts["boku_three_source_role_metadata_incomplete_rows"] += 1
                if underlying_match and role_match:
                    counts["boku_three_source_both_agreements"] += 1

        comparison = {
            "fixie_source_record_id": f"data/{FIXIE_FILE}:{fixie_row_index + 2}",
            "fixie_source_revision": FIXIE_REVISION,
            "fixie_source_sha256": FIXIE_SHA256,
            "fixie_license": LICENSE,
            "morphoseg_source_revision": DATASET_REVISION,
            "word": word,
            "raw_fixie_record": fixie_row,
            "normalized_word": key,
            "is_boku_vocabulary_word": key in boku_words,
            "boku_parts_of_speech": boku_pos_metadata.get(key, []) if key in boku_words else [],
            "morphoseg_source_record_ids": source_ids,
            "morphoseg_source_labels": source_labels,
            "morphoseg_subcategories": source_subcategories,
            "fixie_morphemes": fixie_morphemes,
            "fixie_roles": fixie_roles,
            "morphoseg_original_segment_sequences": raw_underlying,
            "morphoseg_segment_role_sequences": raw_roles,
            "underlying_sequence_match": underlying_match,
            "role_sequence_match": role_match,
            "partial_role_agreement": partial_role_match,
            "comparison_status": status,
            "provisional_review_category": None,
            "fixie_source": "Fixie v1.0, derived from MorphyNet/Wiktionary",
            "morphoseg_source": "MorphoSeg v7, Wiktionary-derived",
            "independence_warning": (
                "These sources share Wiktionary-derived lineage; agreement is not "
                "independent corroboration."
            ),
        }
        comparison["provisional_review_category"] = classify_fixie_morphoseg_comparison(comparison)
        comparisons.append(comparison)
        if key in boku_words and source_rows and status != "underlying_and_role_agreement":
            boku_review_queue.append(comparison)

    boku_review_pos_counts = collections.Counter()
    boku_review_pos_by_category = collections.defaultdict(collections.Counter)
    boku_review_pos_missing = 0
    for record in boku_review_queue:
        if not record.get("boku_parts_of_speech"):
            boku_review_pos_missing += 1
        for pos in record.get("boku_parts_of_speech", []):
            boku_review_pos_counts[pos] += 1
            boku_review_pos_by_category[record["provisional_review_category"]][pos] += 1

    duplicate_forms = sum(1 for count in duplicate_fixie_words.values() if count > 1)
    summary = {
        "schema_version": 1,
        "status": "research_only_cross_source_comparison",
        "fixie_dataset": "rodrigolmirco/english-morpheme-segmentation",
        "fixie_revision": FIXIE_REVISION,
        "fixie_license": LICENSE,
        "fixie_file": FIXIE_FILE,
        "fixie_sha256": FIXIE_SHA256,
        "fixie_rows": len(fixie_rows),
        "fixie_unique_forms": len(fixie_words),
        "fixie_duplicate_normalized_forms": duplicate_forms,
        "morphoseg_revision": DATASET_REVISION,
        "morphoseg_unique_forms": len(morphoseg_by_word),
        "word_overlap_rows": counts["word_overlap"],
        "word_overlap_unique_forms": len(overlap_forms),
        "fixie_forms_without_morphoseg_match": len(fixie_words - set(morphoseg_by_word)),
        "morphoseg_rows_for_overlapping_words": counts["morphoseg_rows_for_overlapping_words"],
        "fixie_words_in_boku_vocabulary": counts["fixie_words_in_boku_vocabulary"],
        "boku_words_in_all_three_sources": counts["boku_words_in_all_three_sources"],
        "boku_three_source_underlying_agreements": counts["boku_three_source_underlying_agreements"],
        "boku_three_source_role_agreements": counts["boku_three_source_role_agreements"],
        "boku_three_source_partial_role_observations": counts["boku_three_source_role_metadata_incomplete_rows"],
        "boku_three_source_role_metadata_incomplete_rows": (
            boku_status_counts["underlying_agreement_role_metadata_incomplete"]
            + boku_status_counts["underlying_agreement_role_disagreement_or_unknown"]
        ),
        "boku_three_source_non_metadata_review_rows": (
            boku_status_counts["role_agreement_underlying_disagreement"]
            + boku_status_counts["underlying_and_role_disagreement"]
        ),
        "boku_three_source_partial_role_in_non_metadata_cases": sum(
            1 for record in boku_review_queue
            if record["partial_role_agreement"]
            and record["comparison_status"] not in {
                "underlying_agreement_role_metadata_incomplete",
                "underlying_agreement_role_disagreement_or_unknown",
            }
        ),
        "boku_three_source_both_agreements": counts["boku_three_source_both_agreements"],
        "boku_three_source_review_queue_rows": len(boku_review_queue),
        "boku_three_source_status_counts": dict(sorted(boku_status_counts.items())),
        "boku_review_queue_pos_missing_rows": boku_review_pos_missing,
        "boku_review_queue_pos_counts": dict(sorted(boku_review_pos_counts.items())),
        "boku_review_queue_pos_counts_by_category": {
            category: dict(sorted(pos_counts.items()))
            for category, pos_counts in sorted(boku_review_pos_by_category.items())
        },
        "boku_three_source_conflict_cause_counts": dict(sorted(
            collections.Counter(record["provisional_review_category"] for record in boku_review_queue).items()
        )),
        "comparison_status_counts": {
            key: value for key, value in sorted(counts.items())
            if key not in {"word_overlap", "morphoseg_rows_for_overlapping_words",
                           "fixie_words_in_boku_vocabulary", "boku_words_in_all_three_sources",
                           "boku_three_source_underlying_agreements", "boku_three_source_role_agreements",
                           "boku_three_source_both_agreements", "boku_three_source_partial_role_observations"}
        },
        "method": (
            "Compare normalized Fixie morphemes with MorphoSeg original_segments, "
            "and Fixie structure labels with MorphoSeg segment_pos role labels. "
            "No lexical edge is inferred."
        ),
        "lineage": {
            "fixie": "MorphyNet-derived; MorphyNet was extracted from English Wiktionary.",
            "morphoseg": "Processed from a Wiktionary-derived morphology corpus.",
            "independent_confirmation": False,
        },
        "policy": {
            "automatic_edge_approval": False,
            "production_approved": False,
            "raw_rows_preserved": True,
        },
    }
    return summary, comparisons, boku_review_queue


def make_segmentation_assertion(split: str, row_index: int, row: dict, file_hash: str) -> dict:
    segments = row["segments"]
    originals = row.get("original_segments")
    positions = row.get("segment_pos")
    if not isinstance(originals, list):
        originals = []
    if not isinstance(positions, list):
        positions = []
    normalized_segments = []
    for index, surface in enumerate(segments):
        source_role = positions[index] if index < len(positions) else None
        role = SEGMENT_ROLE_MAP.get(source_role, "unknown")
        underlying = originals[index] if index < len(originals) and isinstance(originals[index], str) and originals[index] else surface
        normalized_segments.append({
            "surface": surface,
            "underlying": underlying,
            "role": role,
            "morphology_class": "unknown",
        })
    record_id = f"{split}:{row_index}"
    review_notes = [
        "Segmentation assertion only; it does not establish a directed lexical derivation or immediate base.",
        "Sense context is not supplied by this dataset; retain the analysis as unresolved.",
        "Original segment labels and source values are preserved in raw_record.",
    ]
    if any("_" in value for value in segments + originals if isinstance(value, str)):
        review_notes.append(
            "Underscore-bearing source token preserved literally; no sub-boundary is inferred."
        )
    return {
        "schema_version": 1,
        "assertion_id": f"morphoseg_english:{record_id}",
        "source": {
            "dataset_id": "morphoseg_english",
            "dataset_version": "v7",
            "revision": DATASET_REVISION,
            "file_path": f"data/{SPLITS[split]['file']}",
            "file_sha256": file_hash,
            "record_id": record_id,
            "license": LICENSE,
            "attribution": ATTRIBUTION,
            "upstream_lineage": UPSTREAM_LINEAGE,
        },
        "assertion_kind": "segmentation",
        "review_status": "unreviewed",
        "raw_record": row,
        "segmentation": {
            "word": row["word"],
            "segments": normalized_segments,
            "analysis_type": "unresolved",
            "alternatives": [],
        },
        "independence_group": "wiktionary-derived-morphoseg-en",
        "review_notes": review_notes,
    }


def validate_assertions(records: list[dict], schema_path: pathlib.Path) -> None:
    try:
        import jsonschema
    except ImportError as exc:
        raise SystemExit("jsonschema is required to validate source assertions.") from exc
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    errors = []
    for index, record in enumerate(records):
        error = next(validator.iter_errors(record), None)
        if error is not None:
            errors.append(f"record {index}: {error.message}")
            if len(errors) >= 10:
                break
    if errors:
        raise ValueError("MorphoSeg assertion schema validation failed: " + "; ".join(errors))


def normalize_form(value: str) -> str:
    return unicodedata.normalize("NFC", value).strip().casefold()


def load_boku_vocabulary(path: pathlib.Path) -> set[str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Boku vocabulary must be a JSON array.")
    words = set()
    for index, item in enumerate(data):
        if not isinstance(item, list) or not item or not isinstance(item[0], str):
            raise ValueError(f"Invalid Boku vocabulary entry at index {index}.")
        key = normalize_form(item[0])
        if key:
            words.add(key)
    return words



def load_curated_family_map(path: pathlib.Path, boku_words: set[str]):
    data = json.loads(path.read_text(encoding="utf-8"))
    groups = data.get("groups") if isinstance(data, dict) else None
    if not isinstance(groups, list):
        raise ValueError("Curated family file must contain a groups array.")
    family_map = collections.defaultdict(list)
    all_family_forms = set()
    group_details = []
    for group in groups:
        if not isinstance(group, dict) or not isinstance(group.get("words"), list):
            raise ValueError("Invalid curated family group.")
        base = group.get("base")
        if not isinstance(base, str) or not base.strip():
            raise ValueError("Curated family group is missing its base.")
        group_forms = {
            normalize_form(word) for word in group["words"]
            if isinstance(word, str) and word.strip()
        }
        all_family_forms.update(group_forms)
        active_forms = sorted(group_forms & boku_words)
        for word in active_forms:
            if base not in family_map[word]:
                family_map[word].append(base)
        group_details.append({
            "base": base,
            "unique_forms": len(group_forms),
            "forms_in_boku_vocabulary": len(active_forms),
            "forms_in_morphoseg": 0,
            "forms_missing_from_morphoseg": 0,
        })
    return dict(family_map), all_family_forms, group_details


def verify_sha256(path: pathlib.Path, expected: str) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    actual = digest.hexdigest()
    if actual != expected:
        raise ValueError(f"SHA-256 mismatch for {path.name}: {actual}")
    return actual


def download_pinned_splits(directory: pathlib.Path) -> dict[str, pathlib.Path]:
    directory.mkdir(parents=True, exist_ok=True)
    result = {}
    for split, metadata in SPLITS.items():
        path = directory / metadata["file"]
        if not path.exists():
            url = DATASET_BASE_URL + metadata["file"]
            request = urllib.request.Request(
                url, headers={"User-Agent": "Boku-research-audit/1.0"}
            )
            with urllib.request.urlopen(request, timeout=120) as response:
                path.write_bytes(response.read())
        verify_sha256(path, metadata["sha256"])
        result[split] = path
    return result


def audit_rows(
    rows_by_split: dict[str, list[dict]],
    boku_words: set[str],
    source_hashes: dict[str, str] | None = None,
) -> tuple[dict, list[dict], list[dict], list[dict]]:
    """Audit source rows without turning segmentations into word-family edges."""
    source_hashes = source_hashes or {}
    split_counts = {}
    all_forms = set()
    matched_forms = set()
    matched_records = []
    per_word_analyses = collections.defaultdict(lambda: collections.defaultdict(set))
    segment_count_distribution = collections.Counter()
    segment_pos_counts = collections.Counter()
    segment_role_counts = collections.Counter()
    source_counts = collections.Counter()
    subcategory_counts = collections.Counter()
    missing_segment_roles = 0
    missing_segment_pos = 0
    rows_with_null_segment_pos_elements = 0
    segment_pos_null_elements = 0
    matched_rows_with_null_segment_pos_elements = 0
    matched_segment_pos_null_elements = 0
    malformed_rows = 0
    segment_pos_length_mismatches = 0
    original_segments_length_mismatches = 0
    underscore_original_rows = 0
    matched_underscore_original_rows = 0
    underscore_original_tokens = collections.Counter()
    exact_duplicate_rows = 0
    seen_exact = set()
    total_rows = 0

    for split in ("train", "validation", "test"):
        rows = rows_by_split.get(split, [])
        split_counts[split] = len(rows)
        for row_index, row in enumerate(rows):
            total_rows += 1
            word = row.get("word")
            segments = row.get("segments")
            if not isinstance(word, str) or not word.strip():
                malformed_rows += 1
                continue
            if not isinstance(segments, list) or not all(
                isinstance(segment, str) for segment in segments
            ):
                malformed_rows += 1
                continue

            key = normalize_form(word)
            all_forms.add(key)
            analysis_key = json.dumps(segments, ensure_ascii=False, separators=(",", ":"))
            normalized_analysis_key = json.dumps(
                [normalize_form(segment) for segment in segments],
                ensure_ascii=False, separators=(",", ":")
            )
            per_word_analyses[key][normalized_analysis_key].add(analysis_key)
            exact_key = (key, analysis_key)
            if exact_key in seen_exact:
                exact_duplicate_rows += 1
            else:
                seen_exact.add(exact_key)

            segment_count_distribution[str(len(segments))] += 1
            roles = row.get("segment_roles")
            positions = row.get("segment_pos")
            original_segments = row.get("original_segments")
            if isinstance(positions, list) and len(positions) != len(segments):
                segment_pos_length_mismatches += 1
            if isinstance(original_segments, list) and len(original_segments) != len(segments):
                original_segments_length_mismatches += 1
            if isinstance(original_segments, list):
                underscore_tokens = [
                    value for value in original_segments
                    if isinstance(value, str) and "_" in value
                ]
                if underscore_tokens:
                    underscore_original_rows += 1
                    underscore_original_tokens.update(underscore_tokens)
                    if key in boku_words:
                        matched_underscore_original_rows += 1
            if roles is None:
                missing_segment_roles += 1
            elif isinstance(roles, list):
                for value in roles:
                    segment_role_counts[str(value)] += 1
            if positions is None:
                missing_segment_pos += 1
            elif isinstance(positions, list):
                null_count = sum(value is None for value in positions)
                segment_pos_null_elements += null_count
                if null_count:
                    rows_with_null_segment_pos_elements += 1
                    if key in boku_words:
                        matched_rows_with_null_segment_pos_elements += 1
                        matched_segment_pos_null_elements += null_count
                for value in positions:
                    segment_pos_counts[str(value)] += 1
            if row.get("source") is not None:
                source_counts[str(row["source"])] += 1
            if row.get("subcategory") is not None:
                subcategory_counts[str(row["subcategory"])] += 1

            if key in boku_words:
                matched_forms.add(key)
                matched_records.append(
                    make_segmentation_assertion(
                        split, row_index, row,
                        source_hashes.get(split, SPLITS[split]["sha256"])
                    )
                )

    ambiguous = []
    case_variants = []
    for key, analyses in sorted(per_word_analyses.items()):
        if key not in boku_words:
            continue
        if len(analyses) > 1:
            ambiguous.append({
                "normalized_word": key,
                "analyses": [
                    [json.loads(raw) for raw in sorted(raw_variants)]
                    for _, raw_variants in sorted(analyses.items())
                ],
                "analysis_count": len(analyses),
                "review_status": "needs_review",
                "warning": "Structurally distinct segmentations remain unresolved without sense context.",
            })
        elif len(next(iter(analyses.values()))) > 1:
            case_variants.append({
                "normalized_word": key,
                "raw_variants": [
                    json.loads(raw) for raw in sorted(next(iter(analyses.values())))
                ],
                "normalized_segmentation": json.loads(next(iter(analyses))),
                "review_status": "case_variant_not_structural_ambiguity",
                "warning": "Only capitalization differs; these rows are not distinct morphological analyses.",
            })

    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_morphoseg_boku_overlap.py",
        "dataset": "browndw/morphoseg-en",
        "dataset_revision": DATASET_REVISION,
        "license": LICENSE,
        "upstream_lineage": UPSTREAM_LINEAGE,
        "status": "research_only_no_import",
        "boku_vocabulary_unique_forms": len(boku_words),
        "total_source_rows": total_rows,
        "split_row_counts": split_counts,
        "expected_split_row_counts": {
            split: metadata["rows"] for split, metadata in SPLITS.items()
        },
        "source_sha256": source_hashes,
        "unique_source_word_forms": len(all_forms),
        "unique_boku_forms_found": len(matched_forms),
        "boku_forms_not_found": len(boku_words - matched_forms),
        "matched_source_rows": len(matched_records),
        "matched_distinct_word_forms": len(matched_forms),
        "matched_forms_with_multiple_segmentations": len(ambiguous),
        "matched_forms_with_case_only_segmentation_variants": len(case_variants),
        "exact_duplicate_word_segmentation_rows": exact_duplicate_rows,
        "malformed_rows": malformed_rows,
        "segment_pos_length_mismatches": segment_pos_length_mismatches,
        "original_segments_length_mismatches": original_segments_length_mismatches,
        "original_segments_underscore_rows": underscore_original_rows,
        "boku_matched_original_segments_underscore_rows": matched_underscore_original_rows,
        "common_original_segment_underscore_tokens": dict(underscore_original_tokens.most_common(50)),
        "segment_count_distribution": dict(sorted(segment_count_distribution.items())),
        "segment_pos_label_counts": dict(sorted(segment_pos_counts.items())),
        "segment_role_label_counts": dict(sorted(segment_role_counts.items())),
        "rows_with_null_segment_roles": missing_segment_roles,
        "rows_with_null_segment_pos": missing_segment_pos,
        "rows_with_null_segment_pos_elements": rows_with_null_segment_pos_elements,
        "segment_pos_null_elements": segment_pos_null_elements,
        "boku_matched_rows_with_null_segment_pos_elements": matched_rows_with_null_segment_pos_elements,
        "boku_matched_segment_pos_null_elements": matched_segment_pos_null_elements,
        "source_label_counts": dict(sorted(source_counts.items())),
        "subcategory_counts": dict(sorted(subcategory_counts.items())),
        "excluded_unlisted_split": {
            "file": "val-00000-of-00001.parquet",
            "reason": "Not declared in the pinned v7 dataset card split manifest.",
            "ingested": False,
        },
        "interpretation_limits": [
            "A segmentation is not automatically a derivational relationship.",
            "Segment order and source labels are preserved as supplied.",
            "No immediate lexical base is inferred from a segmentation.",
            "No POS labels are inferred from segment_pos.",
            "Competing analyses remain unresolved without sense context.",
            "No Boku vocabulary, metadata, family, production, or app file is modified.",
        ],
        "policy": {
            "raw_source_rows_preserved": True,
            "automatic_edge_approval": False,
            "production_approved": False,
            "main_branch_modified": False,
        },
    }
    return summary, matched_records, ambiguous, case_variants


def write_jsonl_gz(path: pathlib.Path, records: list[dict]) -> None:
    with gzip.open(path, "wt", encoding="utf-8", newline="\n") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vocabulary", type=pathlib.Path, required=True)
    parser.add_argument("--word-metadata", type=pathlib.Path, default=pathlib.Path("word-metadata.json"))
    parser.add_argument("--families", type=pathlib.Path, default=pathlib.Path("word-families.json"))
    parser.add_argument("--schema", type=pathlib.Path, default=pathlib.Path("schemas/dataset-morphology-source-assertion.schema.json"))
    parser.add_argument("--fixie-dir", type=pathlib.Path, default=pathlib.Path("build/fixie-input"))
    parser.add_argument("--data-dir", type=pathlib.Path, default=pathlib.Path("build/morphoseg-input"))
    parser.add_argument("--output-dir", type=pathlib.Path, default=pathlib.Path("build/morphoseg-boku"))
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()

    if args.download:
        files = download_pinned_splits(args.data_dir)
        fixie_path = download_pinned_fixie(args.fixie_dir)
    else:
        files = {
            split: args.data_dir / metadata["file"]
            for split, metadata in SPLITS.items()
        }
        fixie_path = args.fixie_dir / FIXIE_FILE

    try:
        import pyarrow.parquet as parquet
    except ImportError as exc:
        raise SystemExit("pyarrow is required: install the pinned CI dependency.") from exc

    rows_by_split = {}
    hashes = {}
    for split, path in files.items():
        metadata = SPLITS[split]
        hashes[split] = verify_sha256(path, metadata["sha256"])
        table = parquet.read_table(path)
        columns = set(table.column_names)
        missing = EXPECTED_COLUMNS - columns
        if missing:
            raise ValueError(f"{split} is missing expected columns: {sorted(missing)}")
        if table.num_rows != metadata["rows"]:
            raise ValueError(
                f"{split} row count mismatch: expected {metadata['rows']}, got {table.num_rows}"
            )
        rows_by_split[split] = table.to_pylist()

    vocabulary = load_boku_vocabulary(args.vocabulary)
    boku_pos_metadata, boku_pos_source_notes = load_boku_pos_metadata(args.word_metadata)
    summary, matched, ambiguous, case_variants = audit_rows(rows_by_split, vocabulary, hashes)
    validate_assertions(matched, args.schema)
    with fixie_path.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        missing_fixie_columns = FIXIE_COLUMNS - set(reader.fieldnames or [])
        if missing_fixie_columns:
            raise ValueError(f"Fixie CSV missing columns: {sorted(missing_fixie_columns)}")
        fixie_rows = list(reader)
    if len(fixie_rows) != FIXIE_ROWS:
        raise ValueError(f"Fixie row count mismatch: expected {FIXIE_ROWS}, got {len(fixie_rows)}")
    verify_sha256(fixie_path, FIXIE_SHA256)
    fixie_summary, fixie_comparisons, fixie_boku_review_queue = audit_fixie_morphoseg(
        rows_by_split, fixie_rows, vocabulary, boku_pos_metadata
    )
    fixie_summary["boku_pos_metadata_source"] = boku_pos_source_notes.get("partsOfSpeech")
    fixie_summary["boku_pos_metadata_word_count"] = len(boku_pos_metadata)
    fixie_summary["boku_vocabulary_words_with_pos"] = len(vocabulary & set(boku_pos_metadata))
    fixie_summary["boku_vocabulary_pos_coverage"] = round(
        len(vocabulary & set(boku_pos_metadata)) / len(vocabulary), 6
    ) if vocabulary else 0.0
    family_map, all_family_forms, family_groups = load_curated_family_map(args.families, vocabulary)
    for record in fixie_comparisons:
        bases = family_map.get(record["normalized_word"])
        if bases:
            record["curated_family_bases"] = bases
    for record in fixie_boku_review_queue:
        bases = family_map.get(record["normalized_word"])
        if bases:
            record["curated_family_bases"] = bases
    curated_family_comparisons = [
        record for record in fixie_comparisons
        if record.get("curated_family_bases")
    ]
    curated_family_conflicts = [
        record for record in curated_family_comparisons
        if record["comparison_status"] != "underlying_and_role_agreement"
    ]
    fixie_summary["curated_family_conflict_cause_counts"] = dict(sorted(
        collections.Counter(record["provisional_review_category"] for record in curated_family_conflicts).items()
    ))
    fixie_words = {record["normalized_word"] for record in fixie_comparisons}
    family_three_source = set(family_map) & fixie_words
    family_both_agree = {
        record["normalized_word"] for record in curated_family_comparisons
        if record["comparison_status"] == "underlying_and_role_agreement"
    }
    fixie_summary["curated_family_forms_in_fixie"] = len(family_three_source)
    fixie_summary["curated_family_forms_with_both_source_agreement"] = len(family_both_agree)
    fixie_summary["curated_family_forms_in_conflict_queue"] = len(curated_family_conflicts)
    fixie_summary["curated_family_status_counts"] = dict(sorted(
        collections.Counter(record["comparison_status"] for record in curated_family_comparisons).items()
    ))
    matched_forms = {normalize_form(record["segmentation"]["word"]) for record in matched}
    active_family_forms = set(family_map)
    found_family_forms = active_family_forms & matched_forms
    missing_family_forms = active_family_forms - found_family_forms
    family_data = json.loads(args.families.read_text(encoding="utf-8"))
    for group_detail, source_group in zip(family_groups, family_data["groups"]):
        group_forms = {
            normalize_form(word) for word in source_group["words"]
            if isinstance(word, str) and word.strip()
        } & vocabulary
        group_detail["forms_in_morphoseg"] = len(group_forms & matched_forms)
        group_detail["forms_missing_from_morphoseg"] = len(group_forms - matched_forms)
    family_matched_records = [
        {"assertion": record, "curated_family_bases": family_map[normalize_form(record["segmentation"]["word"])]}
        for record in matched if normalize_form(record["segmentation"]["word"]) in family_map
    ]
    summary["curated_family_group_count"] = len(family_groups)
    summary["curated_family_unique_forms_total"] = len(all_family_forms)
    summary["curated_family_forms_in_boku_vocabulary"] = len(active_family_forms)
    summary["curated_family_forms_found_in_morphoseg"] = len(found_family_forms)
    summary["curated_family_forms_missing_from_morphoseg"] = len(missing_family_forms)
    summary["curated_family_forms_missing_from_morphoseg_list"] = sorted(missing_family_forms)
    summary["curated_family_source_rows"] = len(family_matched_records)
    summary["curated_family_group_coverage"] = family_groups
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "morphoseg_boku_overlap_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    write_jsonl_gz(args.output_dir / "morphoseg_boku_matched_segmentations.jsonl.gz", matched)
    write_jsonl_gz(args.output_dir / "morphoseg_boku_ambiguous_segmentations.jsonl.gz", ambiguous)
    write_jsonl_gz(args.output_dir / "morphoseg_boku_case_variants.jsonl.gz", case_variants)
    write_jsonl_gz(args.output_dir / "morphoseg_boku_curated_family_segmentations.jsonl.gz", family_matched_records)
    (args.output_dir / "fixie_morphoseg_overlap_summary.json").write_text(
        json.dumps(fixie_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    write_jsonl_gz(args.output_dir / "fixie_morphoseg_word_comparisons.jsonl.gz", fixie_comparisons)
    write_jsonl_gz(args.output_dir / "fixie_morphoseg_boku_review_queue.jsonl.gz", fixie_boku_review_queue)
    write_jsonl_gz(args.output_dir / "fixie_morphoseg_curated_family_conflicts.jsonl.gz", curated_family_conflicts)
    (args.output_dir / "fixie_morphoseg_boku_conflict_cause_summary.json").write_text(
        json.dumps({
            "boku_three_source_review_queue_rows": len(fixie_boku_review_queue),
            "boku_three_source_non_metadata_review_rows": fixie_summary["boku_three_source_non_metadata_review_rows"],
            "boku_three_source_partial_role_in_non_metadata_cases": fixie_summary["boku_three_source_partial_role_in_non_metadata_cases"],
            "boku_three_source_role_metadata_incomplete_rows": fixie_summary["boku_three_source_role_metadata_incomplete_rows"],
            "boku_review_queue_pos_missing_rows": fixie_summary["boku_review_queue_pos_missing_rows"],
            "boku_review_queue_pos_counts": fixie_summary["boku_review_queue_pos_counts"],
            "boku_review_queue_pos_counts_by_category": fixie_summary["boku_review_queue_pos_counts_by_category"],
            "cause_counts": fixie_summary["boku_three_source_conflict_cause_counts"],
            "curated_family_conflict_count": len(curated_family_conflicts),
            "curated_family_cause_counts": fixie_summary["curated_family_conflict_cause_counts"],
            "status": "provisional_review_routing_only",
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    (args.output_dir / "morphoseg_boku_curated_family_missing_forms.json").write_text(
        json.dumps(sorted(missing_family_forms), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    print(json.dumps({
        "status": summary["status"],
        "total_source_rows": summary["total_source_rows"],
        "unique_source_word_forms": summary["unique_source_word_forms"],
        "unique_boku_forms_found": summary["unique_boku_forms_found"],
        "boku_forms_not_found": summary["boku_forms_not_found"],
        "matched_source_rows": summary["matched_source_rows"],
        "ambiguous_matched_forms": summary["matched_forms_with_multiple_segmentations"],
        "case_only_variant_forms": summary["matched_forms_with_case_only_segmentation_variants"],
        "curated_family_forms_found": summary["curated_family_forms_found_in_morphoseg"],
        "curated_family_forms_missing": summary["curated_family_forms_missing_from_morphoseg"],
        "fixie_morphoseg_word_overlap": fixie_summary["word_overlap_unique_forms"],
        "fixie_underlying_role_agreements": fixie_summary["comparison_status_counts"].get("underlying_and_role_agreement", 0),
        "boku_three_source_review_queue": fixie_summary["boku_three_source_review_queue_rows"],
        "curated_family_fixie_conflicts": fixie_summary["curated_family_forms_in_conflict_queue"],
        "boku_non_metadata_review_rows": fixie_summary["boku_three_source_non_metadata_review_rows"],
        "boku_conflict_cause_counts": fixie_summary["boku_three_source_conflict_cause_counts"],
        "output_dir": str(args.output_dir),
    }, indent=2))


if __name__ == "__main__":
    main()
