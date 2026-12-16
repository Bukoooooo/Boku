#!/usr/bin/env python3
"""Research-only aggregate audit of the pinned ESDB/SCOWL plain word list."""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SOURCE_REPOSITORY = "en-wl/wordlist"
SOURCE_COMMIT = "92f7c7b7943e0f51d29a267cb5f402d5ed78f28b"
OUTPUT_REPOSITORY = "en-wl/wordlist-diff"
OUTPUT_COMMIT = "fb126c0b3666c73ee6e2e76a0302c3725cca0ac7"
OUTPUT_FILE = "en_US.txt"
OUTPUT_URL = (
    f"https://raw.githubusercontent.com/{OUTPUT_REPOSITORY}/"
    f"{OUTPUT_COMMIT}/{OUTPUT_FILE}"
)
EXPECTED_BYTES = 1_024_457
EXPECTED_GIT_BLOB = "2f851e84a7f58f928f0ca852ee3c156381a8ca54"
WORD_PATTERN = re.compile(r"^[^\W\d_]+(?:['-][^\W\d_]+)*$", re.UNICODE)
ROOT = Path(".")
OUT = ROOT / "dataset-audit" / "esdb"


def normalize(value: object) -> str:
    return unicodedata.normalize("NFC", str(value or "").strip()).casefold()


def load_boku() -> tuple[set[str], set[str]]:
    vocabulary = json.loads((ROOT / "vocabulary.json").read_text(encoding="utf-8"))
    words = {
        normalize(row[0])
        for row in vocabulary
        if isinstance(row, list) and row and normalize(row[0])
    }
    family_data = json.loads((ROOT / "word-families.json").read_text(encoding="utf-8"))
    family_words = set()
    for group in family_data.get("groups", []):
        base = normalize(group.get("base"))
        if base:
            family_words.add(base)
        family_words.update(
            normalize(word) for word in group.get("words", []) if normalize(word)
        )
    return words, family_words


def summarize_word_list(
    lines: list[str],
    boku_vocabulary: set[str],
    boku_family_words: set[str],
    boku_metadata: dict | None = None,
) -> dict:
    exact_counts = Counter()
    normalized_counts = Counter()
    lowercase_forms = set()
    lowercase_no_apostrophe = set()
    capitalized_forms = set()
    normalized_capitalized_forms = set()
    title_case_forms = set()
    uppercase_forms = set()
    mixed_case_forms = set()
    alpha_only_capitalized_forms = set()
    nonalpha_capitalized_forms = set()
    rejected_shapes = Counter()
    for line in lines:
        raw = line.strip()
        if not raw:
            rejected_shapes["blank"] += 1
            continue
        exact_counts[raw] += 1
        form = normalize(raw)
        if not form:
            rejected_shapes["blank_after_normalization"] += 1
            continue
        normalized_counts[form] += 1
        if raw != raw.lower():
            capitalized_forms.add(raw)
            normalized_capitalized_forms.add(form)
            if raw.isalpha():
                alpha_only_capitalized_forms.add(raw)
            else:
                nonalpha_capitalized_forms.add(raw)
            if raw.istitle():
                title_case_forms.add(raw)
            elif raw.isupper():
                uppercase_forms.add(raw)
            else:
                mixed_case_forms.add(raw)
            rejected_shapes["capitalized_or_uppercase"] += 1
            continue
        if not WORD_PATTERN.fullmatch(raw):
            rejected_shapes["non_simple_word_shape"] += 1
            continue
        lowercase_forms.add(form)
        if "'" not in form:
            lowercase_no_apostrophe.add(form)

    novel = lowercase_no_apostrophe - boku_vocabulary
    lowercase_with_apostrophes = lowercase_forms - lowercase_no_apostrophe
    novel_with_apostrophes = lowercase_with_apostrophes - boku_vocabulary
    metadata = boku_metadata or {}
    metadata_words = {normalize(word): row for word, row in metadata.items() if normalize(word)}
    metadata_matches = novel & set(metadata_words)
    pos_matches = {
        word for word in metadata_matches
        if isinstance(metadata_words[word], dict)
        and isinstance(metadata_words[word].get("pos"), list)
        and bool(metadata_words[word].get("pos"))
    }
    syllable_matches = {
        word for word in metadata_matches
        if isinstance(metadata_words[word], dict)
        and isinstance(metadata_words[word].get("syllables"), int)
        and not isinstance(metadata_words[word].get("syllables"), bool)
    }
    both_metadata_matches = pos_matches & syllable_matches
    return {
        "source_lines": len(lines),
        "unique_exact_nonblank_forms": len(exact_counts),
        "unique_normalized_nonblank_forms": len(normalized_counts),
        "duplicate_exact_lines_excess": sum(count - 1 for count in exact_counts.values()),
        "duplicate_normalized_forms_excess": sum(count - 1 for count in normalized_counts.values()),
        "lowercase_alphabetic_apostrophe_hyphen_forms": len(lowercase_forms),
        "lowercase_forms_without_apostrophes_hyphens_retained": len(lowercase_no_apostrophe),
        "capitalized_or_uppercase_forms_excluded": len(capitalized_forms),
        "unique_alpha_only_capitalized_or_uppercase_forms_excluded": len(alpha_only_capitalized_forms),
        "unique_normalized_capitalized_or_uppercase_forms_excluded": len(normalized_capitalized_forms),
        "unique_capitalized_or_uppercase_forms_with_nonalpha_chars_excluded": len(nonalpha_capitalized_forms),
        "unique_raw_capitalized_forms_excluded": len(capitalized_forms),
        "unique_title_case_forms_excluded": len(title_case_forms),
        "unique_all_uppercase_forms_excluded": len(uppercase_forms),
        "unique_mixed_case_forms_excluded": len(mixed_case_forms),
        "novel_lowercase_spelling_candidates": len(novel),
        "existing_boku_vocabulary_overlap": len(lowercase_no_apostrophe & boku_vocabulary),
        "novel_candidates_already_in_curated_family_groups": len(novel & boku_family_words),
        "novel_candidates_with_existing_metadata": len(metadata_matches),
        "novel_candidates_with_pos_metadata": len(pos_matches),
        "novel_candidates_with_syllable_metadata": len(syllable_matches),
        "novel_candidates_with_both_pos_and_syllable_metadata": len(both_metadata_matches),
        "family_overlap_candidates_with_both_pos_and_syllable_metadata": len((novel & boku_family_words) & both_metadata_matches),
        "novel_candidates_with_hyphens": sum("-" in form for form in novel),
        "novel_lowercase_forms_with_apostrophes": len(novel_with_apostrophes),
        "rejected_shape_line_counts": dict(sorted(rejected_shapes.items())),
        "raw_source_rows_exported": False,
        "candidate_records_approved": 0,
        "production_import": False,
    }


def verify_pinned_payload(payload: bytes) -> dict:
    if len(payload) != EXPECTED_BYTES:
        raise ValueError(f"Unexpected ESDB output byte length: {len(payload)}")
    git_blob = hashlib.sha1(
        b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
    ).hexdigest()
    if git_blob != EXPECTED_GIT_BLOB:
        raise ValueError(f"ESDB generated-output Git blob mismatch: {git_blob}")
    return {
        "file_bytes": len(payload),
        "git_blob_sha1_verified": git_blob,
        "sha256": hashlib.sha256(payload).hexdigest(),
    }


def build_report(
    payload: bytes,
    boku_vocabulary: set[str],
    boku_family_words: set[str],
    boku_metadata: dict | None = None,
) -> dict:
    identity = verify_pinned_payload(payload)
    text = payload.decode("utf-8-sig")
    lines = text.splitlines()
    summary = summarize_word_list(lines, boku_vocabulary, boku_family_words, boku_metadata)
    return {
        "audit": "ESDB/SCOWL pinned plain word-list aggregate audit",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source": {
            "repository": SOURCE_REPOSITORY,
            "source_commit": SOURCE_COMMIT,
            "generated_output_repository": OUTPUT_REPOSITORY,
            "generated_output_commit": OUTPUT_COMMIT,
            "file": OUTPUT_FILE,
            **identity,
        },
        "boku_baseline": {
            "vocabulary_words": len(boku_vocabulary),
            "curated_family_forms": len(boku_family_words),
            "metadata_word_entries": len(boku_metadata or {}),
        },
        "summary": summary,
        "rights_boundary": {
            "permission_scope": "qualifying plain word lists only, subject to required notice preservation and source notice restrictions",
            "full_database_or_affix_files_cleared": False,
            "qualified_rights_review_complete": False,
        },
    }


def main() -> None:
    request = urllib.request.Request(
        OUTPUT_URL, headers={"User-Agent": "Boku-Dataset-Research/1.0"}
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        payload = response.read()
    vocabulary, family_words = load_boku()
    metadata = json.loads((ROOT / "word-metadata.json").read_text(encoding="utf-8"))
    metadata.pop("_sources", None)
    report = build_report(payload, vocabulary, family_words, metadata)
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / "esdb_aggregate_report.json"
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
