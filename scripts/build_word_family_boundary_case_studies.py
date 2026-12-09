#!/usr/bin/env python3
"""Build evidence-linked case studies for the strongest structural boundary hints."""
import argparse
import json
from collections import defaultdict
from pathlib import Path


def edge_summary(edge):
    return {
        "edge_id": edge["edge_id"],
        "source_node_id": edge["source_node_id"],
        "target_node_id": edge["target_node_id"],
        "source_lemma": edge.get("source_lemma"),
        "target_lemma": edge.get("target_lemma"),
        "source_pos": edge.get("source_pos"),
        "target_pos": edge.get("target_pos"),
        "relation_kind": edge.get("relation_kind"),
        "morpheme_type": edge.get("morpheme_type"),
        "morpheme": edge.get("morpheme"),
        "source_evidence": edge.get("source_evidence", {}),
        "validation": edge.get("validation", {}),
        "partition_status": edge.get("partition_status"),
        "review_status": edge.get("review_status"),
        "approved": edge.get("approved", False),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--graph", type=Path, required=True)
    p.add_argument("--review", type=Path, required=True)
    p.add_argument("--out-json", type=Path, default=Path("build/word-family-boundary-case-studies.json"))
    p.add_argument("--report", type=Path, default=Path("build/word-family-boundary-case-studies.md"))
    p.add_argument("--limit", type=int, default=50)
    p.add_argument("--bridges-per-cluster", type=int, default=5)
    p.add_argument("--edges-per-bridge", type=int, default=20)
    a = p.parse_args()
    graph = json.loads(a.graph.read_text(encoding="utf-8"))
    review = json.loads(a.review.read_text(encoding="utf-8"))

    incident = defaultdict(list)
    for edge in graph.get("edges", []):
        incident[edge["source_node_id"]].append(edge)
        if edge["target_node_id"] != edge["source_node_id"]:
            incident[edge["target_node_id"]].append(edge)

    selected_clusters = [
        c for c in review.get("prioritized_clusters", [])
        if c.get("max_anchor_balance_score", 0) >= 2
        and c.get("anchor_separating_bridge_details")
    ][:max(0, a.limit)]
    cases = []
    for cluster in selected_clusters:
        bridges = sorted(
            cluster["anchor_separating_bridge_details"],
            key=lambda b: (
                -b.get("anchor_balance_score", 0),
                -b.get("distinct_parent_count", 0),
                -b.get("degree", 0),
                b.get("node_id", ""),
            ),
        )[:max(0, a.bridges_per_cluster)]
        bridge_cases = []
        for bridge in bridges:
            incident_rows = sorted(
                incident.get(bridge["node_id"], []),
                key=lambda e: (
                    e.get("source_lemma", ""), e.get("target_lemma", ""),
                    e.get("morpheme", ""), e.get("edge_id", ""),
                ),
            )[:max(0, a.edges_per_bridge)]
            bridge_cases.append({
                "node_id": bridge["node_id"],
                "degree": bridge.get("degree", 0),
                "is_anchor": bridge.get("is_anchor", False),
                "incoming_edge_count": bridge.get("incoming_edge_count", 0),
                "distinct_parent_count": bridge.get("distinct_parent_count", 0),
                "anchor_balance_score": bridge.get("anchor_balance_score", 0),
                "separated_component_count": bridge.get("separated_component_count", 0),
                "separated_anchor_lemma_count": bridge.get("separated_anchor_lemma_count", 0),
                "separated_anchor_node_count": bridge.get("separated_anchor_node_count", 0),
                "separated_anchor_groups": bridge.get("separated_anchor_groups", []),
                "incident_edge_count": len(incident.get(bridge["node_id"], [])),
                "incident_edges_truncated": len(incident.get(bridge["node_id"], [])) > len(incident_rows),
                "incident_edges": [edge_summary(edge) for edge in incident_rows],
            })
        cases.append({
            "cluster_id": cluster["cluster_id"],
            "source_component_index": cluster["source_component_index"],
            "member_count": cluster["member_count"],
            "edge_count": cluster["edge_count"],
            "anchor_node_ids": cluster.get("anchor_node_ids", []),
            "anchor_lemmas": cluster.get("anchor_lemmas", []),
            "review_reasons": cluster.get("review_reasons", []),
            "triage_priority_score": cluster.get("triage_priority_score", 0),
            "max_anchor_balance_score": cluster.get("max_anchor_balance_score", 0),
            "balanced_anchor_bridge_count": cluster.get("balanced_anchor_bridge_count", 0),
            "multi_parent_balanced_anchor_bridge_count": cluster.get("multi_parent_balanced_anchor_bridge_count", 0),
            "bridge_cases": bridge_cases,
            "triage_only": True,
            "human_decision": "pending",
            "approved": False,
        })

    out = {
        "schema_version": 1,
        "generated_by": "scripts/build_word_family_boundary_case_studies.py",
        "policy": {
            "diagnostic_only": True,
            "structural_bridges_are_not_linguistic_proof": True,
            "source_edges_are_preserved_not_rewritten": True,
            "no_family_or_edge_decisions_are_approved": True,
        },
        "stats": {
            "clusters_with_balanced_bridge_hints": sum(
                c.get("max_anchor_balance_score", 0) >= 2
                for c in review.get("prioritized_clusters", [])
            ),
            "case_studies_emitted": len(cases),
            "bridge_cases_emitted": sum(len(c["bridge_cases"]) for c in cases),
            "incident_edge_records_emitted": sum(
                len(b["incident_edges"]) for c in cases for b in c["bridge_cases"]
            ),
        },
        "case_studies": cases,
    }
    a.out_json.parent.mkdir(parents=True, exist_ok=True)
    a.report.parent.mkdir(parents=True, exist_ok=True)
    a.out_json.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Word-family boundary case studies", "",
        "These are evidence-linked structural diagnostics, not family-boundary decisions. A bridge can expose a possible boundary, but it does not prove that the source relationships are wrong or that a family should be split.", "",
        "## Summary", "",
        f"- Clusters with balanced bridge hints: **{out['stats']['clusters_with_balanced_bridge_hints']:,}**",
        f"- Case studies emitted: **{out['stats']['case_studies_emitted']:,}**",
        f"- Bridge cases emitted: **{out['stats']['bridge_cases_emitted']:,}**",
        f"- Incident source-edge records shown: **{out['stats']['incident_edge_records_emitted']:,}**", "",
    ]
    for case in cases:
        lines += [
            f"## {case['cluster_id']}", "",
            f"- Members / edges: {case['member_count']:,} / {case['edge_count']:,}",
            f"- Boku anchors: {', '.join(case['anchor_node_ids']) or 'none'}",
            f"- Priority score: {case['triage_priority_score']}; maximum anchor balance: {case['max_anchor_balance_score']}",
            f"- Review reasons: {', '.join(case['review_reasons']) or 'structural review'}", "",
        ]
        for bridge in case["bridge_cases"]:
            lines += [
                f"### Bridge `{bridge['node_id']}`",
                f"- Degree: {bridge['degree']}; incoming edges: {bridge['incoming_edge_count']}; distinct parents: {bridge['distinct_parent_count']}",
                f"- Anchor balance: {bridge['anchor_balance_score']}; separated components: {bridge['separated_component_count']}",
                f"- POS-specific anchor groups: {' / '.join('[' + ', '.join(group) + ']' for group in bridge['separated_anchor_groups'])}",
                f"- Incident source edges shown: {len(bridge['incident_edges'])} of {bridge['incident_edge_count']}",
                "", "| Edge | Relationship | Morpheme | Source rows | Validation warnings |", "|---|---|---|---|---|",
            ]
            for edge in bridge["incident_edges"]:
                ev = edge.get("source_evidence", {})
                val = edge.get("validation", {})
                lines.append(
                    f"| `{edge['edge_id']}` | {edge['source_node_id']} → {edge['target_node_id']} | {edge.get('morpheme','')} | {', '.join(map(str, ev.get('source_rows', [])))} | {', '.join(val.get('review_reasons', []))} |"
                )
            lines.append("")
    a.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
