#!/usr/bin/env python3
"""Cross-check compact source-only family candidates against Open English WordNet."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from rank_morphynet_candidates import load_oewn_derivation_pairs, load_oewn_pos_map, norm

OEWN_SOURCE = "Open English WordNet"
OEWN_LICENSE = "CC BY 4.0 plus underlying Princeton WordNet terms"
OEWN_URL = "https://github.com/globalwordnet/english-wordnet"
OEWN_DATASET_MIRROR = "Gwizdo/Boku-Datasets"
OEWN_DATASET_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
OEWN_UPSTREAM_RELEASE_VERSION = "not identified in pinned mirror metadata"


def values(value: str) -> set[str]:
    return {norm(x) for x in (value or "").split(";") if norm(x)}


def pos_status(candidate_pos_values: set[str], observed: set[str], in_oewn: bool) -> str:
    if not in_oewn:
        return "no_oewn_headword"
    mapping = {"N": {"n"}, "V": {"v"}, "J": {"a", "s"}, "R": {"r"}}
    expected = set().union(*(mapping.get(x, set()) for x in candidate_pos_values)) if candidate_pos_values else set()
    if not expected:
        return "not_comparable"
    if expected.issubset(observed):
        return "match"
    if expected.intersection(observed):
        return "partial_match"
    return "mismatch"


def crosscheck(template_path: Path, oewn_dir: Path, output_path: Path, summary_path: Path) -> dict:
    pos_map = load_oewn_pos_map(oewn_dir)
    derivation_pairs, relation_summary = load_oewn_derivation_pairs(oewn_dir)
    rows = []
    pos_counts = Counter()
    source_counts = Counter()
    headword_matches = 0
    direct_pair_matches = 0
    family_base_matches = 0
    direction_counts = Counter()
    unique_candidates = set()
    source_metrics: dict[str, Counter] = {}

    with template_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            candidates = values(row.get("candidate_words", ""))
            anchors = values(row.get("known_anchors", ""))
            family_bases = values(row.get("curated_family_bases", ""))
            candidate_pos = {x for x in (row.get("candidate_pos_values") or "").split(";") if x}
            observed_pos = set().union(*(pos_map.get(word, set()) for word in candidates)) if candidates else set()
            all_candidates_present = bool(candidates) and all(word in pos_map for word in candidates)
            status = pos_status(candidate_pos, observed_pos, all_candidates_present)
            pair_directions = set()
            matched_anchors = set()
            matched_bases = set()
            for candidate in candidates:
                unique_candidates.add(candidate)
                for anchor in anchors:
                    if (candidate, anchor) in derivation_pairs:
                        pair_directions.add("candidate_to_anchor")
                        matched_anchors.add(anchor)
                    if (anchor, candidate) in derivation_pairs:
                        pair_directions.add("anchor_to_candidate")
                        matched_anchors.add(anchor)
                for base in family_bases:
                    if (candidate, base) in derivation_pairs or (base, candidate) in derivation_pairs:
                        matched_bases.add(base)
            pair_match = bool(pair_directions)
            family_match = bool(matched_bases)
            if all_candidates_present:
                headword_matches += 1
            if pair_match:
                direct_pair_matches += 1
            if family_match:
                family_base_matches += 1
            direction = ";".join(sorted(pair_directions)) if pair_directions else "no_oewn_derivation_pair_match"
            direction_counts[direction] += 1
            pos_counts[status] += 1
            source_kind = row.get("source_kind", "unknown")
            source_counts[source_kind] += 1
            metrics = source_metrics.setdefault(source_kind, Counter())
            metrics["rows"] += 1
            metrics["headword_match_rows"] += int(all_candidates_present)
            metrics["direct_pair_match_rows"] += int(pair_match)
            metrics["curated_family_base_match_rows"] += int(family_match)
            metrics["pos_status:" + status] += 1
            row.update({
                "oewn_headword_match": "yes" if all_candidates_present else "no",
                "oewn_pos_values": ";".join(sorted(observed_pos)),
                "oewn_pos_status": status,
                "oewn_derivation_pair_match": "yes" if pair_match else "no",
                "oewn_derivation_pair_direction": direction,
                "oewn_matched_anchor_words": ";".join(sorted(matched_anchors)),
                "oewn_derivation_curated_family_match": "yes" if family_match else "no",
                "oewn_matched_family_bases": ";".join(sorted(matched_bases)),
                "oewn_source": OEWN_SOURCE,
                "oewn_license": OEWN_LICENSE,
                "oewn_url": OEWN_URL,
        "oewn_dataset_mirror": OEWN_DATASET_MIRROR,
        "oewn_dataset_revision": OEWN_DATASET_REVISION,
        "oewn_upstream_release_version": OEWN_UPSTREAM_RELEASE_VERSION,
            })
            rows.append(row)

    fields = list(rows[0].keys()) if rows else []
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "template_rows_checked": len(rows),
        "unique_candidate_words": len(unique_candidates),
        "rows_by_source": dict(sorted(source_counts.items())),
        "evidence_counts_by_source": {
            source: dict(sorted(metrics.items())) for source, metrics in sorted(source_metrics.items())
        },
        "oewn_headword_match_rows": headword_matches,
        "oewn_direct_pair_match_rows": direct_pair_matches,
        "oewn_curated_family_base_match_rows": family_base_matches,
        "oewn_pos_status_counts": dict(sorted(pos_counts.items())),
        "oewn_derivation_pair_direction_counts": dict(sorted(direction_counts.items())),
        "oewn_relation_inventory": relation_summary,
        "oewn_source": OEWN_SOURCE,
        "oewn_license": OEWN_LICENSE,
        "oewn_url": OEWN_URL,
        "interpretation": (
            "OEWN headword presence is lexical attestation, not proof of derivation. "
            "OEWN derivation-pair matches are separate relation evidence but still require "
            "sense, POS, direction, and synchronic morphology review. Etymology-DB and "
            "MorphyNet share Wiktionary lineage; OEWN has a distinct WordNet lineage."
        ),
        "automatic_import": False,
        "production_files_modified": False,
        "output_file": output_path.name,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--oewn-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-with-oewn.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-oewn-summary.json"))
    args = parser.parse_args()
    print(json.dumps(crosscheck(args.template, args.oewn_dir, args.output, args.summary), indent=2))


if __name__ == "__main__":
    main()
