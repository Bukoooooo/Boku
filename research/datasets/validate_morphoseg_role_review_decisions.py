#!/usr/bin/env python3
"""Validate private MorphoSeg/Fixie pair decisions; emit aggregate-only output."""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

ALLOWED = {
    "accept_fixie", "accept_morphoseg", "accept_both_as_alternatives",
    "accept_custom_analysis", "reject_both", "ambiguous", "defer",
}
ROLES = {"root", "prefix", "suffix", "interfix", "other"}
FIELDS = {
    "pair_id", "review_decision", "custom_role_sequence", "decision_evidence",
    "reviewer_notes", "reviewed_by", "reviewed_at_utc", "evidence_refs",
}
UTC_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$")


def no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_packet(path: Path) -> dict:
    packet = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
    if not isinstance(packet, dict) or not isinstance(packet.get("items"), list):
        raise ValueError("packet must be an object with an items array")
    index = {}
    for item in packet["items"]:
        if not isinstance(item, dict) or not re.fullmatch(r"[0-9a-f]{64}", str(item.get("pair_id", ""))):
            raise ValueError("packet contains an invalid pair_id")
        if item["pair_id"] in index:
            raise ValueError("packet contains duplicate pair_id values")
        index[item["pair_id"]] = item
    return index


def validate(decisions_path: Path, packet_path: Path) -> dict:
    packet = load_packet(packet_path)
    errors = []
    seen = set()
    decision_rows = 0
    valid_decisions = {}
    duplicate_pairs = set()
    with decisions_path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            decision_rows += 1
            line_error_start = len(errors)
            try:
                row = json.loads(line, object_pairs_hook=no_duplicate_keys)
            except Exception:
                errors.append({"line": line_number, "error": "invalid_json_or_duplicate_key"})
                continue
            if not isinstance(row, dict):
                errors.append({"line": line_number, "error": "decision_must_be_object"})
                continue
            unknown = set(row) - FIELDS
            missing = {"pair_id", "review_decision", "reviewed_by", "reviewed_at_utc"} - set(row)
            if unknown:
                errors.append({"line": line_number, "error": "unexpected_fields"})
            if missing:
                errors.append({"line": line_number, "error": "required_fields_missing"})
            pair_id = row.get("pair_id", "")
            valid_pair_id = isinstance(pair_id, str) and re.fullmatch(r"[0-9a-f]{64}", pair_id)
            if not valid_pair_id:
                errors.append({"line": line_number, "error": "pair_id_invalid"})
            elif pair_id not in packet:
                errors.append({"line": line_number, "error": "pair_id_not_in_current_private_packet"})
            if isinstance(pair_id, str):
                if pair_id in seen:
                    errors.append({"line": line_number, "error": "duplicate_pair_decision"})
                    duplicate_pairs.add(pair_id)
                seen.add(pair_id)
            decision = row.get("review_decision", "")
            if not isinstance(decision, str) or decision not in ALLOWED:
                errors.append({"line": line_number, "error": "unsupported_decision"})
                continue
            if not isinstance(row.get("reviewed_by"), str) or not row["reviewed_by"].strip():
                errors.append({"line": line_number, "error": "reviewer_reference_required"})
            timestamp = row.get("reviewed_at_utc", "")
            if not isinstance(timestamp, str) or not UTC_PATTERN.fullmatch(timestamp):
                errors.append({"line": line_number, "error": "timestamp_must_be_utc_z"})
            else:
                try:
                    datetime.fromisoformat(timestamp[:-1] + "+00:00")
                except ValueError:
                    errors.append({"line": line_number, "error": "invalid_utc_timestamp"})
            evidence = row.get("decision_evidence", "")
            notes = row.get("reviewer_notes", "")
            if decision in {"accept_fixie", "accept_morphoseg", "accept_both_as_alternatives",
                            "accept_custom_analysis", "reject_both"}:
                if not isinstance(evidence, str) or not evidence.strip():
                    errors.append({"line": line_number, "error": "decision_evidence_required"})
            if decision in {"ambiguous", "defer"}:
                if not isinstance(notes, str) or not notes.strip():
                    errors.append({"line": line_number, "error": "reviewer_notes_required"})
            custom = row.get("custom_role_sequence")
            if decision == "accept_custom_analysis":
                if not isinstance(custom, list) or not custom or any(not isinstance(role, str) or role not in ROLES for role in custom):
                    errors.append({"line": line_number, "error": "custom_role_sequence_invalid"})
                elif pair_id in packet:
                    item = packet[pair_id]
                    expected = len(item.get("morphoseg", {}).get("segments", []))
                    if len(custom) != expected:
                        errors.append({"line": line_number, "error": "custom_role_sequence_length_mismatch"})
            elif "custom_role_sequence" in row:
                errors.append({"line": line_number, "error": "custom_roles_only_valid_for_custom_decision"})
            refs = row.get("evidence_refs", [])
            if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref.strip() for ref in refs):
                errors.append({"line": line_number, "error": "evidence_refs_must_be_nonempty_strings"})
            if len(errors) == line_error_start:
                valid_decisions[pair_id] = decision
    valid_decided = set(valid_decisions) - duplicate_pairs
    counts = Counter(valid_decisions[pair_id] for pair_id in valid_decided)
    return {
        "decision_rows": decision_rows,
        "valid_rows": len(valid_decided),
        "decision_counts": dict(sorted(counts.items())),
        "error_count": len(errors),
        "errors": errors,
        "packet_pairs": len(packet),
        "decided_pairs": len(valid_decided),
        "undecided_pairs": len(set(packet) - valid_decided),
        "automatic_role_resolution": False,
        "production_files_modified": False,
        "raw_words_or_segmentation_exported": False,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--decisions", type=Path, required=True)
    parser.add_argument("--packet", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    summary = validate(args.decisions, args.packet)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if summary["error_count"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
