#!/usr/bin/env python3
"""Reconcile OpenGloss v1.3 lexemes with Boku; write aggregate counts only.

OpenGloss is synthetic. Its derivation strings are candidate hypotheses, not
approved family edges. No source words or definitions are exported.
"""
from __future__ import annotations

import csv
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import hf_hub_download

REPO = "mjbommar/opengloss-v1.3-dictionary"
REVISION = "23e762f81d82e860e6fac1421b377d1688dda9c1"
PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
MORPHYNET_PATH = "MorphyNet/MorphyNet/eng.derivational.v1.tsv"
SHARDS = [f"train-{i:05d}-of-00010.jsonl" for i in range(10)]
OUT = Path("opengloss-audit")
OUT.mkdir(exist_ok=True)
WORD_RE = re.compile(r"^[a-z]+(?:['’][a-z]+)?$")
ALLOWED_POS = {
    "noun", "verb", "adjective", "adverb", "pronoun", "determiner",
    "preposition", "conjunction", "interjection", "particle", "numeral",
}
POS_ALIASES = {
    "n": "noun", "v": "verb", "adj": "adjective", "a": "adjective",
    "adv": "adverb", "proper_noun": "proper noun",
}
DEFINITION_KEYS = {"definition", "gloss", "meaning", "short_definition"}
DERIVATION_KEYS = {"derivations", "derivation", "derived_words", "derived_forms", "all_derivations"}
INFLECTION_KEYS = {"inflections", "inflection", "forms", "inflected_forms", "all_inflections"}


def pair_key(left, right):
    a, b = norm(left), norm(right)
    if not a or not b or a == b:
        return None
    return tuple(sorted((a, b)))


def load_morphynet_relations():
    """Load directed MorphyNet derivations with endpoint POS, not just word pairs."""
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is required to cross-check OpenGloss against the pinned private MorphyNet mirror.")
    path = hf_hub_download(
        repo_id=PRIVATE_REPO, repo_type="dataset", filename=MORPHYNET_PATH,
        revision=PRIVATE_REVISION, token=token,
    )
    relations = set()
    with open(path, encoding="utf-8-sig", newline="") as handle:
        for row in csv.reader(handle, delimiter=chr(9)):
            if len(row) == 6:
                source, target = norm(row[0]), norm(row[1])
                source_pos, target_pos = normalize_morphynet_pos(row[2]), normalize_morphynet_pos(row[3])
                if source and target and source != target and source_pos and target_pos:
                    relations.add((source, target, source_pos, target_pos))
    return relations


def load_morphynet_pairs():
    """Compatibility helper for legacy aggregate comparisons."""
    return {pair_key(row[0], row[1]) for row in load_morphynet_relations()
            if pair_key(row[0], row[1])}


def norm(value):
    if not isinstance(value, str):
        return ""
    return re.sub(r"\s+", " ", value.strip().lower().replace("’", "'"))


def is_nonlemma_form(record):
    """Return True when an explicit base_form/lemma differs from the headword."""
    word = norm(record.get("word"))
    base = norm(record.get("base_form") or record.get("lemma"))
    return bool(word and base and base != word)


def normalize_morphynet_pos(value):
    p = norm(value).replace("_", " ")
    return {
        "n": "noun", "noun": "noun",
        "v": "verb", "verb": "verb",
        "j": "adjective", "adj": "adjective", "adjective": "adjective",
        "r": "adverb", "adv": "adverb", "adverb": "adverb",
    }.get(p, "")


def collect_typed_derivation_edges(record):
    """Return only explicitly directed OpenGloss derivation edges with endpoint POS."""
    word = norm(record.get("word"))
    record_pos = collect_pos(record)
    result = set()
    edges = record.get("edges", [])
    if not isinstance(edges, list):
        return result
    for edge in edges:
        if not isinstance(edge, dict):
            continue
        relation = norm(edge.get("relationship_type") or edge.get("type"))
        if not relation.startswith("derivation_"):
            continue
        source = norm(edge.get("source_word")) or word
        target = norm(edge.get("target_word"))
        if not source or not target or source == target:
            continue
        source_pos = normalize_morphynet_pos(edge.get("source_pos"))
        target_pos = normalize_morphynet_pos(edge.get("target_pos"))
        relation_pos = normalize_morphynet_pos(relation.removeprefix("derivation_"))
        if not source_pos and source == word and len(record_pos) == 1:
            source_pos = normalize_morphynet_pos(next(iter(record_pos)))
        if not target_pos:
            target_pos = relation_pos
        if source_pos and target_pos:
            result.add((source, target, source_pos, target_pos))
    return result


def walk_values(value, keys):
    """Yield strings stored beneath known semantic keys in nested JSON."""
    if isinstance(value, dict):
        for key, child in value.items():
            if str(key).lower() in keys:
                if isinstance(child, str) and child.strip():
                    yield child
                elif isinstance(child, list):
                    for item in child:
                        if isinstance(item, str) and item.strip():
                            yield item
                        elif isinstance(item, dict):
                            for nested_key in ("word", "form", "text", "value", "definition", "gloss"):
                                nested = item.get(nested_key)
                                if isinstance(nested, str) and nested.strip():
                                    yield nested
            yield from walk_values(child, keys)
    elif isinstance(value, list):
        for child in value:
            yield from walk_values(child, keys)


def collect_definitions(record):
    values = set(walk_values(record, DEFINITION_KEYS))
    # Some v1.x records expose an already flattened definition list.
    flat = record.get("all_definitions")
    if isinstance(flat, list):
        values.update(x for x in flat if isinstance(x, str) and x.strip())
    elif isinstance(flat, str) and flat.strip():
        values.add(flat)
    return {re.sub(r"\s+", " ", x.strip()) for x in values if len(x.strip()) >= 3}


def collect_pos(record):
    raw = record.get("parts_of_speech", [])
    if isinstance(raw, str):
        raw = [raw]
    values = set()
    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, str):
                p = norm(item).replace("_", " ")
                p = POS_ALIASES.get(p, p)
                if p in ALLOWED_POS:
                    values.add(p)
    # Nested entries/senses may carry POS even when the top-level list is absent.
    for key in ("entries", "senses"):
        nested = record.get(key)
        if isinstance(nested, dict):
            nested = [nested]
        if isinstance(nested, list):
            for item in nested:
                if isinstance(item, dict):
                    p = norm(item.get("part_of_speech") or item.get("pos")).replace("_", " ")
                    p = POS_ALIASES.get(p, p)
                    if p in ALLOWED_POS:
                        values.add(p)
    return values


def collect_relation_words(record, keys):
    found = set()
    for item in walk_values(record, keys):
        w = norm(item)
        if WORD_RE.fullmatch(w):
            found.add(w)
    # OpenGloss v1.3 stores flattened morphology in all_derivations and
    # all_inflections, and typed morphology in its edge list.
    edges = record.get("edges", [])
    if isinstance(edges, list):
        for edge in edges:
            if not isinstance(edge, dict):
                continue
            relation = norm(edge.get("relationship_type") or edge.get("type"))
            is_derivation = relation.startswith("derivation")
            is_inflection = relation == "inflection" or relation.startswith("inflection_")
            if (is_derivation and "all_derivations" in keys) or (is_inflection and "all_inflections" in keys):
                for field in ("target_word", "word", "form", "target"):
                    w = norm(edge.get(field))
                    if WORD_RE.fullmatch(w):
                        found.add(w)
    # Relationship records may be dictionaries whose word is nested in a list.
    for key in keys:
        value = record.get(key)
        if isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    for field in ("word", "form", "derived", "lemma", "target"):
                        w = norm(item.get(field))
                        if WORD_RE.fullmatch(w):
                            found.add(w)
    return found


def load_boku():
    with Path("vocabulary.json").open(encoding="utf-8") as handle:
        vocabulary = json.load(handle)
    words = {norm(row[0]) for row in vocabulary if isinstance(row, list) and row}
    with Path("word-families.json").open(encoding="utf-8") as handle:
        families = json.load(handle)
    groups = families.get("groups", []) if isinstance(families, dict) else []
    family_words = {
        norm(word)
        for group in groups if isinstance(group, dict)
        for word in group.get("words", [])
        if norm(word)
    }
    return words, family_words, len(groups)


def main():
    boku_words, boku_family_words, family_group_count = load_boku()
    counts = Counter()
    pos_counts = Counter()
    relation_counts = Counter()
    new_words = set()
    new_with_definition_pos = set()
    new_definition_only = set()
    new_pos_only = set()
    new_with_derivation_to_boku = set()
    new_with_derivation_to_family = set()
    inflection_forms = set()
    opengloss_derivation_pairs = set()
    opengloss_derivation_pairs_to_boku = set()
    opengloss_derivation_pairs_to_family = set()
    opengloss_typed_edges_to_boku = set()
    opengloss_typed_edges_to_family = set()
    seen_ids = set()

    for shard in SHARDS:
        path = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=shard,
            revision=REVISION, token=False,
        )
        with open(path, encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, 1):
                if not line.strip():
                    continue
                counts["rows_read"] += 1
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise RuntimeError(f"Invalid JSON in {shard}:{line_number}") from exc
                if not isinstance(record, dict):
                    counts["non_object_rows"] += 1
                    continue
                word = norm(record.get("word"))
                if not word:
                    counts["missing_word"] += 1
                    continue
                identifier = record.get("id")
                if identifier:
                    if identifier in seen_ids:
                        counts["duplicate_ids"] += 1
                    seen_ids.add(identifier)
                counts["records_with_word"] += 1
                if not WORD_RE.fullmatch(word):
                    counts["not_single_word_or_nonstandard_form"] += 1
                    continue
                kind = norm(record.get("kind") or record.get("lexeme_type"))
                if kind in {"proper_noun", "abbreviation", "affix", "idiom", "phrasal_verb"}:
                    counts["excluded_by_lexeme_kind"] += 1
                    continue
                if kind == "compound" or " " in word or "-" in word:
                    counts["multiword_or_compound"] += 1
                    continue
                if is_nonlemma_form(record):
                    counts["likely_inflection_or_nonlemma"] += 1
                    inflection_forms.add(word)
                    continue
                definitions = collect_definitions(record)
                pos = collect_pos(record)
                if not definitions:
                    counts["single_word_without_definition"] += 1
                if not pos:
                    counts["single_word_without_supported_pos"] += 1
                for p in pos:
                    pos_counts[p] += 1
                if word in boku_words:
                    counts["already_in_boku_vocabulary"] += 1
                    if definitions:
                        counts["existing_boku_words_with_definition"] += 1
                    continue
                # A curated-family member is still new to the vocabulary and
                # should count as an expansion candidate.
                new_words.add(word)
                if word in boku_family_words:
                    counts["already_in_curated_family_not_vocabulary"] += 1
                if definitions and pos:
                    new_with_definition_pos.add(word)
                elif definitions:
                    new_definition_only.add(word)
                elif pos:
                    new_pos_only.add(word)
                for edge in collect_typed_derivation_edges(record):
                    source, target, source_pos, target_pos = edge
                    if source in new_words and target in boku_words or target in new_words and source in boku_words:
                        opengloss_typed_edges_to_boku.add(edge)
                    if source in new_words and target in boku_family_words or target in new_words and source in boku_family_words:
                        opengloss_typed_edges_to_family.add(edge)
                derivations = collect_relation_words(record, DERIVATION_KEYS)
                if derivations:
                    relation_counts["records_with_derivation_candidates"] += 1
                if derivations & boku_words:
                    new_with_derivation_to_boku.add(word)
                if derivations & boku_family_words:
                    new_with_derivation_to_family.add(word)
                for target in derivations:
                    pair = pair_key(word, target)
                    if pair:
                        opengloss_derivation_pairs.add(pair)
                        if target in boku_words:
                            opengloss_derivation_pairs_to_boku.add(pair)
                        if target in boku_family_words:
                            opengloss_derivation_pairs_to_family.add(pair)
                inflections = collect_relation_words(record, INFLECTION_KEYS)
                inflection_forms.update(inflections)

    morphynet_relations = load_morphynet_relations()
    morphynet_pairs = {pair_key(source, target) for source, target, _, _ in morphynet_relations}
    morphynet_pairs.discard(None)
    strict_edges_to_boku = opengloss_typed_edges_to_boku & morphynet_relations
    strict_edges_to_family = opengloss_typed_edges_to_family & morphynet_relations
    # Audit the possibility that OpenGloss encodes derivation direction opposite
    # to MorphyNet. Keep this separate from exact-direction evidence.
    morphynet_relations_reversed = {
        (target, source, target_pos, source_pos)
        for source, target, source_pos, target_pos in morphynet_relations
    }
    reverse_direction_edges_to_boku = opengloss_typed_edges_to_boku & morphynet_relations_reversed
    reverse_direction_edges_to_family = opengloss_typed_edges_to_family & morphynet_relations_reversed
    strict_words_to_boku = {
        target if target not in boku_words else source
        for source, target, _, _ in strict_edges_to_boku
    }
    strict_words_to_family = {
        target if target not in boku_family_words else source
        for source, target, _, _ in strict_edges_to_family
    }
    reverse_words_to_boku = {
        target if target not in boku_words else source
        for source, target, _, _ in reverse_direction_edges_to_boku
    }
    reverse_words_to_family = {
        target if target not in boku_family_words else source
        for source, target, _, _ in reverse_direction_edges_to_family
    }
    shared_derivation_pairs = opengloss_derivation_pairs & morphynet_pairs
    shared_pairs_to_boku = opengloss_derivation_pairs_to_boku & morphynet_pairs
    shared_pairs_to_family = opengloss_derivation_pairs_to_family & morphynet_pairs
    shared_candidate_words_to_boku = {left if right in boku_words else right for left, right in shared_pairs_to_boku}
    shared_candidate_words_to_family = {left if right in boku_family_words else right for left, right in shared_pairs_to_family}

    counts["unique_new_single_word_candidates"] = len(new_words)
    counts["new_candidates_with_definition_and_pos"] = len(new_with_definition_pos)
    counts["new_candidates_definition_only"] = len(new_definition_only)
    counts["new_candidates_pos_only"] = len(new_pos_only)
    counts["new_candidates_with_opengloss_derivation_to_boku_word"] = len(new_with_derivation_to_boku)
    counts["new_candidates_with_opengloss_derivation_to_curated_family_word"] = len(new_with_derivation_to_family)
    counts["distinct_inflection_forms_seen"] = len(inflection_forms)
    counts["opengloss_unique_derivation_pairs"] = len(opengloss_derivation_pairs)
    counts["pinned_morphynet_unique_derivation_pairs"] = len(morphynet_pairs)
    counts["opengloss_derivation_pairs_shared_with_morphynet"] = len(shared_derivation_pairs)
    counts["opengloss_derivation_pairs_to_boku_shared_with_morphynet"] = len(shared_pairs_to_boku)
    counts["opengloss_derivation_pairs_to_curated_family_shared_with_morphynet"] = len(shared_pairs_to_family)
    counts["new_candidates_with_morphynet_shared_derivation_to_boku_word"] = len(shared_candidate_words_to_boku)
    counts["new_candidates_with_morphynet_shared_derivation_to_curated_family_word"] = len(shared_candidate_words_to_family)
    counts["opengloss_explicit_directed_pos_edges_to_boku_matching_morphynet"] = len(strict_edges_to_boku)
    counts["new_candidates_with_directed_pos_matched_morphynet_derivation_to_boku"] = len(strict_words_to_boku)
    counts["opengloss_explicit_directed_pos_edges_to_family_matching_morphynet"] = len(strict_edges_to_family)
    counts["new_candidates_with_directed_pos_matched_morphynet_derivation_to_family"] = len(strict_words_to_family)
    counts["opengloss_explicit_directed_pos_edges_matching_morphynet_in_reverse_direction_to_boku"] = len(reverse_direction_edges_to_boku)
    counts["new_candidates_with_directed_pos_matched_morphynet_derivation_to_boku_in_reverse_direction"] = len(reverse_words_to_boku)
    counts["opengloss_explicit_directed_pos_edges_matching_morphynet_in_reverse_direction_to_family"] = len(reverse_direction_edges_to_family)
    counts["new_candidates_with_directed_pos_matched_morphynet_derivation_to_family_in_reverse_direction"] = len(reverse_words_to_family)
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": {
            "repository": REPO,
            "revision": REVISION,
            "shards": len(SHARDS),
            "cross_check_source": PRIVATE_REPO,
            "cross_check_revision": PRIVATE_REVISION,
            "cross_check_file": MORPHYNET_PATH,
            "declared_license": "CC BY 4.0",
            "quality_note": "Synthetic LLM-generated dictionary content. Counts are candidates, not approval or verified lexical facts.",
        },
        "boku_baseline": {
            "vocabulary_words": len(boku_words),
            "curated_family_groups": family_group_count,
            "curated_family_unique_words": len(boku_family_words),
        },
        "record_counts": dict(sorted(counts.items())),
        "pos_record_counts": dict(sorted(pos_counts.items())),
        "derivation_relation_counts": dict(sorted(relation_counts.items())),
        "interpretation": {
            "definition_and_pos": "A headword has at least one extractable definition string and at least one supported English POS. Synthetic definitions/POS still require sampling and review.",
            "family_links": "Legacy pair overlap is normalized and undirected. Strict exact-direction matches require an explicit OpenGloss derivation edge with endpoint POS to match MorphyNet source word, target word, source POS, and target POS. A separate reverse-direction audit checks whether the same typed edge matches only after swapping both endpoints and POS; reverse matches are reported separately and are not silently treated as exact-direction matches. Only explicit typed edges with usable POS are counted; absence of a match is not evidence against a derivation. MorphyNet and UniMorph share upstream lineage, and OpenGloss is synthetic, so this is corroboration rather than independent proof.",
            "inflections": "Inflection forms are counted separately and never added to the new headword count.",
            "syllables": "No syllable counts are inferred or fabricated by this pipeline.",
            "export": "Aggregate-only report. No word list, definitions, or raw source records are written.",
        },
        "safety": "No source records, word lists, or raw data are emitted.",
    }
    (OUT / "opengloss-reconciliation.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "rows_read": counts["rows_read"],
        "unique_new_single_word_candidates": len(new_words),
        "new_candidates_with_definition_and_pos": len(new_with_definition_pos),
        "new_candidates_with_opengloss_derivation_to_boku_word": len(new_with_derivation_to_boku),
        "distinct_inflection_forms_seen": len(inflection_forms),
        "morphynet_shared_derivation_pairs_to_boku": len(shared_pairs_to_boku),
        "new_candidates_with_morphynet_shared_derivation_to_boku_word": len(shared_candidate_words_to_boku),
        "report": str(OUT / "opengloss-reconciliation.json"),
    }, indent=2))


if __name__ == "__main__":
    main()
