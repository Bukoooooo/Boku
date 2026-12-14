#!/usr/bin/env python3
"""Create deduplicated, review-only priority queues for source-only Boku pairs."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from morphynet_family_queue import norm


def pair_key(left: str, right: str) -> tuple[str, str] | None:
    a, b = norm(left), norm(right)
    if not a or not b or a == b:
        return None
    return tuple(sorted((a, b)))


def split_values(value: str) -> set[str]:
    return {x.strip() for x in (value or "").split(";") if x.strip()}


def aggregate_queue(
    input_path: Path,
    output_path: Path,
    source_kind: str,
    status_field: str,
    desired_status: str,
) -> dict:
    grouped: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    with input_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get(status_field) != desired_status:
                continue
            candidate = row.get("candidate_term") if source_kind == "etymology_db" else row.get("candidate_word")
            anchor = row.get("known_anchor", "")
            key = pair_key(candidate or "", anchor)
            if key:
                grouped[key].append(row)

    output_rows = []
    anchor_counts = Counter()
    band_counts = Counter()
    for key, rows in grouped.items():
        candidates = set()
        anchors = set()
        anchor_statuses = set()
        family_bases = set()
        relation_types = set()
        source_pos = set()
        target_pos = set()
        candidate_pos = set()
        affix_types = set()
        morphemes = set()
        directions = set()
        morphology_flags = set()
        morphology_notes = set()
        source_licenses = set()
        source_urls = set()
        source_citations = set()
        source_ids = set()
        candidate_shapes = set()
        review_statuses = set()
        for row in rows:
            candidate = row.get("candidate_term") if source_kind == "etymology_db" else row.get("candidate_word")
            if candidate:
                candidates.add(candidate)
            if row.get("known_anchor"):
                anchors.add(row["known_anchor"])
            anchor_statuses.update(split_values(row.get("anchor_status", "")))
            family_bases.update(split_values(row.get("anchor_family_bases", "")))
            if source_kind == "etymology_db":
                relation_types.add(row.get("reltype", ""))
                candidate_shapes.add(row.get("candidate_term_shape", ""))
                review_statuses.add(row.get("review_status", ""))
                if row.get("term_id"):
                    source_ids.add(row["term_id"])
                if row.get("related_term_id"):
                    source_ids.add(row["related_term_id"])
            else:
                relation_types.add(row.get("affix_type", ""))
                review_statuses.add(row.get("review_status", ""))
                source_pos.add(row.get("source_pos", ""))
                target_pos.add(row.get("target_pos", ""))
                candidate_pos.add(row.get("candidate_pos", ""))
                affix_types.add(row.get("affix_type", ""))
                morphemes.add(row.get("morpheme", ""))
                morphology_flags.add(row.get("morphology_review_flag", ""))
                morphology_notes.add(row.get("morphology_review_note", ""))
            directions.add(row.get("relation_direction", ""))
            source_licenses.add(row.get("source_license", ""))
            source_urls.add(row.get("source_url", ""))
            source_citations.add(row.get("source_citation", ""))

        anchor_counts.update(anchor_statuses)
        has_curated = "curated_family_anchor" in anchor_statuses
        flags = {x for x in morphology_flags if x and x != "no_common_inflection_pattern_flag"}
        if source_kind == "etymology_db":
            if "multiword" in candidate_shapes:
                rank, band = 5, "manual_multiword_review"
            elif "hyphenated_compound" in candidate_shapes:
                rank, band = 5, "manual_hyphenated_compound_review"
            elif "affix_or_bound_form" in candidate_shapes:
                rank, band = (3, "curated_family_bound_form_review") if has_curated else (4, "vocabulary_only_bound_form_review")
            else:
                rank = 1 if has_curated else 2
                band = "curated_family_anchor" if has_curated else "vocabulary_only_anchor"
            morphology_status = "not_supplied_by_source"
        else:
            if "manual_review_multiword" in review_statuses:
                rank, band = 5, "manual_multiword_review"
            elif "manual_review_hyphenated_compound" in review_statuses:
                rank, band = 5, "manual_hyphenated_compound_review"
            elif has_curated and not flags:
                rank, band = 1, "curated_family_anchor_no_common_inflection_flag"
            elif has_curated:
                rank, band = 2, "curated_family_anchor_morphology_review"
            elif not flags:
                rank, band = 3, "vocabulary_only_anchor_no_common_inflection_flag"
            else:
                rank, band = 4, "vocabulary_only_anchor_morphology_review"
            morphology_status = "flagged_for_review" if flags else "no_common_pattern_flag_detected"

        output_rows.append({
            "left_word": key[0],
            "right_word": key[1],
            "candidate_words": ";".join(sorted(candidates, key=norm)),
            "known_anchors": ";".join(sorted(anchors, key=norm)),
            "anchor_statuses": ";".join(sorted(anchor_statuses)),
            "curated_family_bases": ";".join(sorted(family_bases, key=norm)),
            "relation_types": ";".join(sorted(x for x in relation_types if x)),
            "candidate_shapes": ";".join(sorted(x for x in candidate_shapes if x)),
            "review_statuses": ";".join(sorted(x for x in review_statuses if x)),
            "source_pos_values": ";".join(sorted(x for x in source_pos if x)),
            "target_pos_values": ";".join(sorted(x for x in target_pos if x)),
            "candidate_pos_values": ";".join(sorted(x for x in candidate_pos if x)),
            "affix_types": ";".join(sorted(x for x in affix_types if x)),
            "morphemes": ";".join(sorted(x for x in morphemes if x)),
            "relation_directions": ";".join(sorted(x for x in directions if x)),
            "morphology_review_flags": ";".join(sorted(x for x in morphology_flags if x)),
            "morphology_review_notes": " | ".join(sorted(x for x in morphology_notes if x)),
            "morphology_status": morphology_status,
            "source_record_count": str(len(rows)),
            "source_term_ids": ";".join(sorted(source_ids)),
            "source_license": ";".join(sorted(x for x in source_licenses if x)),
            "source_url": ";".join(sorted(x for x in source_urls if x)),
            "source_citation": " | ".join(sorted(x for x in source_citations if x)),
            "priority_band": band,
            "priority_rank": str(rank),
            "review_decision": "",
            "reviewer_notes": "",
        })
        band_counts[band] += 1

    output_rows.sort(key=lambda row: (
        int(row["priority_rank"]),
        -len(split_values(row["curated_family_bases"])),
        -int(row["source_record_count"]),
        norm(row["left_word"]),
        norm(row["right_word"]),
    ))
    fields = [
        "left_word", "right_word", "candidate_words", "known_anchors",
        "anchor_statuses", "curated_family_bases", "relation_types",
        "source_pos_values", "target_pos_values", "candidate_pos_values",
        "candidate_shapes", "review_statuses", "affix_types", "morphemes", "relation_directions",
        "morphology_review_flags", "morphology_review_notes", "morphology_status",
        "source_record_count", "source_term_ids", "source_license", "source_url",
        "source_citation", "priority_band", "priority_rank",
        "review_decision", "reviewer_notes",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output_rows)
    return {
        "source_kind": source_kind,
        "input_relation_rows_for_status": sum(int(row["source_record_count"]) for row in output_rows),
        "unique_source_only_candidate_anchor_pairs": len(output_rows),
        "priority_band_counts": dict(sorted(band_counts.items())),
        "anchor_status_counts": dict(sorted(anchor_counts.items())),
        "output_file": output_path.name,
    }


def build_priorities(etymology_crosscheck: Path, morphynet_crosscheck: Path, output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    edb = aggregate_queue(
        etymology_crosscheck,
        output_dir / "etymology-db-only-pair-priority.csv",
        "etymology_db",
        "morphynet_pair_status",
        "etymology_db_only_vs_morphynet",
    )
    morphynet = aggregate_queue(
        morphynet_crosscheck,
        output_dir / "morphynet-only-pair-priority.csv",
        "morphynet",
        "etymology_db_pair_status",
        "morphynet_only_vs_etymology_db",
    )
    summary = {
        "etymology_db_only": edb,
        "morphynet_only": morphynet,
        "priority_policy": {
            "Etymology-DB": "Single-token candidates anchored to curated families first; bound forms, whitespace-separated multiword forms, and hyphenated compounds are demoted to manual review. POS and inflection evidence are not supplied by this source.",
            "MorphyNet": "Curated-family anchors first; whitespace-separated multiword and hyphenated compounds are demoted to manual review; within other anchor tiers, rows without common inflection-pattern flags precede flagged rows. Flags are heuristics, not decisions.",
        },
        "pair_policy": "One row per undirected normalized candidate/anchor pair; original source direction and relation records are retained in aggregated fields.",
        "lineage_warning": "Both sources are Wiktionary-derived; source-only means absent from the compared source, not independently verified.",
        "automatic_import": False,
        "production_files_modified": False,
    }
    (output_dir / "source-only-priority-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--etymology-crosscheck", type=Path, required=True)
    parser.add_argument("--morphynet-crosscheck", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("dataset-audit/etymology-db"))
    args = parser.parse_args()
    print(json.dumps(build_priorities(args.etymology_crosscheck, args.morphynet_crosscheck, args.output_dir), indent=2))


if __name__ == "__main__":
    main()
