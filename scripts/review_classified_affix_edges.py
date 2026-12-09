#!/usr/bin/env python3
"""Build an edge-level review queue for edges using form-classified affixes.

Only clean, unapproved source edges are selected. This is a queue, not an
approval mechanism. Source rows and endpoint evidence are preserved.
"""
import argparse
import json
from collections import Counter
from pathlib import Path


def lexical_snapshot(node):
    evidence = node.get("lexical_evidence") or {}
    return {
        "boku_status": evidence.get("boku_status", node.get("boku_status")),
        "scowl_attested": evidence.get("scowl_attested"),
        "wordnet_pos": evidence.get("wordnet_pos", []),
        "wordnet_senses": evidence.get("wordnet_senses", [])[:8],
        "validation_status": evidence.get("validation_status"),
        "review_reasons": evidence.get("review_reasons", []),
    }


def collect_records(graph, inventory, excluded_edge_ids=None):
    excluded_edge_ids = set(excluded_edge_ids or [])
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    classifications = {
        item["affix_id"]: item
        for item in inventory.get("affixes", [])
        if item.get("classification")
    }
    records = []
    skipped = Counter()
    for edge in graph.get("edges", []):
        edge_id = edge.get("edge_id")
        if edge_id in excluded_edge_ids:
            skipped["already_in_other_review_queue"] += 1
            continue
        affix_type = edge.get("morpheme_type")
        morpheme = edge.get("morpheme")
        affix_id = "%s:%s" % (affix_type, morpheme)
        classification = classifications.get(affix_id)
        if classification is None:
            continue
        validation = edge.get("validation") or {}
        if edge.get("approved") or validation.get("review_required", False) or validation.get("review_reasons"):
            skipped["edge_validation_requires_separate_review"] += 1
            continue
        if edge.get("relation_kind") != "derivation":
            skipped["not_derivation"] += 1
            continue
        source = nodes.get(edge.get("source_node_id"))
        target = nodes.get(edge.get("target_node_id"))
        if source is None or target is None:
            raise ValueError("Eligible edge has a missing endpoint: %s" % edge_id)
        records.append({
            "edge_id": edge_id,
            "affix_id": affix_id,
            "affix_type": affix_type,
            "morpheme": morpheme,
            "affix_classification": classification.get("classification"),
            "affix_classification_confidence": classification.get("classification_confidence"),
            "affix_classification_rationale": classification.get("classification_rationale", ""),
            "affix_classification_sources": classification.get("classification_sources", []),
            "affix_senses": classification.get("classification_senses", []),
            "source": {
                "lemma": edge.get("source_lemma"),
                "pos": edge.get("source_pos"),
                "node_id": edge.get("source_node_id"),
                "lexical_evidence": lexical_snapshot(source),
            },
            "target": {
                "lemma": edge.get("target_lemma"),
                "pos": edge.get("target_pos"),
                "node_id": edge.get("target_node_id"),
                "lexical_evidence": lexical_snapshot(target),
            },
            "relation_kind": edge.get("relation_kind"),
            "source_rows": (edge.get("source_evidence") or {}).get("source_rows", []),
            "source_evidence": edge.get("source_evidence", {}),
            "edge_validation": validation,
            "partition_status": edge.get("partition_status"),
            "human_review_status": "pending",
            "edge_approved": False,
            "production_approved": False,
        })
    records.sort(key=lambda item: (
        item["affix_type"], item["morpheme"],
        item["source"]["lemma"] or "", item["target"]["lemma"] or "",
        item["edge_id"],
    ))
    return records, dict(skipped)


def render_report(records, skipped):
    by_affix = Counter((item["affix_id"], item["affix_classification"]) for item in records)
    lines = [
        "# Clean classified-affix edge review queue",
        "",
        "Review queue only. Every selected edge remains pending and unapproved.",
        "Affix classification is form-level evidence; it does not prove each source-target relationship.",
        "",
        "## Counts",
        "",
        "- Selected edge records: %s" % format(len(records), ","),
    ]
    for key, count in sorted(skipped.items()):
        lines.append("- Skipped (%s): %s" % (key.replace("_", " "), format(count, ",")))
    lines.extend(["", "## By affix label", ""])
    for (affix_id, classification), count in sorted(by_affix.items(), key=lambda item: (-item[1], item[0][0])):
        lines.append("- `%s` (%s): %s edge records" % (
            affix_id, classification, format(count, ",")
        ))
    lines.extend([
        "",
        "## Review cautions",
        "",
        "- Clean endpoint/edge validation is not proof of direct derivation.",
        "- Form-level affix definitions do not resolve homographs, lexicalized exceptions, or layered derivations.",
        "- Prefix and suffix labels remain position-specific.",
        "- All source row references and lexical evidence are retained in the JSON queue.",
        "- No edge is approved or removed by this script.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", required=True, type=Path)
    parser.add_argument("--inventory", required=True, type=Path)
    parser.add_argument("--exclude-queue", type=Path)
    parser.add_argument("--out-json", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    inventory = json.loads(args.inventory.read_text(encoding="utf-8"))
    excluded = set()
    if args.exclude_queue:
        other_queue = json.loads(args.exclude_queue.read_text(encoding="utf-8"))
        excluded = {item["edge_id"] for item in other_queue.get("edges", [])}
    records, skipped = collect_records(graph, inventory, excluded)
    payload = {
        "schema_version": 1,
        "generated_by": "scripts/review_classified_affix_edges.py",
        "policy": {
            "human_review_pending": True,
            "edge_approval_count": 0,
            "production_approved": False,
            "form_classification_is_not_edge_validation": True,
            "source_rows_preserved": True,
        },
        "inventory_stats": inventory.get("stats", {}),
        "stats": {
            "selected_edge_records": len(records),
            "by_affix": dict(Counter(item["affix_id"] for item in records)),
            "skipped": skipped,
        },
        "edges": records,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.write_text(render_report(records, skipped), encoding="utf-8")
    print(json.dumps(payload["stats"], sort_keys=True))


if __name__ == "__main__":
    main()
