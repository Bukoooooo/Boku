#!/usr/bin/env python3
"""Build non-approved, anchor-centred candidate neighborhoods from the directed graph."""
import argparse
import json
from collections import Counter, defaultdict, deque
from pathlib import Path

INFLECTION_REASONS = {
    "possible_inflection_or_comparative_suffix",
    "possible_inflectional_relationship",
}


def build(graph):
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    clusters = graph.get("exploratory_clusters", [])
    anchors_by_cluster = defaultdict(list)
    cluster_members = {}
    for cluster in clusters:
        cluster_id = cluster["cluster_id"]
        members = set(cluster.get("member_node_ids", []))
        cluster_members[cluster_id] = members
        for node_id in members:
            node = nodes.get(node_id)
            if node and node.get("boku_status") == "in_boku_vocabulary" and not node.get("placeholder"):
                anchors_by_cluster[cluster_id].append(node_id)

    adjacency = defaultdict(list)
    edges_by_cluster = defaultdict(list)
    for edge in graph.get("edges", []):
        if edge.get("partition_status") == "cross_cluster_review":
            continue
        component = edge.get("source_component_index")
        source_cluster = edge.get("source_cluster_index")
        target_cluster = edge.get("target_cluster_index")
        if component is None or source_cluster is None or source_cluster != target_cluster:
            continue
        cluster_id = "cluster:{}:{}".format(component, source_cluster)
        source_id, target_id = edge.get("source_node_id"), edge.get("target_node_id")
        if source_id not in cluster_members.get(cluster_id, set()) or target_id not in cluster_members.get(cluster_id, set()):
            continue
        if nodes.get(source_id, {}).get("placeholder") or nodes.get(target_id, {}).get("placeholder"):
            continue
        adjacency[(cluster_id, source_id)].append((target_id, edge["edge_id"]))
        edges_by_cluster[cluster_id].append(edge)

    anchor_records = []
    memberships = defaultdict(list)
    for cluster in clusters:
        cluster_id = cluster["cluster_id"]
        cluster_anchors = sorted(set(anchors_by_cluster.get(cluster_id, [])))
        if not cluster_anchors:
            continue
        anchor_set = set(cluster_anchors)
        for anchor_id in cluster_anchors:
            reached = {anchor_id}
            queue = deque([anchor_id])
            while queue:
                current = queue.popleft()
                for target_id, _edge_id in adjacency.get((cluster_id, current), []):
                    if target_id not in reached:
                        reached.add(target_id)
                        queue.append(target_id)
            reachable_anchors = sorted(reached & anchor_set)
            other_anchors = [node_id for node_id in reachable_anchors if node_id != anchor_id]
            candidate_members = sorted(reached - {anchor_id})
            candidate_edges = [
                edge for edge in edges_by_cluster.get(cluster_id, [])
                if edge.get("source_node_id") in reached and edge.get("target_node_id") in reached
            ]
            candidate_edge_ids = sorted({edge["edge_id"] for edge in candidate_edges})
            review_reasons = Counter(
                reason for edge in candidate_edges
                for reason in edge.get("validation", {}).get("review_reasons", [])
            )
            for node_id in candidate_members:
                memberships[node_id].append(anchor_id)
            anchor_records.append({
                "anchor_node_id": anchor_id,
                "anchor_lemma": nodes[anchor_id].get("lemma"),
                "anchor_pos": nodes[anchor_id].get("pos"),
                "cluster_id": cluster_id,
                "source_component_index": cluster.get("source_component_index"),
                "cluster_member_count": cluster.get("member_count", len(cluster_members[cluster_id])),
                "cluster_anchor_node_ids": cluster_anchors,
                "reachable_node_ids": sorted(reached),
                "candidate_member_node_ids": candidate_members,
                "reachable_other_boku_anchor_node_ids": other_anchors,
                "candidate_edge_ids": candidate_edge_ids,
                "review_reason_counts": dict(sorted(review_reasons.items())),
                "human_decision": "pending",
                "approved": False,
            })

    shared = [
        {"node_id": node_id, "lemma": nodes[node_id].get("lemma"), "pos": nodes[node_id].get("pos"),
         "boku_status": nodes[node_id].get("boku_status"), "reachable_from_anchor_node_ids": sorted(set(anchor_ids))}
        for node_id, anchor_ids in memberships.items() if len(set(anchor_ids)) > 1
    ]
    shared.sort(key=lambda item: (-len(item["reachable_from_anchor_node_ids"]), item["lemma"] or "", item["node_id"]))
    anchor_records.sort(key=lambda item: (-len(item["candidate_member_node_ids"]), item["anchor_lemma"] or "", item["anchor_node_id"]))
    return {
        "schema_version": 1,
        "generated_by": "scripts/build_anchor_candidate_neighborhoods.py",
        "policy": {
            "candidate_neighborhoods_not_approved_families": True,
            "only_directed_source_edges_are_traversed": True,
            "cross_cluster_edges_are_excluded": True,
            "shared_descendants_are_preserved_not_forced_into_one_family": True,
            "inflection_warnings_are_retained_for_review": True,
            "no_relationships_are_created_from_spelling_similarity": True,
            "no_edges_or_families_are_approved": True,
            "human_decision_required_before_learner_facing_use": True,
        },
        "stats": {
            "boku_anchor_nodes_with_cluster_membership": len(anchor_records),
            "anchors_with_descendants": sum(bool(item["candidate_member_node_ids"]) for item in anchor_records),
            "clusters_with_boku_anchors": len(anchors_by_cluster),
            "clusters_with_multiple_boku_anchors": sum(len(set(ids)) > 1 for ids in anchors_by_cluster.values()),
            "candidate_member_memberships": sum(len(item["candidate_member_node_ids"]) for item in anchor_records),
            "unique_candidate_members": len(memberships),
            "candidate_members_reachable_from_multiple_anchors": len(shared),
            "candidate_edge_memberships": sum(len(item["candidate_edge_ids"]) for item in anchor_records),
            "approved_neighborhoods": sum(item["approved"] for item in anchor_records),
            "pending_neighborhoods": sum(item["human_decision"] == "pending" for item in anchor_records),
        },
        "anchor_neighborhoods": anchor_records,
        "shared_candidate_members": shared,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-anchor-neighborhoods.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-anchor-neighborhoods.md"))
    args = parser.parse_args()
    result = build(json.loads(args.graph.read_text(encoding="utf-8")))
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Boku anchor-centred candidate neighborhoods", "",
        "Exploratory directed neighborhoods only. These are not approved families and must not be displayed as learner-facing family trees.", "",
        "## Summary", "",
    ]
    lines.extend(f"- {key.replace('_', ' ')}: **{value:,}**" for key, value in result["stats"].items())
    lines += ["", "## Largest anchor neighborhoods", "",
              "| Anchor | POS | Cluster | Candidate members | Candidate edges | Other reachable Boku anchors | Review warnings |",
              "|---|---|---|---:|---:|---|---|"]
    for item in result["anchor_neighborhoods"][:250]:
        lines.append("| {} | {} | `{}` | {} | {} | {} | {} |".format(
            item["anchor_lemma"], item["anchor_pos"], item["cluster_id"],
            len(item["candidate_member_node_ids"]), len(item["candidate_edge_ids"]),
            ", ".join(item["reachable_other_boku_anchor_node_ids"]) or "none",
            ", ".join(item["review_reason_counts"].keys()) or "none"))
    lines += ["", "## Shared candidate members", "",
              "These lexical nodes are reachable from more than one Boku anchor within the same exploratory cluster. This is an overlap signal, not proof that the anchors belong to one family.", "",
              "| Member | POS | Reachable from anchors |", "|---|---|---|"]
    for item in result["shared_candidate_members"][:500]:
        lines.append("| {} | {} | {} |".format(
            item["lemma"], item["pos"], ", ".join(item["reachable_from_anchor_node_ids"])))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
