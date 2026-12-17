#!/usr/bin/env python3
"""Aggregate-only lexical definition screening for pinned OpenGloss and OEWN.

Token overlap is a weak triage signal, never semantic validation. No lexical
records, headwords, definitions, or examples are exported.
"""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download

try:
    from .reconcile_opengloss import (
        REPO, REVISION, SHARDS, WORD_RE, norm, collect_definitions, collect_pos,
        collect_relation_words, DERIVATION_KEYS, pair_key, load_morphynet_pairs, load_morphynet_relations, collect_typed_derivation_edges, load_boku,
    )
except ImportError:
    from reconcile_opengloss import (
        REPO, REVISION, SHARDS, WORD_RE, norm, collect_definitions, collect_pos,
        collect_relation_words, DERIVATION_KEYS, pair_key, load_morphynet_pairs,
        load_morphynet_relations, collect_typed_derivation_edges, load_boku,
    )

PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
OEWN_DIR = "Open-English-WordNet/"
POS_MAP = {"n": "noun", "v": "verb", "a": "adjective", "s": "adjective", "r": "adverb"}
STOP = set("a an the and or but of to in on at by for from with without as is are was were be been being this that these those it its one something someone".split())
TOKEN_RE = re.compile(r"[a-z]{3,}")
OUT = Path("opengloss-audit")


def informative_tokens(text):
    return {t for t in TOKEN_RE.findall(norm(text)) if t not in STOP}


def overlap_score(left, right):
    a, b = informative_tokens(left), informative_tokens(right)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def load_oewn_glosses(token):
    api = HfApi(token=token)
    paths = api.list_repo_files(repo_id=PRIVATE_REPO, repo_type="dataset", revision=PRIVATE_REVISION)
    entries_files = sorted(p for p in paths if p.startswith(OEWN_DIR) and p.rsplit("/", 1)[-1].startswith("entries-") and p.endswith(".json"))
    synset_files = sorted(p for p in paths if p.startswith(OEWN_DIR) and p.rsplit("/", 1)[-1].startswith(("noun.", "verb.", "adj.", "adv.")) and p.endswith(".json"))
    if len(entries_files) != 27 or len(synset_files) < 40:
        raise RuntimeError("Unexpected pinned OEWN shard layout")
    entry_senses = defaultdict(lambda: defaultdict(set))
    for filename in entries_files:
        local = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=filename, revision=PRIVATE_REVISION, token=token)
        with open(local, encoding="utf-8") as handle:
            data = json.load(handle)
        for raw_word, pos_records in data.items():
            word = norm(raw_word.replace("_", " "))
            if not WORD_RE.fullmatch(word) or not isinstance(pos_records, dict):
                continue
            for code, record in pos_records.items():
                pos = POS_MAP.get(code)
                if pos and isinstance(record, dict):
                    for sense in record.get("sense", []):
                        if isinstance(sense, dict) and isinstance(sense.get("synset"), str):
                            entry_senses[word][pos].add(sense["synset"])
    glosses = {}
    for filename in synset_files:
        local = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=filename, revision=PRIVATE_REVISION, token=token)
        with open(local, encoding="utf-8") as handle:
            data = json.load(handle)
        for sid, record in data.items():
            if isinstance(record, dict):
                raw = record.get("definition", [])
                if isinstance(raw, str):
                    raw = [raw]
                glosses[sid] = [x for x in raw if isinstance(x, str) and x.strip()] if isinstance(raw, list) else []
    return entry_senses, glosses


def load_candidates(boku_words, family_words, oewn_scope_only=True):
    candidates = {}
    pairs_to_boku = set()
    pairs_to_family = set()
    typed_edges_to_boku = set()
    typed_edges_to_family = set()
    for shard in SHARDS:
        local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=shard, revision=REVISION, token=False)
        with open(local, encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                record = json.loads(line)
                if not isinstance(record, dict):
                    continue
                word = norm(record.get("word"))
                if not WORD_RE.fullmatch(word):
                    continue
                kind = norm(record.get("kind") or record.get("lexeme_type"))
                if kind in {"proper_noun", "abbreviation", "affix", "idiom", "phrasal_verb", "compound"}:
                    continue
                base = norm(record.get("base_form") or record.get("lemma"))
                if base and base != word:
                    continue
                for target in collect_relation_words(record, DERIVATION_KEYS):
                    pair = pair_key(word, target)
                    if pair:
                        if target in boku_words:
                            pairs_to_boku.add(pair)
                        if target in family_words:
                            pairs_to_family.add(pair)
                for edge in collect_typed_derivation_edges(record):
                    source, target, source_pos, target_pos = edge
                    if (source == word and target in boku_words) or (target == word and source in boku_words):
                        typed_edges_to_boku.add(edge)
                    if (source == word and target in family_words) or (target == word and source in family_words):
                        typed_edges_to_family.add(edge)
                pos = collect_pos(record)
                if oewn_scope_only:
                    pos &= {"noun", "verb", "adjective", "adverb"}
                definitions = collect_definitions(record)
                if not pos or not definitions:
                    continue
                item = candidates.setdefault(word, {"pos": set(), "definitions": set()})
                item["pos"].update(pos)
                item["definitions"].update(definitions)
    return {w: v for w, v in candidates.items() if w not in boku_words}, pairs_to_boku, pairs_to_family, typed_edges_to_boku, typed_edges_to_family


def main():
    token = __import__("os").environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is required for the pinned private OEWN mirror")
    boku_words, family_words, _ = load_boku()
    candidates, pairs_to_boku, pairs_to_family, typed_edges_to_boku, typed_edges_to_family = load_candidates(boku_words, family_words)
    morphynet_pairs = load_morphynet_pairs()
    shared_to_boku = pairs_to_boku & morphynet_pairs
    shared_to_family = pairs_to_family & morphynet_pairs
    morphynet_relations = load_morphynet_relations()
    morphynet_relations_reversed = {
        (target, source, target_pos, source_pos)
        for source, target, source_pos, target_pos in morphynet_relations
    }
    strict_edges_to_boku = typed_edges_to_boku & morphynet_relations
    strict_edges_to_family = typed_edges_to_family & morphynet_relations
    reverse_edges_to_boku = typed_edges_to_boku & morphynet_relations_reversed
    reverse_edges_to_family = typed_edges_to_family & morphynet_relations_reversed
    candidate_names = set(candidates)
    shared_words_to_boku = {
        left if right in boku_words else right
        for left, right in shared_to_boku
        if (left in candidate_names and right in boku_words) or (right in candidate_names and left in boku_words)
    }
    shared_words_to_family = {
        left if right in family_words else right
        for left, right in shared_to_family
        if (left in candidate_names and right in family_words) or (right in candidate_names and left in family_words)
    }
    def candidate_words_from_edges(edges, known_words):
        return {
            source if source in candidate_names else target
            for source, target, _, _ in edges
            if (source in candidate_names and target in known_words)
            or (target in candidate_names and source in known_words)
        }
    strict_words_to_boku = candidate_words_from_edges(strict_edges_to_boku, boku_words)
    strict_words_to_family = candidate_words_from_edges(strict_edges_to_family, family_words)
    reverse_words_to_boku = candidate_words_from_edges(reverse_edges_to_boku, boku_words)
    reverse_words_to_family = candidate_words_from_edges(reverse_edges_to_family, family_words)
    entries, glosses = load_oewn_glosses(token)
    counts = Counter()
    score_bands = Counter()
    pos_matches = Counter()
    for word, item in candidates.items():
        senses = entries.get(word, {})
        matched_pos = item["pos"] & set(senses)
        if not matched_pos:
            counts["candidates_without_oewn_exact_pos"] += 1
            continue
        counts["candidates_with_oewn_exact_pos"] += 1
        comparisons = []
        for pos in matched_pos:
            for sid in senses[pos]:
                for gloss in glosses.get(sid, []):
                    for definition in item["definitions"]:
                        comparisons.append(overlap_score(definition, gloss))
        best = max(comparisons, default=0.0)
        if best >= 0.25:
            score_bands["best_token_jaccard_at_least_0_25"] += 1
        elif best >= 0.10:
            score_bands["best_token_jaccard_0_10_to_0_25"] += 1
        else:
            score_bands["best_token_jaccard_below_0_10_or_no_comparable_gloss"] += 1
        counts["definition_comparison_candidates"] += 1
        if word in shared_words_to_boku:
            counts["undirected_morphynet_shared_derivation_to_boku_with_exact_oewn_pos"] += 1
            if best >= 0.25:
                counts["undirected_morphynet_shared_derivation_to_boku_with_overlap_at_least_0_25"] += 1
        if word in shared_words_to_family:
            counts["undirected_morphynet_shared_derivation_to_curated_family_with_exact_oewn_pos"] += 1
            if best >= 0.25:
                counts["undirected_morphynet_shared_derivation_to_curated_family_with_overlap_at_least_0_25"] += 1
        if word in strict_words_to_boku:
            counts["strict_directed_pos_matched_derivation_to_boku_with_exact_oewn_pos"] += 1
            if best >= 0.25:
                counts["strict_directed_pos_matched_derivation_to_boku_with_overlap_at_least_0_25"] += 1
        if word in strict_words_to_family:
            counts["strict_directed_pos_matched_derivation_to_curated_family_with_exact_oewn_pos"] += 1
            if best >= 0.25:
                counts["strict_directed_pos_matched_derivation_to_curated_family_with_overlap_at_least_0_25"] += 1
        if word in reverse_words_to_boku:
            counts["reverse_direction_pos_matched_derivation_to_boku_with_exact_oewn_pos"] += 1
            if best >= 0.25:
                counts["reverse_direction_pos_matched_derivation_to_boku_with_overlap_at_least_0_25"] += 1
        if word in reverse_words_to_family:
            counts["reverse_direction_pos_matched_derivation_to_curated_family_with_exact_oewn_pos"] += 1
            if best >= 0.25:
                counts["reverse_direction_pos_matched_derivation_to_curated_family_with_overlap_at_least_0_25"] += 1
        counts["candidate_words_with_multiple_open_gloss_definitions"] += int(len(item["definitions"]) > 1)
        counts["candidate_words_with_multiple_oewn_pos_matches"] += int(len(matched_pos) > 1)
        counts["candidate_words_with_multiple_oewn_gloss_comparisons"] += int(len(comparisons) > 1)
        if any(len(informative_tokens(d)) < 3 for d in item["definitions"]):
            counts["candidates_with_at_least_one_very_short_definition"] += 1
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "sources": {
            "opengloss": {"repository": REPO, "revision": REVISION},
            "oewn": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION, "directory": OEWN_DIR,
                     "license": "CC BY 4.0; retain OEWN and Princeton WordNet attribution"}
        },
        "candidate_headwords_with_definition_and_supported_oewn_pos": len(candidates),
        "morphynet_shared_opengloss_derivation_pairs_to_boku": len(shared_to_boku),
        "morphynet_shared_opengloss_derivation_pairs_to_curated_family": len(shared_to_family),
        "strict_typed_edges_matching_morphynet_to_boku": len(strict_edges_to_boku),
        "strict_typed_edges_matching_morphynet_to_curated_family": len(strict_edges_to_family),
        "reverse_direction_typed_edges_matching_morphynet_to_boku": len(reverse_edges_to_boku),
        "reverse_direction_typed_edges_matching_morphynet_to_curated_family": len(reverse_edges_to_family),
        "counts": dict(sorted(counts.items())),
        "best_definition_gloss_token_overlap": dict(sorted(score_bands.items())),
        "method": {
            "comparison": "For each exact headword and matching POS, compare OpenGloss definitions to linked OEWN synset glosses using Jaccard overlap of normalized informative tokens.",
            "family_evidence": "Legacy overlap is normalized and undirected. Separate strict counts require explicit OpenGloss directed derivation edges with endpoint POS matching MorphyNet exactly; reverse-direction matches are reported separately. Both are corroboration only, not approved derivational links.",
            "limitations": "Token overlap is only a weak triage heuristic. Low overlap can reflect paraphrase, sense differences, or vocabulary choice; high overlap can reflect shared wording without semantic correctness. No semantic model or human review is applied.",
            "multiple_senses": "The best score is taken across available matching-POS synset glosses and OpenGloss definitions; this may hide sense mismatch and must not be treated as sense alignment.",
            "production": "Aggregate-only research screening. No headwords, definitions, examples, or raw records are exported. No production import or family-link approval."
        }
    }
    OUT.mkdir(exist_ok=True)
    target = OUT / "opengloss-definition-quality-screen.json"
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"candidate_count": len(candidates), "counts": dict(counts),
                      "overlap_bands": dict(score_bands), "report": str(target)}, indent=2))


if __name__ == "__main__":
    main()
