"""Aggregate-only comparison of OEWN entry coverage for Boku vocabulary."""
from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from typing import Any


def canonical_hash(value: Any) -> str:
    payload = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def load_boku_vocabulary_words(value: Any) -> set[str]:
    """Read the first string field from each Boku vocabulary row."""
    if not isinstance(value, list):
        raise ValueError("Boku vocabulary must be a JSON array")
    words: set[str] = set()
    for row in value:
        if not isinstance(row, list) or not row or not isinstance(row[0], str):
            raise ValueError("Boku vocabulary contains a malformed word row")
        word = " ".join(row[0].strip().casefold().split())
        if not word:
            raise ValueError("Boku vocabulary contains a blank word")
        words.add(word)
    return words


def _entry_lemma(entry_key: str) -> str:
    if not isinstance(entry_key, str) or not entry_key:
        raise ValueError("OEWN entry keys must be non-empty strings")
    return " ".join(entry_key.split("%", 1)[0].replace("_", " ").casefold().split())


def compare_boku_entries(
    boku_words: set[str],
    official_entries: dict[str, Any],
    private_entries: dict[str, Any],
) -> dict[str, int]:
    """Compare entry-key and payload changes only for Boku vocabulary lemmas."""
    official_by_word: dict[str, dict[str, Any]] = defaultdict(dict)
    private_by_word: dict[str, dict[str, Any]] = defaultdict(dict)

    for key, record in official_entries.items():
        lemma = _entry_lemma(key)
        if lemma in boku_words:
            official_by_word[lemma][key] = record
    for key, record in private_entries.items():
        lemma = _entry_lemma(key)
        if lemma in boku_words:
            private_by_word[lemma][key] = record

    terms_official = set(official_by_word)
    terms_private = set(private_by_word)
    shared_terms = terms_official & terms_private
    shared_keys = official_only_keys = private_only_keys = 0
    payload_matches = payload_differences = 0
    terms_with_key_changes = terms_with_payload_changes = 0

    for word in shared_terms:
        official = official_by_word[word]
        private = private_by_word[word]
        official_keys = set(official)
        private_keys = set(private)
        shared = official_keys & private_keys
        shared_keys += len(shared)
        official_only_keys += len(official_keys - private_keys)
        private_only_keys += len(private_keys - official_keys)
        if official_keys != private_keys:
            terms_with_key_changes += 1
        changed = False
        for key in shared:
            if canonical_hash(official[key]) == canonical_hash(private[key]):
                payload_matches += 1
            else:
                payload_differences += 1
                changed = True
        if changed:
            terms_with_payload_changes += 1

    official_only_terms = terms_official - terms_private
    private_only_terms = terms_private - terms_official
    return {
        "boku_vocabulary_unique_words": len(boku_words),
        "boku_terms_with_official_oewn_entries": len(terms_official),
        "boku_terms_with_private_oewn_entries": len(terms_private),
        "boku_terms_with_entries_in_both": len(shared_terms),
        "boku_terms_without_oewn_entries_in_either": len(
            boku_words - terms_official - terms_private
        ),
        "boku_terms_official_only": len(official_only_terms),
        "boku_terms_private_only": len(private_only_terms),
        "boku_terms_with_entry_key_set_changes": terms_with_key_changes,
        "boku_terms_with_shared_entry_payload_changes": terms_with_payload_changes,
        "boku_shared_entry_keys": shared_keys,
        "boku_official_only_entry_keys": official_only_keys,
        "boku_private_only_entry_keys": private_only_keys,
        "boku_shared_entry_payload_matches": payload_matches,
        "boku_shared_entry_payload_differences": payload_differences,
    }
