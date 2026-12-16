#!/usr/bin/env python3
"""Research-only, aggregate audit of the pinned Lira Phonics dataset."""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download

REPO_ID = "tysonchernen/lira-phonics"
REVISION = "0e89a5cabe76d9bb63770f283bd90c4d3f2b79e3"
ROOT = Path(".")
OUT = ROOT / "dataset-audit" / "lira-phonics"
OUT.mkdir(parents=True, exist_ok=True)


def norm(value: object) -> str:
    return str(value or "").strip().casefold()


def summarize_words(rows: list[dict], boku_vocab: set[str]) -> dict:
    variants_by_word: dict[str, set[object]] = defaultdict(set)
    matched_rows = []
    matched_word_pronunciations = set()
    syllable_distribution = Counter()
    unknown_words = set()
    unknown_groups = set()
    unknown_rows = 0
    no_syllable_type_words = set()
    no_division_words = set()
    no_division_single_rows = 0
    no_division_multi_rows = 0
    words = set()

    for row in rows:
        word = norm(row.get("word"))
        if not word:
            continue
        words.add(word)
        variants_by_word[word].add(row.get("variant"))
        pronunciation = str(row.get("pronunciation") or "")
        if word in boku_vocab:
            matched_rows.append(row)
            matched_word_pronunciations.add((word, pronunciation))
        syllable_count = row.get("syllable_count")
        if isinstance(syllable_count, int):
            syllable_distribution[str(syllable_count)] += 1
        types = row.get("syllable_types")
        if not types:
            no_syllable_type_words.add(word)
        elif "unknown" in types:
            unknown_rows += 1
            unknown_words.add(word)
            unknown_groups.add((word, pronunciation))
        division = row.get("syllable_division")
        if not division:
            no_division_words.add(word)
            if syllable_count == 1:
                no_division_single_rows += 1
            elif isinstance(syllable_count, int) and syllable_count > 1:
                no_division_multi_rows += 1

    multi_variant = {word for word, variants in variants_by_word.items() if len(variants) > 1}
    boku_multi_variant = multi_variant & boku_vocab
    boku_matched_words = words & boku_vocab
    return {
        "pronunciation_rows": len(rows),
        "unique_nonblank_words": len(words),
        "boku_vocabulary_overlap": len(boku_matched_words),
        "boku_vocabulary_coverage_pct": round(100 * len(boku_matched_words) / max(1, len(boku_vocab)), 2),
        "boku_vocabulary_not_covered": len(boku_vocab - words),
        "matched_boku_pronunciation_rows": len(matched_rows),
        "matched_boku_distinct_word_pronunciation_groups": len(matched_word_pronunciations),
        "words_with_multiple_pronunciation_variants": len(multi_variant),
        "matched_boku_words_with_multiple_variants": len(boku_multi_variant),
        "maximum_pronunciation_variants_for_one_word": max((len(v) for v in variants_by_word.values()), default=0),
        "syllable_count_distribution_by_pronunciation_row": dict(sorted(syllable_distribution.items(), key=lambda x: int(x[0]))),
        "pronunciation_rows_with_unknown_syllable_type": unknown_rows,
        "distinct_word_pronunciation_groups_with_unknown_syllable_type": len(unknown_groups),
        "unique_words_with_unknown_syllable_type": len(unknown_words),
        "unique_words_with_missing_syllable_types": len(no_syllable_type_words),
        "unique_words_without_syllable_division_pattern": len(no_division_words),
        "pronunciation_rows_without_division_pattern_for_monosyllables": no_division_single_rows,
        "pronunciation_rows_without_division_pattern_for_multisyllabic_words": no_division_multi_rows,
        "raw_source_rows_exported": False,
    }


def summarize_letter_sound_pairs(rows: list[dict], boku_vocab: set[str]) -> dict:
    words = {norm(row.get("word")) for row in rows if norm(row.get("word"))}
    matched = words & boku_vocab
    pronunciation_groups = {
        (norm(row.get("word")), str(row.get("pronunciation") or ""))
        for row in rows if norm(row.get("word"))
    }
    matched_groups = {pair for pair in pronunciation_groups if pair[0] in boku_vocab}
    return {
        "letter_sound_pair_rows": len(rows),
        "unique_nonblank_words": len(words),
        "boku_vocabulary_overlap": len(matched),
        "matched_boku_vocabulary_coverage_pct": round(100 * len(matched) / max(1, len(boku_vocab)), 2),
        "distinct_word_pronunciation_groups": len(pronunciation_groups),
        "matched_boku_word_pronunciation_groups": len(matched_groups),
        "schema_columns": list(rows[0].keys()) if rows else [],
        "raw_source_rows_exported": False,
    }



def check_written_syllable_alignment(word_row: dict, pair_rows: list[dict]) -> dict:
    """Check whether grapheme-to-phoneme path entries align to syllable-indexed pairs.

    Silent graphemes are deliberately not assigned to a syllable: doing so without
    a reviewed rule would guess at written syllable boundaries.
    """
    path = word_row.get("path") or []
    if not path:
        return {"status": "missing_path"}
    pairs = sorted(pair_rows, key=lambda row: row.get("pair_index", 0))
    cursor = 0
    aligned_graphemes = []
    silent_graphemes = 0

    for item in path:
        grapheme = str(item.get("grapheme") or "")
        phoneme_text = str(item.get("phoneme") or "").strip()
        phonemes = phoneme_text.split()
        if not phonemes:
            silent_graphemes += 1
            continue
        chunk = pairs[cursor:cursor + len(phonemes)]
        if len(chunk) != len(phonemes):
            return {"status": "pair_rows_incomplete", "silent_graphemes": silent_graphemes}
        expected_phonemes = [norm(value) for value in phonemes]
        actual_phonemes = [norm(row.get("phoneme")) for row in chunk]
        actual_graphemes = [norm(row.get("grapheme")) for row in chunk]
        if actual_phonemes != expected_phonemes or any(value != norm(grapheme) for value in actual_graphemes):
            return {"status": "path_pair_mismatch", "silent_graphemes": silent_graphemes}
        indices = {row.get("syllable_index") for row in chunk}
        if None in indices or len(indices) != 1:
            return {"status": "grapheme_spans_syllables", "silent_graphemes": silent_graphemes}
        aligned_graphemes.append((grapheme, next(iter(indices))))
        cursor += len(phonemes)

    if cursor != len(pairs):
        return {"status": "extra_pair_rows", "silent_graphemes": silent_graphemes}
    if silent_graphemes:
        return {"status": "silent_grapheme_requires_review", "silent_graphemes": silent_graphemes}

    indices_in_order = [index for _, index in aligned_graphemes]
    if any(indices_in_order[i] > indices_in_order[i + 1] for i in range(len(indices_in_order) - 1)):
        return {"status": "non_monotonic_syllable_indices", "silent_graphemes": 0}

    segments = []
    for grapheme, syllable_index in aligned_graphemes:
        if not segments or segments[-1][0] != syllable_index:
            segments.append([syllable_index, grapheme])
        else:
            segments[-1][1] += grapheme

    reconstructed = "".join(segment for _, segment in segments)
    if norm(reconstructed) != norm(word_row.get("word")):
        return {"status": "orthographic_reconstruction_mismatch", "silent_graphemes": 0}

    syllable_count = word_row.get("syllable_count")
    if isinstance(syllable_count, int) and len(segments) != syllable_count:
        return {"status": "syllable_count_mismatch", "silent_graphemes": 0, "expected_syllable_count": syllable_count, "observed_syllable_count": len(segments), "difference": len(segments) - syllable_count}
    return {
        "status": "exact_no_silent_graphemes",
        "silent_graphemes": 0,
        "reconstructed_syllable_count": len(segments),
    }


def summarize_written_syllable_alignment(words: list[dict], pairs: list[dict], boku_vocab: set[str]) -> dict:
    words_by_group = defaultdict(list)
    for row in words:
        key = (norm(row.get("word")), str(row.get("pronunciation") or ""))
        if key[0]:
            words_by_group[key].append(row)

    pairs_by_group = defaultdict(list)
    for row in pairs:
        key = (norm(row.get("word")), str(row.get("pronunciation") or ""))
        if key[0]:
            pairs_by_group[key].append(row)

    status_counts = Counter()
    boku_status_counts = Counter()
    exact_words = set()
    boku_exact_words = set()
    groups_with_duplicate_rows = 0
    groups_with_conflicting_paths = 0
    groups_with_conflicting_counts = 0
    boku_groups_with_duplicate_rows = 0
    boku_groups_with_conflicting_paths = 0
    boku_groups_with_conflicting_counts = 0
    count_mismatch_differences = Counter()
    boku_count_mismatch_differences = Counter()

    for key, word_rows in words_by_group.items():
        path_signatures = {
            tuple(
                (str(item.get("grapheme") or ""), str(item.get("phoneme") or ""), str(item.get("rule") or ""))
                for item in (row.get("path") or [])
            )
            for row in word_rows
        }
        syllable_counts = {row.get("syllable_count") for row in word_rows}
        if len(word_rows) > 1:
            groups_with_duplicate_rows += 1
            if key[0] in boku_vocab:
                boku_groups_with_duplicate_rows += 1
        if len(path_signatures) > 1:
            groups_with_conflicting_paths += 1
            if key[0] in boku_vocab:
                boku_groups_with_conflicting_paths += 1
            status = "conflicting_paths"
        elif len(syllable_counts) > 1:
            groups_with_conflicting_counts += 1
            if key[0] in boku_vocab:
                boku_groups_with_conflicting_counts += 1
            status = "conflicting_syllable_counts"
        else:
            pair_rows = pairs_by_group.get(key, [])
            result = check_written_syllable_alignment(word_rows[0], pair_rows)
            status = result["status"]
            if status == "syllable_count_mismatch":
                count_mismatch_differences[str(result["difference"])] += 1
                if key[0] in boku_vocab:
                    boku_count_mismatch_differences[str(result["difference"])] += 1

        status_counts[status] += 1
        if key[0] in boku_vocab:
            boku_status_counts[status] += 1
        if status == "exact_no_silent_graphemes":
            exact_words.add(key[0])
            if key[0] in boku_vocab:
                boku_exact_words.add(key[0])

    return {
        "word_pronunciation_rows": sum(len(rows) for rows in words_by_group.values()),
        "word_pronunciation_groups_checked": len(words_by_group),
        "word_pronunciation_groups_with_pair_rows": len(set(words_by_group) & set(pairs_by_group)),
        "groups_with_duplicate_word_rows": groups_with_duplicate_rows,
        "groups_with_conflicting_paths": groups_with_conflicting_paths,
        "groups_with_conflicting_syllable_counts": groups_with_conflicting_counts,
        "alignment_status_counts": dict(sorted(status_counts.items())),
        "boku_word_pronunciation_groups_checked": sum(1 for word, _ in words_by_group if word in boku_vocab),
        "boku_groups_with_duplicate_word_rows": boku_groups_with_duplicate_rows,
        "boku_groups_with_conflicting_paths": boku_groups_with_conflicting_paths,
        "boku_groups_with_conflicting_syllable_counts": boku_groups_with_conflicting_counts,
        "boku_alignment_status_counts": dict(sorted(boku_status_counts.items())),
        "syllable_count_mismatch_difference_distribution": dict(sorted(count_mismatch_differences.items(), key=lambda item: int(item[0]))),
        "boku_syllable_count_mismatch_difference_distribution": dict(sorted(boku_count_mismatch_differences.items(), key=lambda item: int(item[0]))),
        "unique_words_with_exact_reconstruction_and_no_silent_graphemes": len(exact_words),
        "boku_unique_words_with_exact_reconstruction_and_no_silent_graphemes": len(boku_exact_words),
        "boku_exact_reconstruction_coverage_pct": round(100 * len(boku_exact_words) / max(1, len(boku_vocab)), 2),
        "silent_graphemes_are_not_assigned_by_guess": True,
        "raw_source_rows_exported": False,
    }


def summarize_boku_syllable_count_agreement(rows: list[dict], boku_metadata: dict, boku_vocab: set[str]) -> dict:
    lira_counts_by_word = defaultdict(set)
    lira_rows_by_word = defaultdict(list)
    for row in rows:
        word = norm(row.get("word"))
        count = row.get("syllable_count")
        if word and isinstance(count, int):
            lira_counts_by_word[word].add(count)
            lira_rows_by_word[word].append(row)

    metadata_by_word = {norm(word): record for word, record in boku_metadata.items()}
    metadata_count_words = {
        word for word, record in metadata_by_word.items()
        if isinstance(record.get("syllables"), int)
    }
    missing_boku_count_words = {
        word for word in boku_vocab if word not in metadata_count_words
    }
    lira_covers_missing = missing_boku_count_words & set(lira_counts_by_word)
    missing_with_multiple_counts = 0
    missing_with_unknown_types = 0
    missing_with_silent_graphemes = 0
    missing_with_pattern = 0
    for word in lira_covers_missing:
        if len(lira_counts_by_word[word]) > 1:
            missing_with_multiple_counts += 1
        rows_for_word = lira_rows_by_word[word]
        if any("unknown" in (row.get("syllable_types") or []) for row in rows_for_word):
            missing_with_unknown_types += 1
        if any(
            not str(item.get("phoneme") or "").strip()
            for row in rows_for_word for item in (row.get("path") or [])
        ):
            missing_with_silent_graphemes += 1
        if any(row.get("syllable_division") for row in rows_for_word):
            missing_with_pattern += 1

    matches = 0
    mismatches = 0
    variant_disagreements = 0
    estimated_matches = 0
    estimated_mismatches = 0
    estimated_variant_disagreements = 0
    cmudict_matches = 0
    cmudict_mismatches = 0
    cmudict_variant_disagreements = 0
    differences = Counter()
    compared_words = 0
    for word, record in metadata_by_word.items():
        boku_count = record.get("syllables")
        if word not in boku_vocab or not isinstance(boku_count, int) or word not in lira_counts_by_word:
            continue
        compared_words += 1
        variants = lira_counts_by_word[word]
        estimated = record.get("syllablesEstimated") is True
        if len(variants) > 1:
            variant_disagreements += 1
            if estimated:
                estimated_variant_disagreements += 1
            else:
                cmudict_variant_disagreements += 1
            continue
        lira_count = next(iter(variants))
        if lira_count == boku_count:
            matches += 1
            if estimated:
                estimated_matches += 1
            else:
                cmudict_matches += 1
        else:
            mismatches += 1
            differences[str(lira_count - boku_count)] += 1
            if estimated:
                estimated_mismatches += 1
            else:
                cmudict_mismatches += 1

    return {
        "boku_metadata_total_word_entries": len(metadata_by_word),
        "boku_metadata_words_with_syllable_count": len(metadata_count_words),
        "boku_vocabulary_metadata_words_with_syllable_count": len(metadata_count_words & boku_vocab),
        "boku_vocabulary_words_missing_syllable_count": len(missing_boku_count_words),
        "boku_words_compared_with_lira": compared_words,
        "boku_words_with_unambiguous_matching_count": matches,
        "boku_words_with_unambiguous_count_mismatch": mismatches,
        "boku_words_with_lira_variant_count_disagreement": variant_disagreements,
        "count_mismatch_difference_distribution_lira_minus_boku": dict(sorted(differences.items(), key=lambda item: int(item[0]))),
        "boku_manual_estimate_matches": estimated_matches,
        "boku_manual_estimate_mismatches": estimated_mismatches,
        "boku_manual_estimate_variant_disagreements": estimated_variant_disagreements,
        "boku_cmudict_based_matches": cmudict_matches,
        "boku_cmudict_based_mismatches": cmudict_mismatches,
        "boku_cmudict_based_variant_disagreements": cmudict_variant_disagreements,
        "boku_missing_syllable_count_words_with_lira_data": len(lira_covers_missing),
        "boku_missing_syllable_count_words_with_unambiguous_lira_count": len(lira_covers_missing) - missing_with_multiple_counts,
        "boku_missing_syllable_count_words_with_lira_variant_disagreement": missing_with_multiple_counts,
        "boku_missing_syllable_count_words_with_unknown_syllable_type": missing_with_unknown_types,
        "boku_missing_syllable_count_words_with_silent_graphemes": missing_with_silent_graphemes,
        "boku_missing_syllable_count_words_with_division_pattern": missing_with_pattern,
        "raw_source_rows_exported": False,
    }




def summarize_missing_count_word_alignment(words: list[dict], pairs: list[dict], boku_metadata: dict, boku_vocab: set[str]) -> dict:
    metadata_by_word = {norm(word): record for word, record in boku_metadata.items()}
    words_with_count = {
        word for word, record in metadata_by_word.items()
        if isinstance(record.get("syllables"), int)
    }
    missing_words = boku_vocab - words_with_count
    words_by_group = defaultdict(list)
    for row in words:
        key = (norm(row.get("word")), str(row.get("pronunciation") or ""))
        if key[0] in missing_words:
            words_by_group[key].append(row)
    pairs_by_group = defaultdict(list)
    for row in pairs:
        key = (norm(row.get("word")), str(row.get("pronunciation") or ""))
        if key[0] in missing_words:
            pairs_by_group[key].append(row)

    statuses_by_word = defaultdict(list)
    group_status_counts = Counter()
    for key, word_rows in words_by_group.items():
        paths = {
            tuple(
                (str(item.get("grapheme") or ""), str(item.get("phoneme") or ""), str(item.get("rule") or ""))
                for item in (row.get("path") or [])
            )
            for row in word_rows
        }
        counts = {row.get("syllable_count") for row in word_rows}
        if len(paths) > 1:
            status = "conflicting_paths"
        elif len(counts) > 1:
            status = "conflicting_syllable_counts"
        else:
            status = check_written_syllable_alignment(
                word_rows[0], pairs_by_group.get(key, [])
            )["status"]
        statuses_by_word[key[0]].append(status)
        group_status_counts[status] += 1

    words_with_any_exact = {
        word for word, statuses in statuses_by_word.items()
        if "exact_no_silent_graphemes" in statuses
    }
    words_with_all_exact = {
        word for word, statuses in statuses_by_word.items()
        if statuses and all(status == "exact_no_silent_graphemes" for status in statuses)
    }
    return {
        "boku_vocabulary_words_missing_syllable_count": len(missing_words),
        "missing_count_words_with_lira_pronunciation_data": len(statuses_by_word),
        "missing_count_words_with_any_exact_written_syllable_reconstruction": len(words_with_any_exact),
        "missing_count_words_with_all_pronunciation_groups_exact": len(words_with_all_exact),
        "missing_count_word_pronunciation_group_status_counts": dict(sorted(group_status_counts.items())),
        "raw_source_rows_exported": False,
    }

def load_boku_vocab() -> set[str]:
    data = json.loads((ROOT / "vocabulary.json").read_text(encoding="utf-8"))
    return {norm(row[0]) for row in data if isinstance(row, list) and row and norm(row[0])}


def load_boku_syllable_metadata() -> dict:
    data = json.loads((ROOT / "word-metadata.json").read_text(encoding="utf-8"))
    return {
        key: value for key, value in data.items()
        if not key.startswith("_") and isinstance(value, dict)
    }


def download_table(filename: str) -> tuple[list[dict], dict]:
    path = Path(hf_hub_download(
        repo_id=REPO_ID,
        filename=filename,
        repo_type="dataset",
        revision=REVISION,
    ))
    table = pq.read_table(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    meta = {
        "path": filename,
        "bytes": path.stat().st_size,
        "sha256": digest,
        "schema": [{"name": field.name, "type": str(field.type)} for field in table.schema],
    }
    return table.to_pylist(), meta


def main() -> None:
    boku_vocab = load_boku_vocab()
    boku_metadata = load_boku_syllable_metadata()
    words, words_meta = download_table("data/words.parquet")
    pairs, pairs_meta = download_table("data/letter_sound_pairs.parquet")
    rules, rules_meta = download_table("data/rules.parquet")

    report = {
        "audit": "Lira Phonics candidate coverage and structure audit",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source_repository": REPO_ID,
        "source_revision": REVISION,
        "source_card_license": "CC BY 4.0 for annotations; CMUdict source data is BSD 2-clause",
        "boku_vocabulary_words": len(boku_vocab),
        "files": {
            "words": words_meta,
            "letter_sound_pairs": pairs_meta,
            "rules": rules_meta,
        },
        "words_summary": summarize_words(words, boku_vocab),
        "boku_syllable_count_agreement": summarize_boku_syllable_count_agreement(
            words, boku_metadata, boku_vocab
        ),
        "missing_count_word_alignment_summary": summarize_missing_count_word_alignment(
            words, pairs, boku_metadata, boku_vocab
        ),
        "letter_sound_pairs_summary": summarize_letter_sound_pairs(pairs, boku_vocab),
        "written_syllable_alignment_summary": summarize_written_syllable_alignment(
            words, pairs, boku_vocab
        ),
        "rule_rows": len(rules),
        "enabled_rule_rows": sum(1 for row in rules if row.get("enabled") is True),
        "disabled_rule_rows": sum(1 for row in rules if row.get("enabled") is False),
        "records_approved": 0,
        "production_import": False,
        "raw_source_rows_exported": False,
        "interpretation": [
            "Syllable divisions are publisher-described as heuristic and General American.",
            "The word_family field is a phonological rime family, not a morphological family.",
            "Prefix and suffix fields are heuristic and are not approved as derivation edges.",
            "Compare matched pronunciation groups, not raw variant row counts, when reconciling words and letter-sound pairs.",
            "The null syllable_division field is expected for monosyllables; multisyllabic nulls need separate review.",
            "Letter-sound syllable indices require reconstruction tests before written syllable chunks can be trusted.",
            "Boku's existing syllable counts are primarily CMUdict vowel-phoneme counts, so agreement with Lira is a lineage consistency check, not independent validation.",
            "Silent graphemes are not assigned to written syllables by guesswork.",
        ],
    }
    target = OUT / "lira_phonics_candidate_aggregate.json"
    target.write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
