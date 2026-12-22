#!/usr/bin/env python3
"""Validate private human decisions for all four MorphoSeg/Fixie review tiers.

No decision is inferred or applied. Partial decision files are allowed.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

PACKETS = {
    "P1_integrity_or_role_label_problem": "integrity-review.json",
    "P2_role_conflict_or_unresolved_alignment": "priority-2-review.json",
    "P3_multiple_analyses": "priority-3-review.json",
    "P4_surface_segmentation_disagreement": "priority-4-review.json",
}
DECISIONS = {
    "P1_integrity_or_role_label_problem": {
        "accept_fixie_as_recorded", "accept_morphoseg_as_recorded",
        "accept_both_as_alternatives", "accept_custom_analysis",
        "reject_both", "source_record_unusable", "ambiguous", "defer",
    },
    "P2_role_conflict_or_unresolved_alignment": {
        "accept_fixie", "accept_morphoseg", "accept_both_as_alternatives",
        "accept_custom_analysis", "reject_both", "ambiguous", "defer",
    },
    "P3_multiple_analyses": {
        "select_fixie_analysis", "select_morphoseg_analysis",
        "retain_multiple_alternatives", "accept_custom_analysis",
        "reject_all_analyses", "ambiguous", "defer",
    },
    "P4_surface_segmentation_disagreement": {
        "accept_fixie_segmentation", "accept_morphoseg_segmentation",
        "accept_both_as_alternatives", "accept_custom_segmentation",
        "reject_both", "ambiguous", "defer",
    },
}
UTC_RE = re.compile(r"^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?Z$")
ROLE_VALUES = {"root", "prefix", "suffix", "interfix", "other"}


def packet_items(packet_dir: Path) -> dict[str, dict[str, dict]]:
    result = {}
    for priority, filename in PACKETS.items():
        path = packet_dir / filename
        packet = json.loads(path.read_text(encoding="utf-8"))
        if packet.get("priority") != priority or not isinstance(packet.get("items"), list):
            raise ValueError(f"{filename}: wrong priority or missing items array")
        key = "pair_id" if priority.startswith("P2_") else "item_id"
        indexed = {}
        for item in packet["items"]:
            if not isinstance(item, dict):
                raise ValueError(f"{filename}: item must be an object")
            identifier = item.get(key)
            if not isinstance(identifier, str) or not identifier:
                raise ValueError(f"{filename}: item missing {key}")
            if identifier in indexed:
                raise ValueError(f"{filename}: duplicate {key} {identifier}")
            indexed[identifier] = item
        result[priority] = indexed
    return result


def source_hashes(item: dict) -> dict[str, set[str]]:
    found = {"fixie": set(), "morphoseg": set()}
    def walk(value, source=None):
        if isinstance(value, dict):
            for key, child in value.items():
                next_source = key if key in found else source
                if key == "source_record_sha256" and isinstance(child, str):
                    if source in found:
                        found[source].add(child)
                else:
                    walk(child, next_source)
        elif isinstance(value, list):
            for child in value:
                walk(child, source)
    walk(item)
    return found


def validate_decision(record: dict, priority: str, item: dict, identifier: str) -> list[str]:
    errors = []
    required = ("review_item_id", "priority", "review_decision", "reviewed_by", "reviewed_at_utc")
    for field in required:
        if field not in record:
            errors.append(f"missing {field}")
    if errors:
        return errors
    if record["priority"] != priority:
        errors.append("priority does not match packet")
    decision = record["review_decision"]
    if decision not in DECISIONS[priority]:
        errors.append(f"decision is not allowed for {priority}")
        return errors
    if not isinstance(record["reviewed_by"], str) or not record["reviewed_by"].strip():
        errors.append("reviewed_by must be a non-empty pseudonymous reviewer label")
    timestamp = record["reviewed_at_utc"]
    if not isinstance(timestamp, str) or not UTC_RE.fullmatch(timestamp):
        errors.append("reviewed_at_utc must be an ISO-8601 UTC timestamp ending in Z")
    else:
        try:
            datetime.fromisoformat(timestamp[:-1] + "+00:00")
        except ValueError:
            errors.append("reviewed_at_utc is not a valid calendar timestamp")

    evidence = record.get("decision_evidence", "")
    notes = record.get("reviewer_notes", "")
    if decision in {"ambiguous", "defer", "source_record_unusable"}:
        if not isinstance(notes, str) or not notes.strip():
            errors.append(f"{decision} requires reviewer_notes")
    elif not isinstance(evidence, str) or not evidence.strip():
        errors.append(f"{decision} requires decision_evidence")

    hashes_by_source = source_hashes(item)
    available_hashes = hashes_by_source["fixie"] | hashes_by_source["morphoseg"]
    selected = record.get("selected_source_record_hashes", [])
    if not isinstance(selected, list) or any(not isinstance(x, str) for x in selected):
        errors.append("selected_source_record_hashes must be an array of source hashes")
        selected = []
    if len(selected) != len(set(selected)):
        errors.append("selected_source_record_hashes contains duplicates")
    if any(value not in available_hashes for value in selected):
        errors.append("selected_source_record_hashes contains a hash absent from this review item")

    selection_decisions = {
        "accept_fixie_as_recorded", "accept_morphoseg_as_recorded",
        "accept_fixie", "accept_morphoseg", "select_fixie_analysis",
        "select_morphoseg_analysis", "accept_fixie_segmentation",
        "accept_morphoseg_segmentation",
    }
    if decision in selection_decisions and not selected:
        errors.append(f"{decision} requires selected_source_record_hashes")
    if decision in {"accept_fixie_as_recorded", "accept_fixie",
                    "select_fixie_analysis", "accept_fixie_segmentation"}:
        if any(value not in hashes_by_source["fixie"] for value in selected):
            errors.append("this decision may select only Fixie source hashes")
    if decision in {"accept_morphoseg_as_recorded", "accept_morphoseg",
                    "select_morphoseg_analysis", "accept_morphoseg_segmentation"}:
        if any(value not in hashes_by_source["morphoseg"] for value in selected):
            errors.append("this decision may select only MorphoSeg source hashes")
    if decision == "accept_both_as_alternatives":
        if not (any(x in hashes_by_source["fixie"] for x in selected)
                and any(x in hashes_by_source["morphoseg"] for x in selected)):
            errors.append("accept_both_as_alternatives requires at least one hash from each source")
    if decision == "retain_multiple_alternatives" and len(selected) < 2:
        errors.append("retain_multiple_alternatives requires at least two selected source hashes")

    custom_roles = record.get("custom_role_sequence")
    custom_segments = record.get("custom_segments")
    if decision == "accept_custom_analysis":
        if not isinstance(custom_roles, list) or not custom_roles or any(x not in ROLE_VALUES for x in custom_roles):
            errors.append("accept_custom_analysis requires a non-empty valid custom_role_sequence")
        if priority == "P3_multiple_analyses":
            if not isinstance(custom_segments, list) or not custom_segments or any(not isinstance(x, str) or not x.strip() for x in custom_segments):
                errors.append("P3 accept_custom_analysis also requires non-empty custom_segments")
    if decision == "accept_custom_segmentation":
        if not isinstance(custom_segments, list) or not custom_segments or any(not isinstance(x, str) or not x.strip() for x in custom_segments):
            errors.append("accept_custom_segmentation requires non-empty custom_segments")
    if decision not in {"accept_custom_analysis"} and "custom_role_sequence" in record:
        errors.append("custom_role_sequence is allowed only for accept_custom_analysis")
    if decision != "accept_custom_segmentation" and "custom_segments" in record:
        errors.append("custom_segments is allowed only for accept_custom_segmentation")

    refs = record.get("evidence_refs", [])
    if not isinstance(refs, list) or any(not isinstance(x, str) or not x.strip() for x in refs):
        errors.append("evidence_refs must be an array of non-empty strings")
    return errors


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path.name}:{line_no}: invalid JSON: {exc}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"{path.name}:{line_no}: decision must be a JSON object")
        row["_line_no"] = line_no
        rows.append(row)
    return rows


def build_templates(indexed_packets: dict, output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    created = {}
    for priority, items in indexed_packets.items():
        rows = []
        for identifier in sorted(items):
            rows.append({
                "review_item_id": identifier,
                "priority": priority,
                "review_decision": "",
                "reviewed_by": "",
                "reviewed_at_utc": "",
                "decision_evidence": "",
                "reviewer_notes": "",
                "selected_source_record_hashes": [],
                "evidence_refs": [],
            })
        path = output_dir / f"{priority.split('_')[0]}-decisions-template.jsonl"
        path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\\n" for row in rows), encoding="utf-8")
        created[priority] = {"path": path.name, "template_rows": len(rows)}
    return created


def validate_all(packet_dir: Path, decisions_dir: Path | None = None) -> dict:
    indexed_packets = packet_items(packet_dir)
    summary = {"valid": True, "review_queue_items": sum(map(len, indexed_packets.values())),
               "priorities": {}, "errors": []}
    total_decisions = 0
    for priority, items in indexed_packets.items():
        prefix = priority.split("_")[0]
        decision_path = decisions_dir / f"{prefix}-decisions.jsonl" if decisions_dir else None
        rows = read_jsonl(decision_path) if decision_path else []
        seen = set()
        decision_counts = Counter()
        errors = []
        for record in rows:
            line_no = record.pop("_line_no")
            identifier = record.get("review_item_id")
            if not isinstance(identifier, str) or not identifier:
                errors.append(f"line {line_no}: missing review_item_id")
                continue
            if identifier in seen:
                errors.append(f"line {line_no}: duplicate decision for {identifier}")
                continue
            item = items.get(identifier)
            if item is None:
                errors.append(f"line {line_no}: unknown review_item_id {identifier}")
                continue
            seen.add(identifier)
            problems = validate_decision(record, priority, item, identifier)
            errors.extend(f"line {line_no} ({identifier}): {problem}" for problem in problems)
            if not problems:
                decision_counts[record["review_decision"]] += 1
        total_decisions += len(seen)
        priority_summary = {
            "packet_items": len(items), "decisions_submitted": len(seen),
            "pending": len(items) - sum(decision_counts.values()),
            "valid_decisions": sum(decision_counts.values()),
            "decision_counts": dict(sorted(decision_counts.items())),
            "errors": errors,
        }
        summary["priorities"][prefix] = priority_summary
        if errors:
            summary["valid"] = False
            summary["errors"].extend(f"{prefix}: {error}" for error in errors)
    summary["decisions_submitted"] = total_decisions
    summary["valid_decisions"] = sum(x["valid_decisions"] for x in summary["priorities"].values())
    summary["pending"] = summary["review_queue_items"] - summary["valid_decisions"]
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet-dir", type=Path, required=True,
                        help="Private directory containing the four review packet JSON files")
    parser.add_argument("--decisions-dir", type=Path,
                        help="Private directory containing P1-decisions.jsonl through P4-decisions.jsonl")
    parser.add_argument("--template-dir", type=Path,
                        help="Optional output directory for blank per-tier JSONL templates")
    parser.add_argument("--summary", type=Path,
                        help="Optional aggregate-only summary JSON output path")
    args = parser.parse_args()
    indexed = packet_items(args.packet_dir)
    templates = build_templates(indexed, args.template_dir) if args.template_dir else {}
    summary = validate_all(args.packet_dir, args.decisions_dir)
    if templates:
        summary["templates"] = templates
    output = json.dumps(summary, indent=2, ensure_ascii=False)
    if args.summary:
        args.summary.parent.mkdir(parents=True, exist_ok=True)
        args.summary.write_text(output + "\\n", encoding="utf-8")
    print(output)
    return 0 if summary["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
