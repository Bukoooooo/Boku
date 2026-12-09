#!/usr/bin/env python3
"""Validate and compile the generic classified-affix edge decision ledger."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

PRELIMINARY = {
    "pending", "likely_valid_derivational_formation", "needs_sense_review",
    "likely_inflectional_or_non_derivational", "likely_wrong_analysis", "unresolved",
}
HUMAN = {
    "pending", "approve_as_direct_derivation", "approve_as_layered_derivation",
    "retain_as_related_not_direct", "reject_as_false_analysis", "unresolved",
}
APPROVAL_DECISIONS = {"approve_as_direct_derivation", "approve_as_layered_derivation"}


def validate_and_compile(queue, ledger):
    queue_edges = {edge["edge_id"]: edge for edge in queue.get("edges", [])}
    if len(queue_edges) != len(queue.get("edges", [])):
        raise ValueError("Duplicate edge IDs in generated classified-affix queue")
    entries = ledger.get("entries", [])
    ledger_edges = {entry["edge_id"]: entry for entry in entries}
    if len(ledger_edges) != len(entries):
        raise ValueError("Duplicate edge IDs in classified-affix decision ledger")
    stale = sorted(set(ledger_edges) - set(queue_edges))
    if stale:
        raise ValueError("Decision ledger contains stale edge IDs: %s" % stale[:5])

    compiled = []
    for edge_id, edge in queue_edges.items():
        decision = ledger_edges.get(edge_id, {})
        identity = {
            "affix_id": edge.get("affix_id"),
            "source": edge.get("source", {}).get("lemma"),
            "target": edge.get("target", {}).get("lemma"),
            "source_rows": edge.get("source_rows"),
        }
        for key, expected in identity.items():
            if key in decision and decision[key] != expected:
                raise ValueError("Identity/provenance mismatch for %s field %s" % (edge_id, key))
        preliminary = decision.get("preliminary_assessment", "pending")
        human = decision.get("human_decision", "pending")
        if preliminary not in PRELIMINARY:
            raise ValueError("Invalid preliminary assessment for %s" % edge_id)
        if human not in HUMAN:
            raise ValueError("Invalid human decision for %s" % edge_id)
        status = decision.get("human_review_status", "pending")
        if human == "pending" and status != "pending":
            raise ValueError("Pending human decision must have pending status: %s" % edge_id)
        if human != "pending":
            if status != "completed":
                raise ValueError("Completed human decision requires completed status: %s" % edge_id)
            for field in ("human_reviewer", "human_review_date", "human_notes"):
                if not decision.get(field):
                    raise ValueError("Completed human decision requires %s: %s" % (field, edge_id))
        if decision.get("production_approved", False) is not False:
            raise ValueError("Research ledger must never approve production data: %s" % edge_id)
        approved = decision.get("edge_approved", False)
        if not isinstance(approved, bool):
            raise ValueError("edge_approved must be boolean: %s" % edge_id)
        if approved and human not in APPROVAL_DECISIONS:
            raise ValueError("Edge approval requires an explicit approve decision: %s" % edge_id)
        compiled.append({
            "edge": edge,
            "decision": {
                "preliminary_assessment": preliminary,
                "assessment_confidence": decision.get("assessment_confidence", "none"),
                "assessment_rationale": decision.get("assessment_rationale", "No preliminary assessment recorded yet."),
                "assessment_sources": decision.get("assessment_sources", []),
                "human_review_status": status,
                "human_decision": human,
                "human_reviewer": decision.get("human_reviewer"),
                "human_review_date": decision.get("human_review_date"),
                "human_notes": decision.get("human_notes", ""),
                "edge_approved": approved,
                "production_approved": False,
            },
        })
    preliminary_counts = Counter(item["decision"]["preliminary_assessment"] for item in compiled)
    human_counts = Counter(item["decision"]["human_decision"] for item in compiled)
    affix_counts = Counter(item["edge"]["affix_id"] for item in compiled)
    return {
        "schema_version": 1,
        "research_only": True,
        "production_approved": False,
        "source_queue_stats": queue.get("stats", {}),
        "stats": {
            "edge_records": len(compiled),
            "preliminary_assessments": dict(sorted(preliminary_counts.items())),
            "human_decisions": dict(sorted(human_counts.items())),
            "edge_approved_count": sum(bool(item["decision"]["edge_approved"]) for item in compiled),
            "affix_counts": dict(sorted(affix_counts.items())),
        },
        "edges": compiled,
    }


def render_report(compiled):
    groups = defaultdict(list)
    for item in compiled["edges"]:
        groups[item["edge"]["affix_id"]].append(item)
    lines = [
        "# Classified-affix edge decision ledger", "",
        "Research-only. Preliminary assessments are not human decisions, and no record is approved for production.", "",
        "## Summary", "",
        "- Edge records: %s" % format(compiled["stats"]["edge_records"], ","),
        "- Edge-approved records: %s" % format(compiled["stats"]["edge_approved_count"], ","),
        "- Production-approved records: 0", "", "### Preliminary assessments", "",
    ]
    for key, value in compiled["stats"]["preliminary_assessments"].items():
        lines.append("- %s: %s" % (key, format(value, ",")))
    lines.extend(["", "### Human decisions", ""])
    for key, value in compiled["stats"]["human_decisions"].items():
        lines.append("- %s: %s" % (key, format(value, ",")))
    for affix_id in sorted(groups):
        lines.extend(["", "## %s" % affix_id, ""])
        for item in groups[affix_id]:
            edge, decision = item["edge"], item["decision"]
            lines.extend([
                "### %s (%s) -> %s (%s)" % (
                    edge["source"]["lemma"], edge["source"]["pos"],
                    edge["target"]["lemma"], edge["target"]["pos"],
                ), "",
                "- Edge ID: %s" % edge["edge_id"],
                "- MorphyNet source rows: %s" % ", ".join(map(str, edge["source_rows"])),
                "- Preliminary assessment: %s (%s)" % (
                    decision["preliminary_assessment"], decision["assessment_confidence"]
                ),
                "- Human review: %s; decision: %s" % (
                    decision["human_review_status"], decision["human_decision"]
                ),
                "- Edge approved: %s; production approved: false" % str(decision["edge_approved"]).lower(),
                "",
            ])
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", required=True, type=Path)
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()
    queue = json.loads(args.queue.read_text(encoding="utf-8"))
    ledger = json.loads(args.ledger.read_text(encoding="utf-8"))
    compiled = validate_and_compile(queue, ledger)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(compiled, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.write_text(render_report(compiled), encoding="utf-8")
    print(json.dumps(compiled["stats"], sort_keys=True))


if __name__ == "__main__":
    main()
