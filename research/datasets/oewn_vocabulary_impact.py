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


def changed_field_paths(left: Any, right: Any, prefix: str = "") -> set[str]:
    """Return structural field paths that differ, never field values."""
    if isinstance(left, dict) and isinstance(right, dict):
        paths: set[str] = set()
        for key in set(left) | set(right):
            path = f"{prefix}.{key}" if prefix else str(key)
            if key not in left or key not in right:
                paths.add(path)
            else:
                paths.update(changed_field_paths(left[key], right[key], path))
        return paths
    if canonical_hash(left) == canonical_hash(right):
        return set()
    return {prefix or "$"}


def _entry_lemma(entry_key: str) -> str:
    if not isinstance(entry_key, str) or not entry_key:
        raise ValueError("OEWN entry keys must be non-empty strings")
    return " ".join(entry_key.split("%", 1)[0].replace("_", " ").casefold().split())



def _linked_synsets(boku_words: set[str], entries: dict[str, Any]) -> dict[str, set[str]]:
    linked: dict[str, set[str]] = defaultdict(set)
    for raw_lemma, buckets in entries.items():
        lemma = " ".join(str(raw_lemma).replace("_", " ").casefold().split())
        if lemma not in boku_words or not isinstance(buckets, dict):
            continue
        for entry in buckets.values():
            if not isinstance(entry, dict):
                continue
            for sense in entry.get("sense", []) or []:
                if not isinstance(sense, dict):
                    continue
                synset_id = sense.get("synset")
                if isinstance(synset_id, str) and synset_id:
                    linked[lemma].add(synset_id)
    return linked


def compare_boku_synsets(
    boku_words: set[str],
    official_entries: dict[str, Any],
    private_entries: dict[str, Any],
    official_synsets: dict[str, Any],
    private_synsets: dict[str, Any],
) -> dict[str, int]:
    """Compare synset payloads reachable from Boku terms, without exporting IDs."""
    official_links = _linked_synsets(boku_words, official_entries)
    private_links = _linked_synsets(boku_words, private_entries)
    official_ids = set().union(*official_links.values()) if official_links else set()
    private_ids = set().union(*private_links.values()) if private_links else set()
    shared_ids = official_ids & private_ids
    official_only_ids = official_ids - private_ids
    private_only_ids = private_ids - official_ids
    changed_field_path_counts: dict[str, int] = defaultdict(int)
    payload_matches = sum(
        canonical_hash(official_synsets[sid]) == canonical_hash(private_synsets[sid])
        for sid in shared_ids if sid in official_synsets and sid in private_synsets
    )
    comparable_shared = sum(
        sid in official_synsets and sid in private_synsets for sid in shared_ids
    )
    payload_differences = comparable_shared - payload_matches
    terms_official = set(official_links)
    terms_private = set(private_links)
    terms_shared = terms_official & terms_private
    terms_with_link_changes = sum(
        official_links[word] != private_links[word] for word in terms_shared
    )
    terms_with_payload_changes = set()
    for word in terms_shared:
        for sid in official_links[word] & private_links[word]:
            if sid in official_synsets and sid in private_synsets:
                if canonical_hash(official_synsets[sid]) != canonical_hash(private_synsets[sid]):
                    terms_with_payload_changes.add(word)
    for sid in shared_ids:
        if sid in official_synsets and sid in private_synsets:
            if canonical_hash(official_synsets[sid]) != canonical_hash(private_synsets[sid]):
                for field_path in changed_field_paths(official_synsets[sid], private_synsets[sid]):
                    changed_field_path_counts[field_path] += 1
    return {
        "boku_terms_with_official_synset_links": len(terms_official),
        "boku_terms_with_private_synset_links": len(terms_private),
        "boku_terms_with_synset_links_in_both": len(terms_shared),
        "boku_terms_with_synset_link_set_changes": terms_with_link_changes,
        "boku_terms_with_linked_synset_payload_changes": len(terms_with_payload_changes),
        "boku_official_unique_linked_synsets": len(official_ids),
        "boku_private_unique_linked_synsets": len(private_ids),
        "boku_shared_linked_synsets": len(shared_ids),
        "boku_official_only_linked_synsets": len(official_only_ids),
        "boku_private_only_linked_synsets": len(private_only_ids),
        "boku_shared_linked_synset_payload_matches": payload_matches,
        "boku_shared_linked_synset_payload_differences": payload_differences,
        "boku_shared_linked_synsets_missing_from_either_payload_map": len(shared_ids) - comparable_shared,
        "boku_shared_linked_synset_changed_field_path_counts": dict(sorted(changed_field_path_counts.items())),
    }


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
    changed_field_path_counts: dict[str, int] = defaultdict(int)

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
                for field_path in changed_field_paths(official[key], private[key]):
                    changed_field_path_counts[field_path] += 1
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
        "boku_shared_entry_changed_field_path_counts": dict(sorted(changed_field_path_counts.items())),
    }
