#!/usr/bin/env python3
"""Aggregate evidence-completeness diagnostics for the strict family shortlist.

This is a review-readiness audit, not a semantic classifier or approval gate.
It deliberately exports no lexical forms, definitions, relation endpoints or row-level data.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def parse_json_list(value: str, field: str, row_number: int) -> list:
    try:
        result = json.loads(value or "[]")
    except json.JSONDecodeError as exc:
        raise ValueError(f"row {row_number}: malformed {field} JSON") from exc
    if not isinstance(result, list):
        raise ValueError(f"row {row_number}: {field} must be a JSON list")
    return result


def audit(shortlist_path: Path, sense_pos_clean_path: Path) -> dict:
    rows = read_rows(shortlist_path)
    clean_rows = read_rows(sense_pos_clean_path)
    clean_keys = {(r.get("family_base", "").casefold(), r.get("candidate_word", "").casefold()) for r in clean_rows}
    counts = Counter()
    affixes = Counter()
    pos_pairs = Counter()
    directions = Counter()
    morphology_flags = Counter()
    rows_with_oewn_candidate_defs = 0
    rows_with_oewn_anchor_defs = 0
    rows_with_base_defs = 0
    rows_with_anchor_words = 0
    rows_with_relation_evidence = 0
    rows_with_multiple_edges = 0
    rows_with_empty_relation_endpoints = 0
    rows_with_missing_affix_type = 0
    rows_with_missing_pos = 0
    rows_not_in_sense_pos_clean_view = 0
    candidate_pos_selection_statuses = Counter()

    for number, row in enumerate(rows, 2):
        candidate_defs = parse_json_list(row.get("oewn_candidate_definitions", "[]"), "oewn_candidate_definitions", number)
        anchor_defs = parse_json_list(row.get("oewn_matched_anchor_definitions", "[]"), "oewn_matched_anchor_definitions", number)
        base_defs = parse_json_list(row.get("oewn_family_base_definitions", "[]"), "oewn_family_base_definitions", number)
        evidence = parse_json_list(row.get("morphynet_relation_evidence", "[]"), "morphynet_relation_evidence", number)
        key = (row.get("family_base", "").casefold(), row.get("candidate_word", "").casefold())
        if key not in clean_keys:
            rows_not_in_sense_pos_clean_view += 1
        if candidate_defs:
            rows_with_oewn_candidate_defs += 1
        candidate_pos_selection_statuses.update([
            row.get("oewn_candidate_definition_selection_status", "status_not_recorded") or "status_not_recorded"
        ])
        if any(isinstance(a, dict) and a.get("definitions") for a in anchor_defs):
            rows_with_oewn_anchor_defs += 1
        if base_defs:
            rows_with_base_defs += 1
        if row.get("oewn_matched_anchor_words", "").strip():
            rows_with_anchor_words += 1
        if evidence:
            rows_with_relation_evidence += 1
        if len(evidence) > 1:
            rows_with_multiple_edges += 1
        for edge in evidence:
            if not isinstance(edge, dict) or not edge.get("source_word") or not edge.get("target_word"):
                rows_with_empty_relation_endpoints += 1
        raw_affixes = [x.strip() for x in row.get("affix_types", "").split(";") if x.strip()]
        if not raw_affixes:
            rows_with_missing_affix_type += 1
        affixes.update(raw_affixes)
        candidate_pos = [x.strip() for x in row.get("candidate_pos_values", "").split(";") if x.strip()]
        source_pos = [x.strip() for x in row.get("source_pos_values", "").split(";") if x.strip()]
        target_pos = [x.strip() for x in row.get("target_pos_values", "").split(";") if x.strip()]
        if not candidate_pos or not source_pos or not target_pos:
            rows_with_missing_pos += 1
        for c in candidate_pos:
            for s in source_pos:
                for t in target_pos:
                    pos_pairs[f"{s}>{t}:{c}"] += 1
        directions.update(x.strip() for x in row.get("relation_directions", "").split(";") if x.strip())
        morphology_flags.update(x.strip() for x in row.get("morphology_review_flags", "").split(";") if x.strip())
    n = len(rows)
    def pct(value: int) -> float:
        return round(value * 100 / n, 2) if n else 0.0
    return {
        "strict_shortlist_rows": n,
        "sense_pos_clean_view_rows": len(clean_rows),
        "shortlist_rows_not_in_sense_pos_clean_view": rows_not_in_sense_pos_clean_view,
        "oewn_candidate_definition_rows": rows_with_oewn_candidate_defs,
        "oewn_candidate_definition_coverage_pct": pct(rows_with_oewn_candidate_defs),
        "candidate_definition_pos_selection_status_counts": dict(sorted(candidate_pos_selection_statuses.items())),
        "candidate_pos_fallback_rows": candidate_pos_selection_statuses.get("pos_fallback_no_exact_match", 0),
        "candidate_no_definition_rows": candidate_pos_selection_statuses.get("no_definition_found", 0),
        "oewn_matched_anchor_definition_rows": rows_with_oewn_anchor_defs,
        "oewn_matched_anchor_definition_coverage_pct": pct(rows_with_oewn_anchor_defs),
        "oewn_family_base_definition_rows": rows_with_base_defs,
        "oewn_family_base_definition_coverage_pct": pct(rows_with_base_defs),
        "rows_with_matched_anchor_words": rows_with_anchor_words,
        "rows_with_morphynet_relation_evidence": rows_with_relation_evidence,
        "rows_with_multiple_morphynet_edges": rows_with_multiple_edges,
        "rows_with_empty_relation_endpoints": rows_with_empty_relation_endpoints,
        "rows_missing_affix_type": rows_with_missing_affix_type,
        "rows_missing_pos_values": rows_with_missing_pos,
        "affix_type_occurrences": dict(sorted(affixes.items())),
        "source_target_candidate_pos_combinations": dict(sorted(pos_pairs.items())),
        "relation_direction_occurrences": dict(sorted(directions.items())),
        "morphology_review_flag_occurrences": dict(sorted(morphology_flags.items())),
        "interpretation": "Evidence-completeness and structural consistency only. OEWN glosses are context, not proof of semantic derivation. No automated semantic judgement, linguistic approval, licence clearance, or import.",
        "row_level_data_exported": False,
        "definitions_or_lexical_forms_exported": False,
        "automatic_import": False,
        "production_files_modified": False
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shortlist", type=Path, required=True)
    parser.add_argument("--sense-pos-clean", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.shortlist, args.sense_pos_clean)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
