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


def definition_quality_flags(definitions):
    """Flag obvious source-text defects without deleting or rewriting definitions."""
    import re

    placeholder = re.compile(
        r"^(?:n/?a|not applicable|unknown|tbd|to be determined|placeholder|"
        r"no definition available|definition unavailable)[.! ]*$",
        re.IGNORECASE,
    )
    placeholder_phrase = re.compile(
        r"\b(?:generic )?placeholder(?: (?:name|term|text|definition))?\b",
        re.IGNORECASE,
    )
    pos_disclaimer = re.compile(
        r"\b(?:this|the) (?:word|term|entry) (?:is|functions? as|can be) not\b|"
        r"\bpart[s]? of speech\b|\bnot a (?:noun|verb|adjective|adverb)\b",
        re.IGNORECASE,
    )
    etymology_lead = re.compile(
        r"^(?:etymology\s*:|from (?:the )?(?:old|middle|early|late) "
        r"[a-z]+|derived from |borrowed from |formed from )",
        re.IGNORECASE,
    )

    flagged = []
    per_definition = []
    for definition in sorted(set(definitions)):
        reasons = []
        if placeholder.fullmatch(definition.strip()):
            reasons.append("placeholder_or_missing_definition")
        if placeholder_phrase.search(definition):
            reasons.append("placeholder_phrase_in_definition")
        if pos_disclaimer.search(definition):
            reasons.append("part_of_speech_disclaimer_text")
        if etymology_lead.search(definition.strip()):
            reasons.append("etymology_led_definition_review")
        per_definition.append({"definition": definition, "flags": reasons})
        if reasons:
            flagged.append(definition)

    flags = set()
    for item in per_definition:
        flags.update(item["flags"])
    if flagged and len(flagged) < len(per_definition):
        flags.add("mixed_flagged_and_unflagged_definitions")
    if per_definition and len(flagged) == len(per_definition):
        flags.add("all_definitions_flagged")
    return {
        "status": "flagged_for_definition_review" if flags else "no_obvious_text_pattern_flag",
        "flags": sorted(flags),
        "flagged_definition_count": len(flagged),
        "definition_count": len(per_definition),
        "per_definition": per_definition,
    }



def lexical_quality_flags(word, parts_of_speech):
    """Flag potentially abbreviated headwords and unusually broad POS sets for review."""
    flags = []
    if len(word) <= 3:
        flags.append("short_headword_review")
    if len(set(parts_of_speech)) >= 6:
        flags.append("unusually_broad_pos_set_review")
    return {
        "status": "flagged_for_lexical_review" if flags else "no_obvious_lexical_pattern_flag",
        "flags": flags,
    }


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



def partition_relationship_evidence(links):
    """Expose four direction/type buckets while retaining every original evidence row."""
    buckets = {
        "exact_direction_boku_vocabulary": [],
        "reverse_direction_boku_vocabulary": [],
        "exact_direction_curated_family": [],
        "reverse_direction_curated_family": [],
        "undirected_or_opengloss_only": [],
    }
    for link in links:
        relationship = link.get("relationship")
        evidence = link.get("evidence")
        if relationship == "derivation_candidate" and evidence == "exact_direction_and_endpoint_pos":
            key = "exact_direction_boku_vocabulary"
        elif relationship == "derivation_candidate" and evidence == "reverse_direction_and_endpoint_pos":
            key = "reverse_direction_boku_vocabulary"
        elif relationship == "curated_family_derivation_candidate" and evidence == "exact_direction_and_endpoint_pos":
            key = "exact_direction_curated_family"
        elif relationship == "curated_family_derivation_candidate" and evidence == "reverse_direction_and_endpoint_pos":
            key = "reverse_direction_curated_family"
        else:
            key = "undirected_or_opengloss_only"
        buckets[key].append(link)
    return buckets


def partition_candidates_by_relationship_evidence(records):
    """Keep evidence-backed candidates separate from standalone headwords."""
    linked = [record for record in records if record.get("relationship_evidence")]
    standalone = [record for record in records if not record.get("relationship_evidence")]
    return linked, standalone


def assess_relationship_evidence(links):
    """Summarize the strongest evidence per candidate without hiding weaker signals."""
    evidence_types = {item.get("evidence") for item in links}
    strict = bool(evidence_types & {
        "exact_direction_and_endpoint_pos",
        "reverse_direction_and_endpoint_pos",
    })
    undirected = "OpenGloss_and_MorphyNet_undirected_pair_overlap" in evidence_types
    opengloss_only = "OpenGloss_typed_edge_only" in evidence_types
    if strict:
        strength = "morphynet_direction_and_endpoint_pos_match"
        interpretation = (
            "At least one typed relation matches MorphyNet direction and endpoint POS. "
            "Exact and reverse directions remain distinct in relationship_evidence."
        )
    elif undirected:
        strength = "morphynet_undirected_pair_overlap_only"
        interpretation = (
            "The lexical pair occurs in both sources, but this evidence does not establish "
            "direction or endpoint POS."
        )
    elif opengloss_only:
        strength = "opengloss_typed_edge_only"
        interpretation = (
            "Typed relationship evidence is present in OpenGloss only; no matching MorphyNet "
            "pair or typed relation was found."
        )
    else:
        strength = "no_relationship_evidence"
        interpretation = "No relationship evidence to existing Boku vocabulary or curated family words."
    return {
        "strength": strength,
        "has_direction_and_endpoint_pos_morphynet_match": strict,
        "has_undirected_morphynet_pair_overlap": undirected,
        "has_opengloss_typed_edge_only": opengloss_only,
        "interpretation": interpretation,
    }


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
        definition_quality = definition_quality_flags(item["definitions"])
        lexical_quality = lexical_quality_flags(word, item["pos"])
        record = {
            "word": word,
            "definitions": sorted(item["definitions"]),
            "definition_quality": definition_quality,
            "lexical_quality": lexical_quality,
            "parts_of_speech": sorted(item["pos"]),
            "oewn_comparison_applicable": oewn_scope_applicable,
            "oewn_exact_pos": bool(matched_pos),
            "oewn_matching_parts_of_speech": matched_pos,
            "oewn_gloss_comparison_count": len(comparisons),
            "best_definition_gloss_overlap": round(best, 4),
            "definition_screen": definition_screen,
            "relationship_evidence": evidence,
            "relationship_evidence_by_direction": partition_relationship_evidence(evidence),
            "relationship_evidence_assessment": assess_relationship_evidence(evidence),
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
    linked_records, standalone_records = partition_candidates_by_relationship_evidence(records)
    selected = linked_records[:BATCH_SIZE]
    standalone_selected = standalone_records[:max(0, BATCH_SIZE - len(selected))]

    OUT.mkdir(exist_ok=True)
    data_path = OUT / "boku-opengloss-review-candidates.jsonl"
    with data_path.open("w", encoding="utf-8") as handle:
        for record in selected:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")

    standalone_path = OUT / "boku-opengloss-standalone-candidates.jsonl"
    with standalone_path.open("w", encoding="utf-8") as handle:
        for record in standalone_selected:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")

    tier_counts = {}
    definition_flag_counts = {}
    flagged_definition_records = 0
    lexical_flag_counts = {}
    flagged_lexical_records = 0
    for record in selected:
        key = str(record["priority_tier"])
        tier_counts[key] = tier_counts.get(key, 0) + 1
        quality = record["definition_quality"]
        if quality["flags"]:
            flagged_definition_records += 1
        for flag in quality["flags"]:
            definition_flag_counts[flag] = definition_flag_counts.get(flag, 0) + 1
        lexical = record["lexical_quality"]
        if lexical["flags"]:
            flagged_lexical_records += 1
        for flag in lexical["flags"]:
            lexical_flag_counts[flag] = lexical_flag_counts.get(flag, 0) + 1
    standalone_definition_flag_counts = {}
    standalone_flagged_definition_records = 0
    standalone_lexical_flag_counts = {}
    standalone_flagged_lexical_records = 0
    for record in standalone_selected:
        quality = record["definition_quality"]
        if quality["flags"]:
            standalone_flagged_definition_records += 1
        for flag in quality["flags"]:
            standalone_definition_flag_counts[flag] = standalone_definition_flag_counts.get(flag, 0) + 1
        lexical = record["lexical_quality"]
        if lexical["flags"]:
            standalone_flagged_lexical_records += 1
        for flag in lexical["flags"]:
            standalone_lexical_flag_counts[flag] = standalone_lexical_flag_counts.get(flag, 0) + 1

    evidence_strength_counts = {}
    for record in selected:
        strength = record["relationship_evidence_assessment"]["strength"]
        evidence_strength_counts[strength] = evidence_strength_counts.get(strength, 0) + 1

    manifest = {
        "status": "research_only_unreviewed_not_for_production_import",
        "generated_records": len(selected),
        "available_candidate_pool": len(records),
        "available_relationship_evidence_pool": len(linked_records),
        "available_standalone_pool_without_relationship_evidence": len(standalone_records),
        "batch_size_requested": BATCH_SIZE,
        "standalone_records_exported_separately": len(standalone_selected),
        "priority_tier_counts": tier_counts,
        "relationship_evidence_strength_counts": evidence_strength_counts,
        "relationship_evidence_strength_method": (
            "One mutually exclusive strongest-evidence class per candidate: "
            "direction plus endpoint-POS MorphyNet match; else undirected OpenGloss/MorphyNet "
            "pair overlap; else OpenGloss typed edge only. Full per-edge evidence and exact/"
            "reverse direction are preserved in each record."
        ),
        "candidate_files": {
            "relationship_evidence_required": data_path.name,
            "standalone_no_relationship_evidence": standalone_path.name,
        },
        "lexical_quality_screen": {
            "records_with_any_lexical_pattern_flag": flagged_lexical_records,
            "flag_counts_record_level": lexical_flag_counts,
            "method": "Conservative review flags only. Short headwords and unusually broad POS sets are retained, not automatically excluded.",
        },
        "definition_quality_screen": {
            "relationship_evidence_batch_records_with_any_text_pattern_flag": flagged_definition_records,
            "relationship_evidence_batch_flag_counts_record_level": definition_flag_counts,
            "standalone_batch_records_with_any_text_pattern_flag": standalone_flagged_definition_records,
            "standalone_batch_flag_counts_record_level": standalone_definition_flag_counts,
            "method": "Conservative pattern flags only. Original definitions are preserved. No flag means only that none of these obvious text patterns matched, not that a definition is correct.",
        },
        "standalone_lexical_quality_screen": {
            "records_with_any_lexical_pattern_flag": standalone_flagged_lexical_records,
            "flag_counts_record_level": standalone_lexical_flag_counts,
            "method": "Standalone candidates have no extracted relationship evidence to current Boku vocabulary or curated family words; kept in a separate file and never represented as family-linked.",
        },
        "definition_fields": "OpenGloss synthetic definitions; retain source attribution and review before use. Each record includes non-destructive definition_quality flags.",
        "relationship_fields": "The primary candidate file contains only records with explicit relationship evidence to an existing Boku vocabulary word or curated family word. Exact and reverse direction are separate. No link is approved. Records with no relationship evidence are isolated in the separate standalone file.",
        "definition_screen": "Best informative-token Jaccard overlap against matching-POS OEWN glosses. Weak triage only, not semantic validation or sense alignment.",
        "sources": {
            "opengloss": {"repository": REPO, "revision": REVISION, "license": "CC BY 4.0",
                          "author": "Michael J. Bommarito II"},
            "oewn": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION,
                     "license": "CC BY 4.0; retain OEWN and Princeton WordNet attribution"},
            "morphynet": {
                "repository": PRIVATE_REPO,
                "revision": PRIVATE_REVISION,
                "file": "MorphyNet/MorphyNet/eng.derivational.v1.tsv",
                "upstream_repository": "https://github.com/kbatsuren/MorphyNet",
                "license": "CC BY-SA 3.0",
                "attribution": "Batsuren et al., MorphyNet: a large multilingual database of derivational and inflectional morphology, SIGMORPHON 2021.",
                "paper": "https://aclanthology.org/2021.sigmorphon-1.5/",
            },
        },
        "output": data_path.name,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
