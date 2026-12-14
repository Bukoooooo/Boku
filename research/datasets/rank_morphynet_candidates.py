#!/usr/bin/env python3
"""Rank MorphyNet review candidates using Linguabase familiarity metadata as a weak signal."""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

from morphynet_family_queue import SOURCE_CITATION, SOURCE_LICENSE, SOURCE_NAME, SOURCE_URL

LINGUABASE_SOURCE = "Linguabase vocabulary core v1.1 (November 2026)"
LINGUABASE_LICENSE = "CC0 1.0 Universal"
LINGUABASE_URL = "https://huggingface.co/datasets/linguabase/linguabase"
LINGUABASE_DOI = "https://doi.org/10.5281/zenodo.20788427"
OEWN_SOURCE = "Open English WordNet mirrored headword index"
OEWN_LICENSE = "CC BY 4.0 plus underlying Princeton WordNet terms"
OEWN_URL = "https://github.com/globalwordnet/english-wordnet"


def norm(value: str | None) -> str:
    return re.sub(r"\s+", " ", (value or "").strip().casefold())


def compare_candidate_pos_to_oewn(candidate_pos_values: set[str], observed_pos: set[str], in_oewn: bool = True) -> str:
    if not in_oewn:
        return "no_oewn_headword"
    pos_alternatives = {
        "N": {"n"},
        "V": {"v"},
        "J": {"a", "s"},
        "R": {"r"},
    }
    expected_groups = [
        pos_alternatives[pos] for pos in sorted(candidate_pos_values)
        if pos in pos_alternatives
    ]
    if not expected_groups:
        return "not_comparable"
    matched_groups = sum(bool(group.intersection(observed_pos)) for group in expected_groups)
    if matched_groups == len(expected_groups):
        return "match"
    if matched_groups:
        return "partial_match"
    return "mismatch"


def rank_candidates(index_path: Path, core_metadata: dict[str, dict], oewn_pos_map: dict[str, set[str]], oewn_derivation_candidates: dict[str, dict], output_path: Path) -> dict:
    rows = []
    with index_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            word = norm(row.get("candidate_word"))
            metadata = core_metadata.get(word)
            in_core = metadata is not None
            oewn_pos = oewn_pos_map.get(word, set())
            in_oewn = word in oewn_pos_map
            derivation_detail = oewn_derivation_candidates.get(word, {})
            derivation_anchor_types = set(derivation_detail.get("anchor_types", set()))
            derivation_family_bases = set(derivation_detail.get("family_bases", set()))
            derivation_relation_count = int(derivation_detail.get("relation_count", 0))
            candidate_pos = {x for x in row.get("candidate_pos_values", "").split(";") if x}
            oewn_pos_status = compare_candidate_pos_to_oewn(candidate_pos, oewn_pos, in_oewn)
            status = row["review_status"]
            anchor_types = {x for x in row.get("anchor_statuses", "").split(";") if x}
            has_curated_family_anchor = "curated_family_anchor" in anchor_types
            if status == "manual_review_multiword":
                band, rank = "manual_multiword_review", 7
            elif status == "already_in_vocabulary_family_review" and has_curated_family_anchor:
                band, rank = "existing_word_curated_family_link", 1
            elif status == "new_vocabulary_candidate_review" and has_curated_family_anchor:
                band, rank = "new_word_curated_family_extension", 2
            elif status == "already_in_vocabulary_family_review":
                band, rank = "existing_word_vocabulary_relation_review", 3
            elif in_core:
                band, rank = "linguabase_core_discovery", 4
            elif in_oewn:
                band, rank = "oewn_attested_outside_core", 5
            else:
                band, rank = "no_oewn_headword_match", 6
            source_pos = {x for x in row.get("source_pos_values", "").split(";") if x}
            target_pos = {x for x in row.get("target_pos_values", "").split(";") if x}
            row.update({
                "linguabase_core_match": "yes" if in_core else "no",
                "oewn_derivation_pair_match": "yes" if derivation_detail else "no",
                "oewn_derivation_matched_anchor_types": ";".join(sorted(derivation_anchor_types)),
                "oewn_derivation_matched_family_bases": ";".join(sorted(derivation_family_bases)),
                "oewn_derivation_matched_anchor_words": ";".join(sorted(derivation_detail.get("anchor_words", set()))),
                "oewn_derivation_matched_relation_count": str(derivation_relation_count),
                "oewn_derivation_curated_family_match": "yes" if "curated_family_anchor" in derivation_anchor_types else "no",
                "oewn_headword_match": "yes" if in_oewn else "no",
                "oewn_pos_values": ";".join(sorted(oewn_pos)),
                "oewn_pos_status": oewn_pos_status,
                "oewn_source": OEWN_SOURCE,
                "oewn_license": OEWN_LICENSE,
                "oewn_url": OEWN_URL,
                "linguabase_familiarity_score": str(metadata.get("familiarity_score", "")) if metadata else "",
                "linguabase_familiarity_rank": str(metadata.get("familiarity_rank", "")) if metadata else "",
                "linguabase_is_mwe": str(metadata.get("is_mwe", "")) if metadata else "",
                "linguabase_n_words": str(metadata.get("n_words", "")) if metadata else "",
                "priority_band": band,
                "priority_rank": str(rank),
                "possible_pos_change": "yes" if source_pos != target_pos else "no",
                "linguabase_source": LINGUABASE_SOURCE,
                "linguabase_license": LINGUABASE_LICENSE,
                "linguabase_url": LINGUABASE_URL,
                "linguabase_doi": LINGUABASE_DOI,
            })
            rows.append(row)

    def sort_key(row):
        band = int(row["priority_rank"])
        if band == 4:
            familiarity_rank = row.get("linguabase_familiarity_rank", "")
            try:
                familiar_order = int(float(familiarity_rank))
            except (TypeError, ValueError):
                familiar_order = 2**63 - 1
            oewn_order = 0 if row.get("oewn_headword_match") == "yes" else 1
            return (band, familiar_order, oewn_order, -int(row["relation_count"]), norm(row["candidate_word"]))
        return (band, 0, -int(row["relation_count"]), norm(row["candidate_word"]))

    rows.sort(key=sort_key)
    fields = list(rows[0].keys()) if rows else [
        "candidate_word", "review_status", "relation_count", "priority_band",
        "priority_rank", "linguabase_core_match", "linguabase_familiarity_score",
        "linguabase_familiarity_rank", "linguabase_is_mwe", "linguabase_n_words",
        "possible_pos_change", "linguabase_source", "linguabase_license",
        "linguabase_url", "linguabase_doi",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    bands = Counter(row["priority_band"] for row in rows)
    core_matches = sum(row["linguabase_core_match"] == "yes" for row in rows)
    oewn_matches = sum(row["oewn_headword_match"] == "yes" for row in rows)
    oewn_by_band = Counter(row["priority_band"] for row in rows if row["oewn_headword_match"] == "yes")
    oewn_derivation_matches = sum(row["oewn_derivation_pair_match"] == "yes" for row in rows)
    derivation_matches_by_band = Counter(row["priority_band"] for row in rows if row["oewn_derivation_pair_match"] == "yes")
    curated_derivation_matches = sum(row["oewn_derivation_curated_family_match"] == "yes" for row in rows)
    curated_derivation_matches_by_band = Counter(row["priority_band"] for row in rows if row["oewn_derivation_curated_family_match"] == "yes")
    return {
        "unique_candidates_ranked": len(rows),
        "linguabase_core_matches": core_matches,
        "linguabase_core_match_pct": round(100 * core_matches / len(rows), 2) if rows else 0,
        "oewn_headword_matches": oewn_matches,
        "oewn_headword_match_pct": round(100 * oewn_matches / len(rows), 2) if rows else 0,
        "oewn_pos_status_counts": dict(sorted(Counter(row["oewn_pos_status"] for row in rows).items())),
        "oewn_derivation_candidate_matches": oewn_derivation_matches,
        "oewn_derivation_candidate_matches_by_priority_band": dict(sorted(derivation_matches_by_band.items())),
        "oewn_derivation_curated_family_candidate_matches": curated_derivation_matches,
        "oewn_derivation_curated_family_matches_by_priority_band": dict(sorted(curated_derivation_matches_by_band.items())),
        "oewn_matches_by_priority_band": dict(sorted(oewn_by_band.items())),
        "priority_band_counts": dict(sorted(bands.items())),
        "priority_policy": {
            "1": "Existing Boku word directly linked to a curated family anchor.",
            "2": "New single-word candidate directly linked to a curated family anchor.",
            "3": "Existing Boku word linked only to a vocabulary-only anchor; family root/group needs review.",
            "4": "New single-word candidate found in Linguabase core; sort by publisher familiarity rank, then Open English WordNet headword match.",
            "5": "New single-word candidate outside core but present as an Open English WordNet headword.",
            "6": "New single-word candidate outside core with no Open English WordNet headword match.",
            "7": "Multiword candidate requiring manual review.",
        },
        "warning": (
            "Linguabase familiarity score/rank is a weak publisher-provided signal, not "
            "a correctness, frequency, CEFR, or derivational-validity label. Open English "
            "WordNet headword presence is lexical attestation only, not proof of derivation "
            "or sense match. Relation counts are within-source evidence counts, not "
            "independent corroboration."
        ),
        "automatic_import": False,
        "production_files_modified": False,
        "linguabase_source": LINGUABASE_SOURCE,
        "linguabase_license": LINGUABASE_LICENSE,
        "linguabase_url": LINGUABASE_URL,
        "linguabase_doi": LINGUABASE_DOI,
        "oewn_source": OEWN_SOURCE,
        "oewn_license": OEWN_LICENSE,
        "oewn_url": OEWN_URL,
    }


def load_oewn_pos_map(directory: Path) -> dict[str, set[str]]:
    pos_map: dict[str, set[str]] = {}
    files = sorted(directory.glob("entries-*.json"))
    if not files:
        raise SystemExit(f"No Open English WordNet entries-*.json files found in {directory}")
    valid_pos = {"n", "v", "a", "s", "r"}
    for path in files:
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            continue
        for lemma, buckets in data.items():
            word = norm(lemma)
            if not word or not isinstance(buckets, dict):
                continue
            for pos in buckets:
                pos_key = str(pos).casefold()
                if pos_key in valid_pos:
                    pos_map.setdefault(word, set()).add(pos_key)
    return pos_map


def load_oewn_words(directory: Path) -> set[str]:
    return set(load_oewn_pos_map(directory))


def load_oewn_derivation_pairs(directory: Path) -> tuple[set[tuple[str, str]], dict]:
    pairs = set()
    counts = Counter()
    for path in sorted(directory.glob("entries-*.json")):
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            continue
        for lemma, buckets in data.items():
            source_word = norm(lemma.replace("_", " "))
            if not source_word or not isinstance(buckets, dict):
                continue
            for pos, entry in buckets.items():
                if not isinstance(entry, dict):
                    continue
                for sense in entry.get("sense", []):
                    if not isinstance(sense, dict):
                        continue
                    targets = sense.get("derivation", []) or []
                    if not isinstance(targets, list):
                        counts["non_list_derivation_fields"] += 1
                        continue
                    for target in targets:
                        counts["derivation_targets_seen"] += 1
                        if isinstance(target, str):
                            target_lemma = target.split("%", 1)[0].replace("_", " ")
                        elif isinstance(target, dict):
                            target_lemma = (
                                target.get("lemma") or target.get("target_lemma") or target.get("target") or ""
                            )
                        else:
                            counts["unparsed_derivation_targets"] += 1
                            continue
                        target_word = norm(str(target_lemma))
                        if not target_word:
                            counts["unparsed_derivation_targets"] += 1
                            continue
                        pairs.add((source_word, target_word))
                        counts["parsed_directed_pairs"] += 1
    counts["unique_directed_pairs"] = len(pairs)
    return pairs, dict(sorted(counts.items()))


def crosscheck_morphynet_relations(
    queue_path: Path, derivation_pairs: set[tuple[str, str]], output_path: Path
) -> dict:
    rows = []
    matched_candidates = set()
    counts = Counter()
    with queue_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            source = norm(row.get("source_word", "").replace("_", " "))
            target = norm(row.get("target_word", "").replace("_", " "))
            pair = (source, target)
            reverse = (target, source)
            if pair in derivation_pairs:
                match = "same_direction"
            elif reverse in derivation_pairs:
                match = "reverse_direction"
            else:
                match = "no_oewn_derivation_match"
            row["oewn_derivation_pair_match"] = match
            rows.append(row)
            counts["relation_rows"] += 1
            counts[match] += 1
            if match != "no_oewn_derivation_match":
                matched_candidates.add(norm(row.get("candidate_word", "")))
    if rows:
        fields = list(rows[0].keys())
    else:
        fields = ["source_word", "target_word", "candidate_word", "oewn_derivation_pair_match"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return {
        "unique_candidate_words_with_oewn_derivation_match": len(matched_candidates),
        "matched_relation_rows": counts["same_direction"] + counts["reverse_direction"],
        "relation_match_counts": {
            "same_direction": counts["same_direction"],
            "reverse_direction": counts["reverse_direction"],
            "no_oewn_derivation_match": counts["no_oewn_derivation_match"],
        },
        "crosscheck_rows": counts["relation_rows"],
        "warning": "OEWN derivation links are corroborating lexical-relation evidence only; they do not automatically validate the MorphyNet edge or learner-facing family.",
    }



def build_family_group_index_from_relations(
    queue_path: Path,
    oewn_pos_map: dict[str, set[str]],
    derivation_pairs: set[tuple[str, str]],
    output_path: Path,
) -> dict:
    """Build family-specific rows directly from relation edges, avoiding cross-family evidence mixing."""
    grouped = {}
    with queue_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            candidate = norm(row.get("candidate_word", ""))
            if not candidate:
                continue
            source = norm(row.get("source_word", "").replace("_", " "))
            target = norm(row.get("target_word", "").replace("_", " "))
            pair_match = (source, target) in derivation_pairs or (target, source) in derivation_pairs
            for base in (x for x in row.get("anchor_family_bases", "").split(";") if x):
                key = (base.casefold(), candidate)
                item = grouped.setdefault(key, {
                    "family_base": base,
                    "candidate_word": row.get("candidate_word", ""),
                    "review_status": row.get("review_status", ""),
                    "source_pos": set(),
                    "target_pos": set(),
                    "candidate_pos": set(),
                    "oewn_matched_candidate_pos": set(),
                    "affix_types": set(),
                    "morphemes": set(),
                    "relation_directions": set(),
                    "anchor_statuses": set(),
                    "anchor_words": set(),
                    "source_words": set(),
                    "target_words": set(),
                    "morphology_flags": set(),
                    "morphology_notes": set(),
                    "relation_evidence": [],
                    "relation_count": 0,
                    "oewn_derivation_match_relation_count": 0,
                    "oewn_matched_anchor_words": set(),
                })
                item["source_pos"].update(x for x in row.get("source_pos", "").split(";") if x)
                item["target_pos"].update(x for x in row.get("target_pos", "").split(";") if x)
                if row.get("candidate_pos"):
                    item["candidate_pos"].add(row["candidate_pos"])
                    if pair_match:
                        item["oewn_matched_candidate_pos"].add(row["candidate_pos"])
                if row.get("affix_type"):
                    item["affix_types"].add(row["affix_type"])
                if row.get("morpheme"):
                    item["morphemes"].add(row["morpheme"])
                if row.get("relation_direction"):
                    item["relation_directions"].add(row["relation_direction"])
                if row.get("anchor_status"):
                    item["anchor_statuses"].add(row["anchor_status"])
                if row.get("known_anchor"):
                    item["anchor_words"].add(row["known_anchor"])
                    if pair_match:
                        item["oewn_matched_anchor_words"].add(row["known_anchor"])
                if row.get("source_word"):
                    item["source_words"].add(row["source_word"])
                if row.get("target_word"):
                    item["target_words"].add(row["target_word"])
                if row.get("morphology_review_flag"):
                    item["morphology_flags"].add(row["morphology_review_flag"])
                if row.get("morphology_review_note"):
                    item["morphology_notes"].add(row["morphology_review_note"])
                item["relation_count"] += 1
                if pair_match:
                    item["oewn_derivation_match_relation_count"] += 1
                item["relation_evidence"].append({
                    "source_word": row.get("source_word", ""),
                    "target_word": row.get("target_word", ""),
                    "source_pos": row.get("source_pos", ""),
                    "target_pos": row.get("target_pos", ""),
                    "candidate_pos": row.get("candidate_pos", ""),
                    "morpheme": row.get("morpheme", ""),
                    "affix_type": row.get("affix_type", ""),
                    "relation_direction": row.get("relation_direction", ""),
                    "known_anchor": row.get("known_anchor", ""),
                    "oewn_derivation_pair_match": "yes" if pair_match else "no",
                })

    rows = []
    group_counts = {}
    for (_, candidate), item in grouped.items():
        oewn_pos = oewn_pos_map.get(candidate, set())
        pos_status = compare_candidate_pos_to_oewn(
            item["candidate_pos"], oewn_pos, candidate in oewn_pos_map
        )
        matched_pos_status = compare_candidate_pos_to_oewn(
            item["oewn_matched_candidate_pos"], oewn_pos, candidate in oewn_pos_map
        ) if item["oewn_matched_candidate_pos"] else "no_matched_relation_pos"
        morphology_flags = item["morphology_flags"] or {"unknown_morphology_status"}
        base = item["family_base"]
        status_counts = group_counts.setdefault(base, Counter())
        status_counts[item["review_status"]] += 1
        rows.append({
            "family_base": base,
            "candidate_word": item["candidate_word"],
            "review_status": item["review_status"],
            "relation_count": str(item["relation_count"]),
            "known_anchor_count": str(len(item["anchor_words"])),
            "known_anchor_words": ";".join(sorted(item["anchor_words"])),
            "source_words": ";".join(sorted(item["source_words"])),
            "target_words": ";".join(sorted(item["target_words"])),
            "source_pos_values": ";".join(sorted(item["source_pos"])),
            "target_pos_values": ";".join(sorted(item["target_pos"])),
            "candidate_pos_values": ";".join(sorted(item["candidate_pos"])),
            "affix_types": ";".join(sorted(item["affix_types"])),
            "morphemes": ";".join(sorted(item["morphemes"])),
            "relation_directions": ";".join(sorted(item["relation_directions"])),
            "anchor_statuses": ";".join(sorted(item["anchor_statuses"])),
            "morphology_review_flags": ";".join(sorted(morphology_flags)),
            "morphology_review_notes": " | ".join(sorted(x for x in item["morphology_notes"] if x)),
            "oewn_headword_match": "yes" if candidate in oewn_pos_map else "no",
            "oewn_pos_values": ";".join(sorted(oewn_pos)),
            "oewn_pos_status": pos_status,
            "oewn_derivation_matched_pos_values": ";".join(sorted(item["oewn_matched_candidate_pos"])),
            "oewn_derivation_matched_pos_status": matched_pos_status,
            "oewn_derivation_curated_family_match": "yes" if item["oewn_derivation_match_relation_count"] else "no",
            "oewn_derivation_matched_family_bases": base if item["oewn_derivation_match_relation_count"] else "",
            "oewn_derivation_matched_anchor_words": ";".join(sorted(item["oewn_matched_anchor_words"])),
            "oewn_derivation_match_relation_count": str(item["oewn_derivation_match_relation_count"]),
            "morphynet_relation_evidence": json.dumps(item["relation_evidence"], ensure_ascii=False),
            "source_name": SOURCE_NAME,
            "source_license": SOURCE_LICENSE,
            "source_url": SOURCE_URL,
            "source_citation": SOURCE_CITATION,
        })
    rows.sort(key=lambda row: (
        row["family_base"].casefold(),
        0 if row["review_status"] == "already_in_vocabulary_family_review" else 1,
        norm(row["candidate_word"]),
    ))
    fields = list(rows[0].keys()) if rows else [
        "family_base", "candidate_word", "review_status", "relation_count",
        "known_anchor_count", "known_anchor_words", "source_words", "target_words",
        "source_pos_values", "target_pos_values", "candidate_pos_values",
        "affix_types", "morphemes", "relation_directions", "anchor_statuses",
        "morphology_review_flags", "morphology_review_notes", "oewn_headword_match",
        "oewn_pos_values", "oewn_pos_status", "oewn_derivation_curated_family_match",
        "oewn_derivation_matched_family_bases", "oewn_derivation_matched_anchor_words",
        "oewn_derivation_match_relation_count", "morphynet_relation_evidence",
        "source_name", "source_license", "source_url", "source_citation",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return {
        "family_group_count": len(group_counts),
        "candidate_family_memberships": len(rows),
        "candidate_memberships_by_family": {
            base: dict(sorted(counts.items()))
            for base, counts in sorted(group_counts.items())
        },
        "direct_oewn_derivation_matches": sum(
            row["oewn_derivation_curated_family_match"] == "yes" for row in rows
        ),
        "strict_pos_matches": sum(row["oewn_pos_status"] == "match" for row in rows),
        "strict_shortlist_eligible": sum(
            row["oewn_derivation_curated_family_match"] == "yes"
            and row["oewn_pos_status"] == "match"
            and row["oewn_derivation_matched_pos_status"] == "match"
            and row["morphology_review_flags"] == "no_common_inflection_pattern_flag"
            for row in rows
        ),
        "morphology_flags_by_family_membership": dict(sorted(Counter(
            flag for row in rows for flag in row["morphology_review_flags"].split(";") if flag
        ).items())),
        "evidence_scope": "All relation evidence and POS/morphology signals are restricted to the exact candidate/family-base pair.",
    }



def inspect_oewn_schema(directory: Path) -> dict:
    """Summarize JSON structure without exposing raw lexical entries in logs."""
    top_level_types = Counter()
    nested_key_counts = Counter()
    pos_key_counts = Counter()
    sampled_entries = 0

    def walk(value, depth=0):
        if depth > 6:
            return
        if isinstance(value, dict):
            for key, child in value.items():
                nested_key_counts[str(key)] += 1
                if str(key).casefold() in {"pos", "partofspeech", "poskey", "part_of_speech"}:
                    pos_key_counts[str(key)] += 1
                walk(child, depth + 1)
        elif isinstance(value, list):
            for child in value[:8]:
                walk(child, depth + 1)

    for path in sorted(directory.glob("entries-*.json")):
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        top_level_types[type(data).__name__] += 1
        if isinstance(data, dict):
            for _, value in list(data.items())[:100]:
                sampled_entries += 1
                walk(value)
    return {
        "files_inspected": sum(top_level_types.values()),
        "top_level_container_types": dict(sorted(top_level_types.items())),
        "sampled_lexical_entries": sampled_entries,
        "common_nested_keys": dict(nested_key_counts.most_common(30)),
        "possible_pos_field_names": dict(sorted(pos_key_counts.items())),
        "raw_lexical_values_emitted": False,
    }




def _matched_candidate_details(queue_path: Path, derivation_pairs: set[tuple[str, str]]) -> dict[str, dict]:
    details = {}
    with queue_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            source = norm(row.get("source_word", "").replace("_", " "))
            target = norm(row.get("target_word", "").replace("_", " "))
            if (source, target) not in derivation_pairs and (target, source) not in derivation_pairs:
                continue
            candidate = norm(row.get("candidate_word", ""))
            if not candidate:
                continue
            item = details.setdefault(candidate, {
                "anchor_types": set(),
                "family_bases": set(),
                "anchor_words": set(),
                "relation_count": 0,
            })
            item["anchor_types"].add(row.get("anchor_status", ""))
            item["family_bases"].update(
                base for base in row.get("anchor_family_bases", "").split(";") if base
            )
            if row.get("known_anchor"):
                item["anchor_words"].add(row["known_anchor"])
            item["relation_count"] += 1
    return details


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", type=Path, default=Path("dataset-audit/morphynet-unique-candidate-index.csv"))
    parser.add_argument("--core-parquet", type=Path, required=True)
    parser.add_argument("--oewn-dir", type=Path, required=True)
    parser.add_argument("--relation-queue", type=Path, default=Path("dataset-audit/morphynet-family-review-queue.csv"))
    parser.add_argument("--derivation-crosscheck", type=Path, default=Path("dataset-audit/morphynet-oewn-derivation-crosscheck.csv"))
    parser.add_argument("--family-group-index", type=Path, default=Path("dataset-audit/morphynet-curated-family-review-index.csv"))
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/morphynet-prioritized-candidates.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/morphynet-priority-summary.json"))
    args = parser.parse_args()
    import pyarrow.parquet as pq
    table = pq.read_table(
        args.core_parquet,
        columns=["word", "familiarity_score", "familiarity_rank", "is_mwe", "n_words"],
    )
    core_metadata = {}
    for word, score, rank, is_mwe, n_words in zip(
        table.column("word").to_pylist(),
        table.column("familiarity_score").to_pylist(),
        table.column("familiarity_rank").to_pylist(),
        table.column("is_mwe").to_pylist(),
        table.column("n_words").to_pylist(),
    ):
        key = norm(word)
        if key:
            core_metadata[key] = {
                "familiarity_score": score,
                "familiarity_rank": rank,
                "is_mwe": is_mwe,
                "n_words": n_words,
            }
    oewn_pos_map = load_oewn_pos_map(args.oewn_dir)
    derivation_pairs, derivation_source_counts = load_oewn_derivation_pairs(args.oewn_dir)
    derivation_crosscheck = crosscheck_morphynet_relations(
        args.relation_queue, derivation_pairs, args.derivation_crosscheck
    )
    summary = rank_candidates(
        args.index, core_metadata, oewn_pos_map,
        _matched_candidate_details(args.relation_queue, derivation_pairs),
        args.output,
    )
    family_group_summary = build_family_group_index_from_relations(
        args.relation_queue, oewn_pos_map, derivation_pairs, args.family_group_index
    )
    summary["curated_family_group_index"] = family_group_summary
    queue_summary_path = args.relation_queue.with_name("morphynet-family-review-summary.json")
    if queue_summary_path.exists():
        queue_summary = json.loads(queue_summary_path.read_text(encoding="utf-8"))
        queue_summary["curated_family_group_index"] = family_group_summary
        queue_summary_path.write_text(
            json.dumps(queue_summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    summary["oewn_derivation_source_counts"] = derivation_source_counts
    summary["oewn_derivation_crosscheck"] = derivation_crosscheck
    summary["linguabase_core_unique_words"] = len(core_metadata)
    summary["oewn_unique_headwords"] = len(oewn_pos_map)
    summary["oewn_schema_inspection"] = inspect_oewn_schema(args.oewn_dir)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "summary": str(args.summary), **summary}, indent=2))


if __name__ == "__main__":
    main()
