#!/usr/bin/env python3
"""Cross-check OpenGloss single-word candidates against pinned Open English WordNet 2025.

OEWN presence is lexical coverage evidence, not proof that an OpenGloss definition
is correct. Synonym/synset relations are never treated as derivational family links.
Only aggregate counts are written.
"""
from __future__ import annotations

import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download
try:
    from .reconcile_opengloss import DERIVATION_KEYS, collect_relation_words, load_morphynet_pairs, pair_key
except ImportError:
    from reconcile_opengloss import DERIVATION_KEYS, collect_relation_words, load_morphynet_pairs, pair_key

OPEN_REPO = "mjbommar/opengloss-v1.3-dictionary"
OPEN_REVISION = "23e762f81d82e860e6fac1421b377d1688dda9c1"
PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
OEWN_DIR = "Open-English-WordNet/"
SHARDS = [f"train-{i:05d}-of-00010.jsonl" for i in range(10)]
WORD_RE = re.compile(r"^[a-z]+(?:[''][a-z]+)?$")
POS_MAP = {"n": "noun", "v": "verb", "a": "adjective", "s": "adjective", "r": "adverb"}
POS_NAMES = {"noun", "verb", "adjective", "adverb"}
OUT = Path("opengloss-audit")


def norm(value):
    if not isinstance(value, str):
        return ""
    return re.sub(r"\\s+", " ", value.strip().lower().replace("’", "'"))


def simple_headword(value):
    word = norm(value)
    return word if WORD_RE.fullmatch(word) else ""


def load_oewn(token):
    api = HfApi(token=token)
    paths = api.list_repo_files(repo_id=PRIVATE_REPO, repo_type="dataset", revision=PRIVATE_REVISION)
    json_paths = sorted(p for p in paths if p.startswith(OEWN_DIR) and p.lower().endswith(".json"))
    entry_paths = [p for p in json_paths if p.rsplit("/", 1)[-1].startswith("entries-")]
    synset_paths = [p for p in json_paths if p.rsplit("/", 1)[-1].startswith(("noun.", "verb.", "adj.", "adv."))]
    if len(entry_paths) != 27 or len(synset_paths) < 40:
        raise RuntimeError(f"Unexpected OEWN mirror layout: {len(entry_paths)} entry shards, {len(synset_paths)} synset shards")

    entries = defaultdict(lambda: defaultdict(set))
    for filename in entry_paths:
        local = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=filename,
                                revision=PRIVATE_REVISION, token=token)
        with open(local, encoding="utf-8") as handle:
            data = json.load(handle)
        for raw_word, pos_records in data.items():
            word = simple_headword(raw_word.replace("_", " "))
            if not word or not isinstance(pos_records, dict):
                continue
            for pos_code, pos_record in pos_records.items():
                pos = POS_MAP.get(pos_code)
                if not pos or not isinstance(pos_record, dict):
                    continue
                senses = pos_record.get("sense", [])
                if isinstance(senses, list):
                    for sense in senses:
                        if isinstance(sense, dict) and isinstance(sense.get("synset"), str):
                            entries[word][pos].add(sense["synset"])

    synsets = {}
    for filename in synset_paths:
        local = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=filename,
                                revision=PRIVATE_REVISION, token=token)
        with open(local, encoding="utf-8") as handle:
            data = json.load(handle)
        for synset_id, record in data.items():
            if isinstance(record, dict):
                definitions = record.get("definition", [])
                if isinstance(definitions, str):
                    definitions = [definitions]
                has_gloss = isinstance(definitions, list) and any(isinstance(x, str) and x.strip() for x in definitions)
                members = record.get("members", [])
                if not isinstance(members, list):
                    members = []
                synsets[synset_id] = {"has_gloss": has_gloss, "members": members}
    return entries, synsets, len(entry_paths), len(synset_paths)


def collect_opengloss_candidates():
    candidates = {}
    for shard in SHARDS:
        local = hf_hub_download(repo_id=OPEN_REPO, repo_type="dataset", filename=shard,
                                revision=OPEN_REVISION, token=False)
        with open(local, encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                record = json.loads(line)
                if not isinstance(record, dict):
                    continue
                word = simple_headword(record.get("word"))
                if not word:
                    continue
                kind = norm(record.get("kind") or record.get("lexeme_type"))
                if kind in {"proper_noun", "abbreviation", "affix", "idiom", "phrasal_verb", "compound"}:
                    continue
                base = norm(record.get("base_form") or record.get("lemma"))
                if base and base != word:
                    continue
                raw_pos = record.get("parts_of_speech", [])
                if isinstance(raw_pos, str):
                    raw_pos = [raw_pos]
                pos = set()
                for item in raw_pos if isinstance(raw_pos, list) else []:
                    p = norm(item).replace("_", " ")
                    p = {"adj": "adjective", "a": "adjective", "adv": "adverb", "n": "noun", "v": "verb"}.get(p, p)
                    if p in POS_NAMES:
                        pos.add(p)
                if pos:
                    candidates.setdefault(word, set()).update(pos)
    with open("vocabulary.json", encoding="utf-8") as handle:
        boku = {norm(row[0]) for row in json.load(handle) if isinstance(row, list) and row}
    return {word: pos for word, pos in candidates.items() if word not in boku}


def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is required for the pinned private OEWN mirror")
    candidates = collect_opengloss_candidates()
    entries, synsets, entry_shards, synset_shards = load_oewn(token)
    with open("vocabulary.json", encoding="utf-8") as handle:
        boku_words = {norm(row[0]) for row in json.load(handle) if isinstance(row, list) and row}
    with open("word-families.json", encoding="utf-8") as handle:
        family_data = json.load(handle)
    family_groups = family_data.get("groups", []) if isinstance(family_data, dict) else []
    family_words = {
        norm(word) for group in family_groups if isinstance(group, dict)
        for word in group.get("words", []) if norm(word)
    }
    derivation_pairs_to_boku = set()
    derivation_pairs_to_family = set()
    for shard in SHARDS:
        local = hf_hub_download(repo_id=OPEN_REPO, repo_type="dataset", filename=shard,
                                revision=OPEN_REVISION, token=False)
        with open(local, encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                record = json.loads(line)
                if not isinstance(record, dict):
                    continue
                word = simple_headword(record.get("word"))
                if word not in candidates:
                    continue
                for target in collect_relation_words(record, DERIVATION_KEYS):
                    if target in boku_words:
                        pair = pair_key(word, target)
                        if pair:
                            derivation_pairs_to_boku.add(pair)
                    if target in family_words:
                        pair = pair_key(word, target)
                        if pair:
                            derivation_pairs_to_family.add(pair)
    morphynet_pairs = load_morphynet_pairs()
    shared_to_boku = derivation_pairs_to_boku & morphynet_pairs
    shared_to_family = derivation_pairs_to_family & morphynet_pairs
    shared_candidate_words_to_boku = {
        left if left in candidates else right for left, right in shared_to_boku
    } & set(candidates)
    shared_candidate_words_to_family = {
        left if left in candidates else right for left, right in shared_to_family
    } & set(candidates)
    counts = Counter()
    matched_pos = Counter()
    candidate_pos = Counter()
    with_gloss = set()
    with_exact_pos = set()
    with_any_oewn_sense = set()
    synset_overlap_with_boku = set()

    for word, pos_set in candidates.items():
        for pos in pos_set:
            candidate_pos[pos] += 1
        oewn_pos = set(entries.get(word, {}))
        if not oewn_pos:
            continue
        with_any_oewn_sense.add(word)
        matched = pos_set & oewn_pos
        if matched:
            with_exact_pos.add(word)
            for pos in matched:
                matched_pos[pos] += 1
        linked_synsets = set().union(*entries[word].values()) if entries[word] else set()
        if any(synsets.get(s, {}).get("has_gloss", False) for s in linked_synsets):
            with_gloss.add(word)
        for sid in linked_synsets:
            members = synsets.get(sid, {}).get("members", [])
            if any(norm(member.replace("_", " ")) in boku_words for member in members if isinstance(member, str)):
                synset_overlap_with_boku.add(word)

    counts["opengloss_new_candidates_with_oewn_scope_pos"] = len(candidates)
    counts["candidate_words_found_in_oewn"] = len(with_any_oewn_sense)
    counts["candidate_words_with_exact_pos_match"] = len(with_exact_pos)
    counts["candidate_words_with_oewn_gloss_coverage"] = len(with_gloss)
    counts["candidate_words_sharing_oewn_synset_with_existing_boku_word"] = len(synset_overlap_with_boku)
    counts["candidate_words_not_found_in_oewn"] = len(candidates) - len(with_any_oewn_sense)
    counts["morphynet_shared_derivation_candidates_to_boku"] = len(shared_candidate_words_to_boku)
    counts["morphynet_shared_derivation_candidates_to_boku_also_found_in_oewn"] = len(shared_candidate_words_to_boku & with_any_oewn_sense)
    counts["morphynet_shared_derivation_candidates_to_boku_with_exact_oewn_pos"] = len(shared_candidate_words_to_boku & with_exact_pos)
    counts["morphynet_shared_derivation_candidates_to_curated_family"] = len(shared_candidate_words_to_family)
    counts["morphynet_shared_derivation_candidates_to_curated_family_also_found_in_oewn"] = len(shared_candidate_words_to_family & with_any_oewn_sense)
    counts["morphynet_shared_derivation_candidates_to_curated_family_with_exact_oewn_pos"] = len(shared_candidate_words_to_family & with_exact_pos)

    rates = {
        "oewn_headword_match_rate_pct": round(100 * len(with_any_oewn_sense) / len(candidates), 2) if candidates else 0.0,
        "exact_pos_match_rate_pct": round(100 * len(with_exact_pos) / len(candidates), 2) if candidates else 0.0,
        "synset_overlap_with_boku_rate_pct": round(100 * len(synset_overlap_with_boku) / len(candidates), 2) if candidates else 0.0,
    }
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "sources": {
            "opengloss": {"repository": OPEN_REPO, "revision": OPEN_REVISION},
            "oewn": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION,
                     "directory": OEWN_DIR, "entry_shards": entry_shards, "synset_shards": synset_shards,
                     "license": "CC BY 4.0; retain OEWN and Princeton WordNet attribution"}
        },
        "counts": dict(sorted(counts.items())),
        "rates_pct": rates,
        "candidate_pos_counts": dict(sorted(candidate_pos.items())),
        "exact_pos_match_counts": dict(sorted(matched_pos.items())),
        "interpretation": {
            "coverage": "Exact normalized headword presence and POS agreement are dictionary coverage checks, not proof that OpenGloss definitions are correct.",
            "gloss": "A candidate has gloss coverage when at least one linked OEWN synset has a non-empty definition.",
            "synset_overlap": "Shared synsets with existing Boku words indicate semantic/synonym-group overlap only. They are not derivational or word-family evidence.",
            "family_links": "The inspected OEWN entry and synset structures do not provide a direct derivational family relation field. No family links are inferred from hypernyms, synonyms, or other semantic relations. MorphyNet-shared OpenGloss derivation candidates are still candidates, not confirmed links; matching is undirected and does not compare POS or relation direction.",
            "pos_scope": "This regular OEWN edition covers nouns, verbs, adjectives, and adverbs; lack of a match for other POS categories is not evidence that a word is invalid.",
            "review": "OEWN presence is corroboration for lexical existence and POS only. OpenGloss synthetic definitions and family claims still require review.",
            "export": "Aggregate-only; no headwords, definitions, examples, or raw lexical records are exported."
        }
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "opengloss-oewn-crosscheck.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"counts": dict(counts), "candidate_pos_counts": dict(candidate_pos),
                      "exact_pos_match_counts": dict(matched_pos), "report": str(OUT / "opengloss-oewn-crosscheck.json")}, indent=2))


if __name__ == "__main__":
    main()
