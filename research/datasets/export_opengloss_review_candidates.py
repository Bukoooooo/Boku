#!/usr/bin/env python3
"""Export a ranked, review-only OpenGloss candidate batch.

The JSONL contains candidate headwords, synthetic definitions, POS, and explicit
morphology evidence. It is a private workflow artifact, never production data.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from huggingface_hub import hf_hub_download

try:
    from .reconcile_opengloss import (
        REPO, REVISION, SHARDS, norm, collect_definitions, collect_pos,
        collect_relation_words, DERIVATION_KEYS, pair_key, load_morphynet_pairs,
        load_morphynet_relations, collect_typed_derivation_edges, load_boku,
    )
    from .screen_opengloss_definition_quality import (
        load_candidates, load_oewn_glosses, overlap_score,
    )
except ImportError:
    from reconcile_opengloss import (
        REPO, REVISION, SHARDS, norm, collect_definitions, collect_pos,
        collect_relation_words, DERIVATION_KEYS, pair_key, load_morphynet_pairs,
        load_morphynet_relations, collect_typed_derivation_edges, load_boku,
    )
    from screen_opengloss_definition_quality import (
        load_candidates, load_oewn_glosses, overlap_score,
    )

PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
OUT = Path("opengloss-candidate-batch")
BATCH_SIZE = int(os.environ.get("BOKU_CANDIDATE_BATCH_SIZE", "5000"))


def classify_overlap(score: float) -> str:
    if score >= 0.25:
        return "higher_token_overlap_triage"
    if score >= 0.10:
        return "moderate_token_overlap_triage"
    return "weak_or_no_token_overlap"


def collect_candidate_links(candidates, pairs_to_boku, pairs_to_family,
                            typed_edges_to_boku, typed_edges_to_family,
                            morphynet_pairs, morphynet_relations):
    candidate_words = set(candidates)
    reverse_relations = {
        (target, source, target_pos, source_pos)
        for source, target, source_pos, target_pos in morphynet_relations
    }
    links = {word: [] for word in candidate_words}

    def add_link(candidate, known, relation, evidence, source=None, target=None,
                 source_pos=None, target_pos=None):
        links[candidate].append({
            "related_boku_word": known,
            "relationship": relation,
            "evidence": evidence,
            "source": source,
            "target": target,
            "source_pos": source_pos,
            "target_pos": target_pos,
        })

    # Only label undirected pairs as corroborated when the pair is also present
    # in MorphyNet. OpenGloss-only pairs remain represented by typed-edge evidence.
    shared_boku_pairs = pairs_to_boku & morphynet_pairs
    shared_family_pairs = pairs_to_family & morphynet_pairs

    for pair in shared_boku_pairs:
        left, right = pair
        candidate = left if left in candidate_words else right if right in candidate_words else None
        known = right if candidate == left else left if candidate == right else None
        if candidate and known:
            add_link(candidate, known, "derivation_candidate",
                     "OpenGloss_and_MorphyNet_undirected_pair_overlap")

    for pair in shared_family_pairs:
        left, right = pair
        candidate = left if left in candidate_words else right if right in candidate_words else None
        known = right if candidate == left else left if candidate == right else None
        if candidate and known:
            add_link(candidate, known, "curated_family_derivation_candidate",
                     "OpenGloss_and_MorphyNet_undirected_pair_overlap")

    for edge in typed_edges_to_boku:
        source, target, source_pos, target_pos = edge
        candidate = source if source in candidate_words else target if target in candidate_words else None
        known = target if candidate == source else source if candidate == target else None
        if not candidate or not known:
            continue
        if edge in morphynet_relations:
            mode = "exact_direction_and_endpoint_pos"
        elif edge in reverse_relations:
            mode = "reverse_direction_and_endpoint_pos"
        else:
            mode = "OpenGloss_typed_edge_only"
        add_link(candidate, known, "derivation_candidate", mode, source, target,
                 source_pos, target_pos)

    for edge in typed_edges_to_family:
        source, target, source_pos, target_pos = edge
        candidate = source if source in candidate_words else target if target in candidate_words else None
        known = target if candidate == source else source if candidate == target else None
        if not candidate or not known:
            continue
        if edge in morphynet_relations:
            mode = "exact_direction_and_endpoint_pos"
        elif edge in reverse_relations:
            mode = "reverse_direction_and_endpoint_pos"
        else:
            mode = "OpenGloss_typed_edge_only"
        add_link(candidate, known, "curated_family_derivation_candidate", mode,
                 source, target, source_pos, target_pos)

    for word in links:
        deduped = {}
        for link in links[word]:
            key = tuple(link.items())
            deduped[key] = link
        links[word] = list(deduped.values())
    return links


def priority(record):
    links = record["relationship_evidence"]
    exact_family = any(item["relationship"] == "curated_family_derivation_candidate"
                       and item["evidence"] == "exact_direction_and_endpoint_pos" for item in links)
    exact_boku = any(item["relationship"] == "derivation_candidate"
                     and item["evidence"] == "exact_direction_and_endpoint_pos" for item in links)
    reverse_family = any(item["relationship"] == "curated_family_derivation_candidate"
                         and item["evidence"] == "reverse_direction_and_endpoint_pos" for item in links)
    reverse_boku = any(item["relationship"] == "derivation_candidate"
                       and item["evidence"] == "reverse_direction_and_endpoint_pos" for item in links)
    has_family = any(item["relationship"] == "curated_family_derivation_candidate" for item in links)
    has_boku = any(item["relationship"] == "derivation_candidate" for item in links)
    if exact_family:
        tier = 0
    elif exact_boku:
        tier = 1
    elif reverse_family:
        tier = 2
    elif reverse_boku:
        tier = 3
    elif has_family:
        tier = 4
    elif has_boku:
        tier = 5
    elif record["oewn_exact_pos"] and record["best_definition_gloss_overlap"] >= 0.25:
        tier = 6
    elif record["oewn_exact_pos"] and record["best_definition_gloss_overlap"] >= 0.10:
        tier = 7
    elif record["oewn_exact_pos"]:
        tier = 8
    else:
        tier = 9
    return (tier, -record["best_definition_gloss_overlap"],
            -len(record["relationship_evidence"]), record["word"])


def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is required for the pinned private OEWN/MorphyNet sources.")
    if not 1 <= BATCH_SIZE <= 25000:
        raise ValueError("BOKU_CANDIDATE_BATCH_SIZE must be between 1 and 25000.")

    boku_words, family_words, _ = load_boku()
    candidates, pairs_to_boku, pairs_to_family, typed_to_boku, typed_to_family = load_candidates(
        boku_words, family_words, oewn_scope_only=False
    )
    morphynet_pairs = load_morphynet_pairs()
    morphynet_relations = load_morphynet_relations()
    links = collect_candidate_links(
        candidates, pairs_to_boku, pairs_to_family, typed_to_boku, typed_to_family,
        morphynet_pairs, morphynet_relations
    )
    entries, glosses = load_oewn_glosses(token)

    records = []
    for word, item in candidates.items():
        matched_pos = sorted(item["pos"] & set(entries.get(word, {})))
        comparisons = []
        for pos in matched_pos:
            for synset_id in entries[word][pos]:
                for gloss in glosses.get(synset_id, []):
                    for definition in item["definitions"]:
                        comparisons.append(overlap_score(definition, gloss))
        best = max(comparisons, default=0.0)
        oewn_scope_applicable = bool(item["pos"] & {"noun", "verb", "adjective", "adverb"})
        if not oewn_scope_applicable:
            definition_screen = "not_in_regular_oewn_pos_scope"
        elif not matched_pos:
            definition_screen = "no_exact_oewn_pos_match"
        else:
            definition_screen = classify_overlap(best)
        evidence = links.get(word, [])
        record = {
            "word": word,
            "definitions": sorted(item["definitions"]),
            "parts_of_speech": sorted(item["pos"]),
            "oewn_comparison_applicable": oewn_scope_applicable,
            "oewn_exact_pos": bool(matched_pos),
            "oewn_matching_parts_of_speech": matched_pos,
            "oewn_gloss_comparison_count": len(comparisons),
            "best_definition_gloss_overlap": round(best, 4),
            "definition_screen": definition_screen,
            "relationship_evidence": evidence,
            "review_status": "unreviewed_candidate_not_approved",
            "source": {
                "name": "OpenGloss v1.3",
                "repository": REPO,
                "revision": REVISION,
                "license": "CC BY 4.0",
                "author": "Michael J. Bommarito II",
            },
        }
        record["priority_tier"] = priority(record)[0]
        records.append(record)

    records.sort(key=priority)
    OUT.mkdir(exist_ok=True)
    data_path = OUT / "boku-opengloss-review-candidates.jsonl"
    selected = records[:BATCH_SIZE]
    with data_path.open("w", encoding="utf-8") as handle:
        for record in selected:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")

    tier_counts = {}
    for record in selected:
        key = str(record["priority_tier"])
        tier_counts[key] = tier_counts.get(key, 0) + 1
    manifest = {
        "status": "research_only_unreviewed_not_for_production_import",
        "generated_records": len(selected),
        "available_candidate_pool": len(records),
        "batch_size_requested": BATCH_SIZE,
        "priority_tier_counts": tier_counts,
        "definition_fields": "OpenGloss synthetic definitions; retain source attribution and review before use.",
        "relationship_fields": "Explicit OpenGloss derivation evidence with MorphyNet corroboration where available. Exact and reverse direction are separate. No link is approved.",
        "definition_screen": "Best informative-token Jaccard overlap against matching-POS OEWN glosses. Weak triage only, not semantic validation or sense alignment.",
        "sources": {
            "opengloss": {"repository": REPO, "revision": REVISION, "license": "CC BY 4.0",
                          "author": "Michael J. Bommarito II"},
            "oewn": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION,
                     "license": "CC BY 4.0; retain OEWN and Princeton WordNet attribution"},
            "morphynet": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION,
                          "file": "MorphyNet/MorphyNet/eng.derivational.v1.tsv"},
        },
        "output": data_path.name,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
