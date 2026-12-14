#!/usr/bin/env python3
"""Aggregate-only audit of OEWN derivation sense POS against MorphyNet family edges."""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

from rank_morphynet_candidates import norm

WORDNET_POS = {"1": "n", "2": "v", "3": "a", "4": "r", "5": "s"}
MORPHYNET_POS = {"N": {"n"}, "V": {"v"}, "J": {"a", "s"}, "R": {"r"}}


def parse_sense_key(value: str) -> tuple[str, str] | None:
    if not isinstance(value, str) or "%" not in value:
        return None
    lemma, rest = value.split("%", 1)
    code = rest[:1]
    pos = WORDNET_POS.get(code)
    lemma = norm(lemma.replace("_", " "))
    return (lemma, pos) if lemma and pos else None


def target_record(target) -> tuple[str, str | None, str]:
    if isinstance(target, str):
        parsed = parse_sense_key(target)
        if parsed:
            return parsed[0], parsed[1], "sense_key"
        return norm(target.replace("_", " ")), None, "untyped_target"
    if isinstance(target, dict):
        lemma = norm(str(target.get("lemma") or target.get("target_lemma") or target.get("target") or "").replace("_", " "))
        pos = str(target.get("pos") or target.get("partOfSpeech") or "").casefold() or None
        return lemma, pos, "structured_target" if lemma else "unparsed"
    return "", None, "unparsed"


def audit(queue_path: Path, oewn_dir: Path) -> dict:
    # Build source-sense records keyed by normalized source lemma and POS.
    source_records = []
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
                pos = str(pos).casefold()
                for sense in entry.get("sense", []) or []:
                    if not isinstance(sense, dict):
                        continue
                    source_sense_id = sense.get("id", "")
                    targets = sense.get("derivation", []) or []
                    if not isinstance(targets, list):
                        continue
                    for target in targets:
                        target_word, target_pos, target_kind = target_record(target)
                        if target_word:
                            source_records.append({
                                "source_word": source_word,
                                "source_pos": pos,
                                "source_sense_id": source_sense_id,
                                "target_word": target_word,
                                "target_pos": target_pos,
                                "target_kind": target_kind,
                            })

    by_pair = {}
    for item in source_records:
        by_pair.setdefault((item["source_word"], item["target_word"]), []).append(item)

    counts = Counter()
    matched_pos_pairs = Counter()
    with queue_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        source = norm(row.get("source_word", "").replace("_", " "))
        target = norm(row.get("target_word", "").replace("_", " "))
        candidate = norm(row.get("candidate_word", ""))
        candidate_pos = row.get("candidate_pos", "").strip().upper()
        records = []
        for item in by_pair.get((source, target), []):
            candidate_sense_pos = item["source_pos"] if candidate == source else item["target_pos"] if candidate == target else None
            candidate_sense_id = item["source_sense_id"] if candidate == source else "target_sense_key" if candidate == target and item["target_kind"] == "sense_key" else ""
            if candidate == source or candidate == target:
                records.append((candidate_sense_pos, candidate_sense_id, item["target_kind"]))
        for item in by_pair.get((target, source), []):
            candidate_sense_pos = item["source_pos"] if candidate == target else item["target_pos"] if candidate == source else None
            candidate_sense_id = item["source_sense_id"] if candidate == target else "target_sense_key" if candidate == source and item["target_kind"] == "sense_key" else ""
            if candidate == target or candidate == source:
                records.append((candidate_sense_pos, candidate_sense_id, item["target_kind"]))
        if not records:
            counts["morphynet_rows_without_oewn_derivation_edge"] += 1
            continue
        counts["morphynet_rows_with_oewn_derivation_edge"] += 1
        expected = MORPHYNET_POS.get(candidate_pos, set())
        if not expected:
            counts["matched_rows_with_unmapped_morphynet_candidate_pos"] += 1
            continue
        observed = {pos for pos, _, _ in records if pos}
        if not observed:
            counts["matched_rows_without_candidate_sense_pos"] += 1
            continue
        if observed & expected:
            counts["candidate_pos_concordant_rows"] += 1
            matched_pos_pairs["concordant"] += 1
        else:
            counts["candidate_pos_conflict_rows"] += 1
            matched_pos_pairs["conflict"] += 1
        if any(kind == "sense_key" for _, _, kind in records):
            counts["matched_rows_with_target_sense_key_pos"] += 1
        if any(sid for _, sid, _ in records):
            counts["matched_rows_with_candidate_sense_locator"] += 1
        if len(observed) > 1:
            counts["matched_rows_with_multiple_candidate_sense_pos"] += 1

    return {
        "policy": "aggregate_only_no_lexical_forms_or_sense_identifiers",
        "queue_rows": len(rows),
        "oewn_derivation_sense_records": len(source_records),
        "counts": dict(sorted(counts.items())),
        "pos_comparison": dict(sorted(matched_pos_pairs.items())),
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
    args = parser.parse_args()
    result = audit(args.queue, args.oewn_dir)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
