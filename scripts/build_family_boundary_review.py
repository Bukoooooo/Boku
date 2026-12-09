#!/usr/bin/env python3
"""Build prioritized, diagnostic-only word-family boundary review queues."""
import argparse
import json
from pathlib import Path

TRIAGE = {
    "large_cluster_needs_family_boundary_review": 5,
    "multiple_boku_base_candidates_need_review": 4,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-boundary-review.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-boundary-review.md"))
    args = parser.parse_args()
    graph = json.loads(args.graph.read_text(encoding="utf-8"))

    components = {item["source_component_index"]: item for item in graph.get("source_components", [])}
    details = {item["cluster_id"]: item for item in graph.get("cluster_review_details", [])}
    clusters = []
    for cluster in graph.get("exploratory_clusters", []):
        reasons = cluster.get("review_reasons", [])
        detail = details.get(cluster["cluster_id"], {})
        bridge_details = detail.get("anchor_separating_bridge_nodes", [])
        max_balance = max((item.get("anchor_balance_score", 0) for item in bridge_details), default=0)
        balanced_count = sum(item.get("anchor_balance_score", 0) >= 2 for item in bridge_details)
        multi_parent_balanced_count = sum(
            item.get("anchor_balance_score", 0) >= 2 and item.get("distinct_parent_count", 0) > 1
            for item in bridge_details
        )
        score = sum(TRIAGE.get(reason, 1) for reason in reasons)
        score += min(6, 2 * max_balance)
        score += min(2, balanced_count // 3)
        score += min(2, multi_parent_balanced_count)
        clusters.append({
            "cluster_id": cluster["cluster_id"],
            "source_component_index": cluster["source_component_index"],
            "source_cluster_index": cluster.get("source_cluster_index"),
            "member_count": cluster.get("member_count", len(cluster.get("member_node_ids", []))),
            "edge_count": len(cluster.get("edge_ids", [])),
            "anchor_node_ids": cluster.get("anchor_node_ids", []),
            "anchor_lemmas": cluster.get("anchor_lemmas", []),
            "member_node_ids": cluster.get("member_node_ids", []),
            "edge_ids": cluster.get("edge_ids", []),
            "review_reasons": reasons,
            "potential_bridge_node_ids": [item.get("node_id") for item in detail.get("potential_bridge_nodes", [])],
            "anchor_separating_bridge_node_ids": [item.get("node_id") for item in bridge_details],
            "anchor_separating_bridge_details": bridge_details,
            "max_anchor_balance_score": max_balance,
            "balanced_anchor_bridge_count": balanced_count,
            "multi_parent_balanced_anchor_bridge_count": multi_parent_balanced_count,
            "multi_parent_anchor_bridge_node_ids": [
                item.get("node_id") for item in detail.get("multi_parent_anchor_bridge_nodes", [])
            ],
            "multi_parent_anchor_bridge_details": detail.get("multi_parent_anchor_bridge_nodes", []),
            "triage_priority_score": score,
            "triage_only": True,
            "boundary_status": "needs_human_review",
            "approved": False,
        })

    clusters.sort(key=lambda item: (-item["triage_priority_score"], -item["member_count"], item["cluster_id"]))
    edges = graph.get("edges", [])
    cross = [
        {**edge, "triage_only": True, "human_decision": "pending", "approved": False}
        for edge in edges if edge.get("partition_status") == "cross_cluster_review"
    ]
    intra = [
        {**edge, "triage_only": True, "human_decision": "pending", "approved": False}
        for edge in edges if edge.get("partition_status") == "intra_cluster_quarantined_review"
    ]
    unresolved = [
        {**edge, "triage_only": True, "human_decision": "pending", "approved": False}
        for edge in edges if edge.get("partition_status") == "cluster_assignment_unresolved_review"
    ]

    edge_sort = lambda edge: (
        edge.get("surface_form_triage", {}).get("category", ""),
        edge.get("source_lemma", ""),
        edge.get("target_lemma", ""),
        edge["edge_id"],
    )
    cross.sort(key=edge_sort)
    intra.sort(key=edge_sort)
    unresolved.sort(key=edge_sort)

    split = []
    for component_id, component in components.items():
        if len(component.get("cluster_ids", [])) < 2:
            continue
        split.append({
            "source_component_index": component_id,
            "source_base_candidates": component.get("source_base_candidates", []),
            "cluster_ids": component.get("cluster_ids", []),
            "cross_cluster_edge_ids": component.get("cross_cluster_edge_ids", []),
            "intra_cluster_quarantined_edge_ids": component.get("intra_cluster_quarantined_edge_ids", []),
            "unresolved_cluster_assignment_edge_ids": component.get("unresolved_cluster_assignment_edge_ids", []),
            "quarantined_edge_ids": component.get("quarantined_edge_ids", []),
            "boundary_status": "needs_human_review",
            "triage_only": True,
            "approved": False,
        })
    split.sort(key=lambda item: (-len(item["cluster_ids"]), item["source_component_index"]))

    stats = {
        "clusters_prioritized": len(clusters),
        "split_source_components": len(split),
        "cross_cluster_edges": len(cross),
        "intra_cluster_quarantined_edges": len(intra),
        "unresolved_cluster_assignment_edges": len(unresolved),
        "connectivity_excluded_edges": len(cross) + len(intra) + len(unresolved),
        "clusters_with_anchor_separating_bridges": sum(bool(item["anchor_separating_bridge_node_ids"]) for item in clusters),
        "clusters_with_multi_parent_anchor_bridges": sum(bool(item["multi_parent_anchor_bridge_node_ids"]) for item in clusters),
    }
    output = {
        "schema_version": 2,
        "generated_by": "scripts/build_family_boundary_review.py",
        "policy": {
            "diagnostic_only": True,
            "heuristics_are_not_linguistic_evidence": True,
            "no_edges_approved_or_rejected": True,
            "no_families_approved": True,
            "intra_cluster_quarantined_edges_are_not_family_boundary_proposals": True,
            "all_connectivity_excluded_edges_remain_reviewable": True,
        },
        "stats": stats,
        "prioritized_clusters": clusters,
        "split_source_components": split,
        "cross_cluster_edges": cross,
        "intra_cluster_quarantined_edges": intra,
        "unresolved_cluster_assignment_edges": unresolved,
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Word-family boundary review queue", "",
        "Diagnostic prioritization only. No heuristic is proof of a family boundary. No edge or family is approved or rejected.", "",
        "## Summary", "",
    ]
    lines += [f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in stats.items()]
    lines += [
        "", "## Highest-priority clusters", "",
        "| Cluster | Members | Edges | Anchors | Max balance | Balanced bridges | Bridge hints | Reasons |",
        "|---|---:|---:|---|---:|---:|---:|---|",
    ]
    for cluster in clusters[:250]:
        lines.append(
            f"| {cluster['cluster_id']} | {cluster['member_count']} | {cluster['edge_count']} | "
            f"{', '.join(cluster['anchor_lemmas']) or 'none'} | {cluster['max_anchor_balance_score']} | "
            f"{cluster['balanced_anchor_bridge_count']} | {len(cluster['anchor_separating_bridge_node_ids'])} | "
            f"{', '.join(cluster['review_reasons']) or 'structural review'} |"
        )

    lines += [
        "", "## Anchor-separating bridge samples", "",
        "| Cluster | Bridge node | Incoming parents | Separated components | Anchor groups after removal |",
        "|---|---|---:|---:|---|",
    ]
    for cluster in clusters[:250]:
        for bridge in cluster["anchor_separating_bridge_details"][:2]:
            groups = " / ".join(", ".join(group) for group in bridge.get("separated_anchor_groups", [])[:4])
            lines.append(
                f"| {cluster['cluster_id']} | {bridge.get('node_id')} | {bridge.get('distinct_parent_count', 0)} | "
                f"{bridge.get('separated_component_count', 0)} | {groups} |"
            )

    lines += [
        "", "## Split source components", "",
        "| Component | Cluster count | Clusters | True cross-cluster edges | Intra-cluster quarantined |",
        "|---:|---:|---|---:|---:|",
    ]
    for component in split:
        lines.append(
            f"| {component['source_component_index']} | {len(component['cluster_ids'])} | "
            f"{', '.join(component['cluster_ids'])} | {len(component['cross_cluster_edge_ids'])} | "
            f"{len(component['intra_cluster_quarantined_edge_ids'])} |"
        )

    def append_edge_section(title, items):
        lines.extend([
            "", f"## {title}", "",
            "| Edge ID | Relationship | POS | Morpheme | Surface triage | Source rows | Validation warnings |",
            "|---|---|---|---|---|---|---|",
        ])
        for edge in items:
            evidence = edge.get("source_evidence", {})
            triage = edge.get("surface_form_triage", {})
            validation = edge.get("validation", {})
            lines.append(
                f"| {edge['edge_id']} | {edge.get('source_lemma')} → {edge.get('target_lemma')} | "
                f"{edge.get('source_pos')} → {edge.get('target_pos')} | {edge.get('morpheme', '')} | "
                f"{triage.get('category', 'unclassified')} | {', '.join(map(str, evidence.get('source_rows', [])))} | "
                f"{', '.join(validation.get('review_reasons', []))} |"
            )

    append_edge_section("True cross-cluster edge triage", cross)
    append_edge_section("Intra-cluster quarantined links (not family-boundary proposals)", intra)
    append_edge_section("Unresolved cluster-assignment links", unresolved)
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
