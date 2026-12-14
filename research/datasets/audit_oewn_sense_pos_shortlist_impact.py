#!/usr/bin/env python3
"""Measure sense-POS review flags on the strict 97-row family shortlist."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from rank_morphynet_candidates import norm


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def edge_key(candidate: str, source: str, target: str, candidate_pos: str) -> tuple[str, str, str, str]:
    return (
        norm(candidate),
        norm(source.replace("_", " ")),
        norm(target.replace("_", " ")),
        candidate_pos.strip().upper(),
    )


def audit(
    shortlist_path: Path,
    review_queue_path: Path,
    annotated_output: Path | None = None,
    clean_output: Path | None = None,
    hold_output: Path | None = None,
) -> dict:
    queue = read_rows(review_queue_path)
    review_by_edge = {}
    for row in queue:
        key = edge_key(
            row.get("candidate_word", ""),
            row.get("source_word", ""),
            row.get("target_word", ""),
            row.get("candidate_pos", ""),
        )
        review_by_edge.setdefault(key, set()).add(row.get("review_reason", ""))

    shortlist = read_rows(shortlist_path)
    row_reasons = Counter()
    edge_reasons = Counter()
    total_matched_edges = 0
    rows_with_edges = 0
    rows_with_flags = 0
    rows_clean = 0
    rows_without_edges = 0
    flagged_candidates = set()
    annotated_rows = []
    clean_rows = []
    hold_rows = []
    output_fields = None
    for row in shortlist:
        try:
            evidence = json.loads(row.get("morphynet_relation_evidence", "[]") or "[]")
        except json.JSONDecodeError as exc:
            raise ValueError("Strict shortlist contains malformed relation evidence JSON") from exc
        if not isinstance(evidence, list):
            raise ValueError("Strict shortlist relation evidence must be a JSON list")
        matched = [
            edge for edge in evidence
            if isinstance(edge, dict) and edge.get("oewn_derivation_pair_match") == "yes"
        ]
        row_flagged = set()
        if not matched:
            rows_without_edges += 1
            row_flagged.add("no_oewn_matched_edge")
        else:
            rows_with_edges += 1
        for edge in matched:
            total_matched_edges += 1
            key = edge_key(
                row.get("candidate_word", ""),
                edge.get("source_word", ""),
                edge.get("target_word", ""),
                edge.get("candidate_pos", ""),
            )
            reasons = review_by_edge.get(key, set())
            for reason in reasons:
                if reason:
                    row_flagged.add(reason)
                    edge_reasons[reason] += 1
        annotated = dict(row)
        annotated["sense_pos_review_status"] = "hold_for_sense_pos_review" if row_flagged else "no_sense_pos_conflict_flag"
        annotated["sense_pos_review_reasons"] = ";".join(sorted(row_flagged))
        annotated["sense_pos_review_flagged_edge_count"] = str(sum(
            bool(review_by_edge.get(edge_key(
                row.get("candidate_word", ""),
                edge.get("source_word", ""),
                edge.get("target_word", ""),
                edge.get("candidate_pos", ""),
            ), set()))
            for edge in matched
        ))
        if output_fields is None:
            output_fields = list(annotated.keys())
        annotated_rows.append(annotated)
        if row_flagged:
            rows_with_flags += 1
            flagged_candidates.add(norm(row.get("candidate_word", "")))
            hold_rows.append(annotated)
            for reason in row_flagged:
                row_reasons[reason] += 1
        else:
            rows_clean += 1
            clean_rows.append(annotated)

    for output_path, output_rows in (
        (annotated_output, annotated_rows),
        (clean_output, clean_rows),
        (hold_output, hold_rows),
    ):
        if output_path is not None:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            fields = output_fields or ["candidate_word", "sense_pos_review_status", "sense_pos_review_reasons"]
            with output_path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows(output_rows)

    return {
        "strict_shortlist_rows": len(shortlist),
        "shortlist_rows_with_oewn_matched_edges": rows_with_edges,
        "shortlist_rows_without_oewn_matched_edges": rows_without_edges,
        "matched_relation_edges_examined": total_matched_edges,
        "shortlist_rows_with_sense_pos_review_flags": rows_with_flags,
        "shortlist_rows_without_sense_pos_review_flags": rows_clean,
        "unique_candidates_with_sense_pos_review_flags": len(flagged_candidates),
        "flagged_shortlist_row_reason_counts": dict(sorted(row_reasons.items())),
        "flagged_shortlist_edge_reason_counts": dict(sorted(edge_reasons.items())),
        "policy": "aggregate_only; exact matched MorphyNet edge keys joined to the private sense-POS queue",
        "interpretation": (
            "A flagged row has at least one exact OEWN-matched MorphyNet relation edge in the "
            "private sense-POS review queue. An unflagged row means no matched edge was found "
            "in that queue; it is not linguistic approval or licence clearance."
        ),
        "shortlist_modified": False,
        "automatic_import": False,
        "production_files_modified": False,
        "lexical_forms_or_sense_locators_exported": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shortlist", type=Path, required=True)
    parser.add_argument("--review-queue", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--annotated-output", type=Path)
    parser.add_argument("--clean-output", type=Path)
    parser.add_argument("--hold-output", type=Path)
    args = parser.parse_args()
    result = audit(
        args.shortlist, args.review_queue,
        args.annotated_output, args.clean_output, args.hold_output,
    )
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
