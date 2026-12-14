#!/usr/bin/env python3
"""Aggregate-only OEWN sense-POS audit with private conflict review queue output."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from rank_morphynet_candidates import norm

WORDNET_POS = {"1": "n", "2": "v", "3": "a", "4": "r", "5": "s"}
MORPHYNET_POS = {"N": {"n"}, "V": {"v"}, "J": {"a", "s"}, "R": {"r"}}


def parse_sense_key(value: str) -> tuple[str, str] | None:
    if not isinstance(value, str) or "%" not in value:
        return None
    lemma, rest = value.split("%", 1)
    pos = WORDNET_POS.get(rest[:1])
    lemma = norm(lemma.replace("_", " "))
    return (lemma, pos) if lemma and pos else None


def target_record(target) -> tuple[str, str | None, str, str]:
    if isinstance(target, str):
        parsed = parse_sense_key(target)
        if parsed:
            return parsed[0], parsed[1], "sense_key", target
        return norm(target.replace("_", " ")), None, "untyped_target", target
    if isinstance(target, dict):
        lemma = norm(str(target.get("lemma") or target.get("target_lemma") or target.get("target") or "").replace("_", " "))
        pos = str(target.get("pos") or target.get("partOfSpeech") or "").casefold() or None
        locator = str(target.get("id") or target.get("sense_id") or "")
        return lemma, pos, "structured_target" if lemma else "unparsed", locator
    return "", None, "unparsed", ""


def load_oewn_derivation_senses(oewn_dir: Path) -> tuple[dict, int]:
    by_pair = {}
    record_count = 0
    for path in sorted(oewn_dir.glob("entries-*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            continue
        for lemma, buckets in data.items():
            source_word = norm(str(lemma).replace("_", " "))
            if not source_word or not isinstance(buckets, dict):
                continue
            for pos, entry in buckets.items():
                if not isinstance(entry, dict):
                    continue
                source_pos = str(pos).casefold()
                for sense in entry.get("sense", []) or []:
                    if not isinstance(sense, dict):
                        continue
                    source_sense_id = str(sense.get("id") or "")
                    targets = sense.get("derivation", []) or []
                    if not isinstance(targets, list):
                        continue
                    for target in targets:
                        target_word, target_pos, target_kind, target_locator = target_record(target)
                        if not target_word:
                            continue
                        item = {
                            "source_word": source_word,
                            "source_pos": source_pos,
                            "source_sense_id": source_sense_id,
                            "target_word": target_word,
                            "target_pos": target_pos,
                            "target_kind": target_kind,
                            "target_locator": target_locator,
                        }
                        by_pair.setdefault((source_word, target_word), []).append(item)
                        record_count += 1
    return by_pair, record_count


def candidate_evidence(by_pair: dict, source: str, target: str, candidate: str) -> list[dict]:
    evidence = []
    for left, right, orientation in (
        (source, target, "same_direction"),
        (target, source, "reverse_direction"),
    ):
        for item in by_pair.get((left, right), []):
            if candidate == item["source_word"]:
                pos, locator = item["source_pos"], item["source_sense_id"]
            elif candidate == item["target_word"]:
                pos, locator = item["target_pos"], item["target_locator"]
            else:
                continue
            evidence.append({
                "candidate_pos": pos,
                "candidate_sense_locator": locator,
                "target_kind": item["target_kind"],
                "edge_orientation": orientation,
            })
    return evidence


def audit(queue_path: Path, oewn_dir: Path, review_queue_path: Path | None = None) -> dict:
    by_pair, record_count = load_oewn_derivation_senses(oewn_dir)
    counts = Counter()
    comparable_counts = Counter()
    review_rows = []
    with queue_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    for row_number, row in enumerate(rows, 1):
        source = norm(row.get("source_word", "").replace("_", " "))
        target = norm(row.get("target_word", "").replace("_", " "))
        candidate = norm(row.get("candidate_word", ""))
        candidate_pos = row.get("candidate_pos", "").strip().upper()
        evidence = candidate_evidence(by_pair, source, target, candidate)
        if not evidence:
            counts["morphynet_rows_without_oewn_derivation_edge"] += 1
            continue

        counts["morphynet_rows_with_oewn_derivation_edge"] += 1
        observed = {item["candidate_pos"] for item in evidence if item["candidate_pos"]}
        expected = MORPHYNET_POS.get(candidate_pos, set())
        if not expected:
            counts["matched_rows_with_unmapped_morphynet_candidate_pos"] += 1
            review_reason = "unmapped_morphynet_candidate_pos"
        elif not observed:
            counts["matched_rows_without_candidate_sense_pos"] += 1
            review_reason = "missing_candidate_sense_pos"
        elif observed & expected:
            counts["candidate_pos_concordant_rows"] += 1
            if observed - expected:
                counts["candidate_pos_mixed_sense_pos_rows"] += 1
                comparable_counts["mixed"] += 1
                review_reason = "candidate_sense_pos_mixed"
            else:
                counts["candidate_pos_clean_concordant_rows"] += 1
                comparable_counts["concordant_only"] += 1
                review_reason = ""
        else:
            counts["candidate_pos_conflict_rows"] += 1
            comparable_counts["conflict"] += 1
            review_reason = "candidate_sense_pos_conflict"

        if any(item["target_kind"] == "sense_key" for item in evidence):
            counts["matched_rows_with_target_sense_key_pos"] += 1
        if any(item["candidate_sense_locator"] for item in evidence):
            counts["matched_rows_with_candidate_sense_locator"] += 1
        if len(observed) > 1:
            counts["matched_rows_with_multiple_candidate_sense_pos"] += 1

        if review_reason:
            review_rows.append({
                "morphynet_queue_row": row_number,
                "review_reason": review_reason,
                "source_word": row.get("source_word", ""),
                "target_word": row.get("target_word", ""),
                "candidate_word": row.get("candidate_word", ""),
                "source_pos": row.get("source_pos", ""),
                "target_pos": row.get("target_pos", ""),
                "candidate_pos": row.get("candidate_pos", ""),
                "morpheme": row.get("morpheme", ""),
                "affix_type": row.get("affix_type", ""),
                "relation_direction": row.get("relation_direction", ""),
                "oewn_candidate_sense_pos_values": ";".join(sorted(observed)),
                "oewn_candidate_sense_locators": ";".join(sorted({item["candidate_sense_locator"] for item in evidence if item["candidate_sense_locator"]})),
                "oewn_edge_orientations": ";".join(sorted({item["edge_orientation"] for item in evidence})),
                "oewn_target_reference_types": ";".join(sorted({item["target_kind"] for item in evidence})),
                "review_decision": "",
                "reviewer_id": "",
                "reviewed_at_utc": "",
                "evidence_or_rationale": "",
            })

    if review_queue_path is not None:
        review_queue_path.parent.mkdir(parents=True, exist_ok=True)
        fields = list(review_rows[0]) if review_rows else [
            "morphynet_queue_row", "review_reason", "source_word", "target_word",
            "candidate_word", "source_pos", "target_pos", "candidate_pos",
            "morpheme", "affix_type", "relation_direction",
            "oewn_candidate_sense_pos_values", "oewn_candidate_sense_locators",
            "oewn_edge_orientations", "oewn_target_reference_types",
            "review_decision", "reviewer_id", "reviewed_at_utc", "evidence_or_rationale",
        ]
        with review_queue_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(review_rows)

    return {
        "policy": "aggregate_only_no_lexical_forms_or_sense_identifiers_in_public_summary",
        "queue_rows": len(rows),
        "oewn_derivation_sense_records": record_count,
        "counts": dict(sorted(counts.items())),
        "pos_comparison": dict(sorted(comparable_counts.items())),
        "private_human_review_queue_rows": len(review_rows),
        "private_human_review_queue_unique_candidates": len({norm(r["candidate_word"]) for r in review_rows}),
        "private_human_review_queue_unique_relation_pairs": len({(norm(r["source_word"]), norm(r["target_word"])) for r in review_rows}),
        "private_human_review_queue_reason_counts": dict(sorted(Counter(r["review_reason"] for r in review_rows).items())),
        "private_human_review_queue_candidate_pos_counts": dict(sorted(Counter(r["candidate_pos"] for r in review_rows).items())),
        "private_human_review_queue_affix_type_counts": dict(sorted(Counter(r["affix_type"] for r in review_rows).items())),
        "private_human_review_queue_relation_direction_counts": dict(sorted(Counter(r["relation_direction"] for r in review_rows).items())),
        "interpretation": (
            "A concordant row means at least one exact OEWN derivation edge for the same "
            "normalized lemma pair has a candidate-side sense POS compatible with the "
            "MorphyNet candidate POS. It does not prove semantic sense equivalence, "
            "derivational direction, family suitability, or licence clearance."
        ),
        "automatic_import": False,
        "production_files_modified": False,
        "raw_lexical_forms_or_sense_identifiers_exported": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--oewn-dir", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--review-queue", type=Path)
    args = parser.parse_args()
    result = audit(args.queue, args.oewn_dir, args.review_queue)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
