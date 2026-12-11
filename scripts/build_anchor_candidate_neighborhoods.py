#!/usr/bin/env python3
"""Build non-approved, anchor-centred and source-root candidate neighborhoods."""
import argparse
import json
from collections import Counter, defaultdict, deque
from pathlib import Path


def reachable_subgraph(cluster_id, start_id, adjacency, edges_by_cluster, other_anchor_ids):
    reached = {start_id}
    queue = deque([start_id])
    while queue:
        current = queue.popleft()
        for target_id, _edge_id in adjacency.get((cluster_id, current), []):
            if target_id not in reached:
                reached.add(target_id)
                queue.append(target_id)
    candidate_members = sorted(reached - {start_id})
    candidate_edges = [
        edge for edge in edges_by_cluster.get(cluster_id, [])
        if edge.get("source_node_id") in reached and edge.get("target_node_id") in reached
    ]
    review_reasons = Counter(
        reason for edge in candidate_edges
        for reason in edge.get("validation", {}).get("review_reasons", [])
    )
    return {
        "reachable_node_ids": sorted(reached),
        "candidate_member_node_ids": candidate_members,
        "candidate_edge_ids": sorted({edge["edge_id"] for edge in candidate_edges}),
        "reachable_other_boku_anchor_node_ids": sorted((reached & other_anchor_ids) - {start_id}),
        "review_reason_counts": dict(sorted(review_reasons.items())),
    }


def build(graph):
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    clusters = graph.get("exploratory_clusters", [])
    anchors_by_cluster = defaultdict(list)
    cluster_members = {}
    cluster_records = {}
    node_cluster_ids = defaultdict(list)
    for cluster in clusters:
        cluster_id = cluster["cluster_id"]
        members = set(cluster.get("member_node_ids", []))
        cluster_members[cluster_id] = members
        cluster_records[cluster_id] = cluster
        for node_id in members:
            node_cluster_ids[node_id].append(cluster_id)
        for node_id in members:
            node = nodes.get(node_id)
            if node and node.get("boku_status") == "in_boku_vocabulary" and not node.get("placeholder"):
                anchors_by_cluster[cluster_id].append(node_id)

    adjacency = defaultdict(list)
    edges_by_cluster = defaultdict(list)
    indegree = Counter()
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
        indegree[(cluster_id, target_id)] += 1

    anchor_records = []
    anchor_memberships = defaultdict(list)
    for cluster_id, anchor_ids in anchors_by_cluster.items():
        cluster = cluster_records[cluster_id]
        cluster_anchors = sorted(set(anchor_ids))
        anchor_set = set(cluster_anchors)
        for anchor_id in cluster_anchors:
            neighborhood = reachable_subgraph(cluster_id, anchor_id, adjacency, edges_by_cluster, anchor_set)
            for node_id in neighborhood["candidate_member_node_ids"]:
                anchor_memberships[node_id].append(anchor_id)
            anchor_records.append({
                "anchor_node_id": anchor_id,
                "anchor_lemma": nodes[anchor_id].get("lemma"),
                "anchor_pos": nodes[anchor_id].get("pos"),
                "cluster_id": cluster_id,
                "source_component_index": cluster.get("source_component_index"),
                "cluster_member_count": cluster.get("member_count", len(cluster_members[cluster_id])),
                "cluster_anchor_node_ids": cluster_anchors,
                **neighborhood,
                "human_decision": "pending",
                "approved": False,
            })

    source_root_records = []
    root_memberships = defaultdict(list)
    clusters_without_boku_anchors = 0
    clusters_without_source_roots = 0
    for cluster_id, members in cluster_members.items():
        cluster = cluster_records[cluster_id]
        cluster_anchors = set(anchors_by_cluster.get(cluster_id, []))
        if not cluster_anchors:
            clusters_without_boku_anchors += 1
        roots = sorted(
            node_id for node_id in members
            if node_id in nodes
            and not nodes[node_id].get("placeholder")
            and nodes[node_id].get("boku_status") != "in_boku_vocabulary"
            and indegree[(cluster_id, node_id)] == 0
        )
        if not roots:
            clusters_without_source_roots += 1
        for root_id in roots:
            neighborhood = reachable_subgraph(cluster_id, root_id, adjacency, edges_by_cluster, cluster_anchors)
            for node_id in neighborhood["candidate_member_node_ids"]:
                root_memberships[node_id].append(root_id)
            lexical = nodes[root_id].get("lexical_evidence", {})
            source_root_records.append({
                "source_root_candidate_node_id": root_id,
                "lemma": nodes[root_id].get("lemma"),
                "pos": nodes[root_id].get("pos"),
                "boku_status": nodes[root_id].get("boku_status"),
                "lexical_evidence": {
                    "scowl_attested": lexical.get("scowl_attested"),
                    "wordnet_pos": lexical.get("wordnet_pos", []),
                    "morphynet_pos": lexical.get("morphynet_pos", []),
                    "validation_status": lexical.get("validation_status"),
                    "review_required": lexical.get("review_required"),
                    "review_reasons": lexical.get("review_reasons", []),
                },
                "cluster_id": cluster_id,
                "source_component_index": cluster.get("source_component_index"),
                "selection_basis": "zero_incoming_within_cluster_edges_in_this_source_snapshot",
                **neighborhood,
                "human_decision": "pending",
                "approved": False,
            })

    anchor_covered_ids = set(anchor_memberships)
    anchor_covered_ids.update(item["anchor_node_id"] for item in anchor_records)
    root_covered_ids = set(root_memberships)
    root_covered_ids.update(item["source_root_candidate_node_id"] for item in source_root_records)
    source_node_ids = {
        node_id for node_id, node in nodes.items()
        if node.get("boku_status") == "source_attested_not_in_boku" and not node.get("placeholder")
    }
    uncovered_ids = source_node_ids - anchor_covered_ids - root_covered_ids
    uncovered_source_nodes = []
    known_cycle_edge_ids = set(graph.get("cycle_edge_ids", []))
    for node_id in uncovered_ids:
        node = nodes[node_id]
        cluster_ids = sorted(node_cluster_ids.get(node_id, node.get("exploratory_cluster_ids", [])))
        incoming_ids, outgoing_ids = [], []
        incident_edges = []
        for cluster_id in cluster_ids:
            for edge in edges_by_cluster.get(cluster_id, []):
                if edge.get("target_node_id") == node_id:
                    incoming_ids.append(edge["edge_id"])
                    incident_edges.append(edge)
                if edge.get("source_node_id") == node_id:
                    outgoing_ids.append(edge["edge_id"])
                    incident_edges.append(edge)
        incident_edge_ids = {edge["edge_id"] for edge in incident_edges}
        local_cycle_ids = sorted(incident_edge_ids & known_cycle_edge_ids)
        edge_review_reasons = Counter(
            reason for edge in incident_edges
            for reason in edge.get("validation", {}).get("review_reasons", [])
        )
        lexical = node.get("lexical_evidence", {})
        uncovered_source_nodes.append({
            "node_id": node_id, "lemma": node.get("lemma"), "pos": node.get("pos"),
            "cluster_ids": cluster_ids,
            "incoming_within_cluster_edge_ids": sorted(set(incoming_ids)),
            "outgoing_within_cluster_edge_ids": sorted(set(outgoing_ids)),
            "cycle_edge_ids": local_cycle_ids,
            "cycle_candidate": bool(local_cycle_ids),
            "edge_review_reason_counts": dict(sorted(edge_review_reasons.items())),
            "validation_status": lexical.get("validation_status"),
            "review_reasons": lexical.get("review_reasons", []),
            "human_decision": "pending",
        })
    uncovered_source_nodes.sort(key=lambda item: (item["lemma"] or "", item["pos"] or "", item["node_id"]))

    shared = [
        {"node_id": node_id, "lemma": nodes[node_id].get("lemma"), "pos": nodes[node_id].get("pos"),
         "boku_status": nodes[node_id].get("boku_status"), "reachable_from_anchor_node_ids": sorted(set(anchor_ids))}
        for node_id, anchor_ids in anchor_memberships.items() if len(set(anchor_ids)) > 1
    ]
    shared.sort(key=lambda item: (-len(item["reachable_from_anchor_node_ids"]), item["lemma"] or "", item["node_id"]))
    anchor_records.sort(key=lambda item: (-len(item["candidate_member_node_ids"]), item["anchor_lemma"] or "", item["anchor_node_id"]))
    source_root_records.sort(key=lambda item: (-len(item["candidate_member_node_ids"]), item["lemma"] or "", item["source_root_candidate_node_id"]))
    source_root_validation_status_counts = Counter(
        item["lexical_evidence"].get("validation_status") or "unknown"
        for item in source_root_records
    )
    return {
        "schema_version": 2,
        "generated_by": "scripts/build_anchor_candidate_neighborhoods.py",
        "policy": {
            "candidate_neighborhoods_not_approved_families": True,
            "only_directed_source_edges_are_traversed": True,
            "cross_cluster_edges_are_excluded": True,
            "shared_descendants_are_preserved_not_forced_into_one_family": True,
            "source_roots_are_snapshot_based_candidates_not_etymological_conclusions": True,
            "inflection_warnings_are_retained_for_review": True,
            "no_relationships_are_created_from_spelling_similarity": True,
            "no_edges_or_families_are_approved": True,
            "human_decision_required_before_learner_facing_use": True,
        },
        "stats": {
            "boku_anchor_neighborhoods": len(anchor_records),
            "boku_anchors_with_descendants": sum(bool(item["candidate_member_node_ids"]) for item in anchor_records),
            "clusters_with_boku_anchors": len(anchors_by_cluster),
            "clusters_with_multiple_boku_anchors": sum(len(set(ids)) > 1 for ids in anchors_by_cluster.values()),
            "candidate_member_memberships_from_boku_anchors": sum(len(item["candidate_member_node_ids"]) for item in anchor_records),
            "unique_candidate_members_from_boku_anchors": len(anchor_memberships),
            "candidate_members_reachable_from_multiple_boku_anchors": len(shared),
            "candidate_edge_memberships_from_boku_anchors": sum(len(item["candidate_edge_ids"]) for item in anchor_records),
            "clusters_without_boku_anchors": clusters_without_boku_anchors,
            "source_root_candidate_neighborhoods": len(source_root_records),
            "source_root_candidates_in_clusters_without_boku_anchors": sum(
                not anchors_by_cluster.get(item["cluster_id"]) for item in source_root_records
            ),
            "clusters_without_source_root_candidates": clusters_without_source_roots,
            "candidate_member_memberships_from_source_roots": sum(len(item["candidate_member_node_ids"]) for item in source_root_records),
            "unique_candidate_members_from_source_roots": len(root_memberships),
            "source_nodes_covered_by_anchor_or_root_neighborhoods": len(source_node_ids & (anchor_covered_ids | root_covered_ids)),
            "source_nodes_not_covered_by_anchor_or_root_neighborhoods": len(uncovered_source_nodes),
            "candidate_edge_memberships_from_source_roots": sum(len(item["candidate_edge_ids"]) for item in source_root_records),
            "approved_neighborhoods": 0,
            "pending_neighborhoods": len(anchor_records) + len(source_root_records),
        },
        "anchor_neighborhoods": anchor_records,
        "source_root_neighborhoods": source_root_records,
        "source_root_validation_status_counts": dict(sorted(source_root_validation_status_counts.items())),
        "shared_candidate_members": shared,
        "uncovered_source_nodes": uncovered_source_nodes,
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
    lines += ["", "## Largest existing-Boku anchor neighborhoods", "",
              "| Anchor | POS | Cluster | Candidate members | Candidate edges | Other reachable Boku anchors | Review warnings |",
              "|---|---|---|---:|---:|---|---|"]
    for item in result["anchor_neighborhoods"][:250]:
        lines.append("| {} | {} | `{}` | {} | {} | {} | {} |".format(
            item["anchor_lemma"], item["anchor_pos"], item["cluster_id"],
            len(item["candidate_member_node_ids"]), len(item["candidate_edge_ids"]),
            ", ".join(item["reachable_other_boku_anchor_node_ids"]) or "none",
            ", ".join(item["review_reason_counts"].keys()) or "none"))
    lines += ["", "## Source-root lexical cross-check", "",
              "| Validation status | Candidate roots |", "|---|---:|"]
    for status, count in result["source_root_validation_status_counts"].items():
        lines.append(f"| {status} | {count:,} |")
    lines += ["", "## Source-root candidate neighborhoods", "",
              "These are non-Boku source-attested candidate nodes with no incoming within-cluster edge in the current source snapshot. This does not establish historical or etymological root status.", "",
              "| Candidate base | POS | Lexical validation | Cluster | Candidate members | Candidate edges | Reachable Boku anchors | Review warnings |",
              "|---|---|---|---|---:|---:|---|---|"]
    for item in result["source_root_neighborhoods"][:250]:
        lines.append("| {} | {} | {} | `{}` | {} | {} | {} | {} |".format(
            item["lemma"], item["pos"], item["lexical_evidence"].get("validation_status") or "unknown",
            item["cluster_id"], len(item["candidate_member_node_ids"]), len(item["candidate_edge_ids"]),
            ", ".join(item["reachable_other_boku_anchor_node_ids"]) or "none",
            ", ".join(item["review_reason_counts"].keys()) or "none"))
    lines += ["", "## Source nodes not reached from any Boku anchor or source-root candidate", "",
              "These source-attested candidate nodes are not reachable from the current directed neighborhoods. They are preserved with their local edge IDs for cycle and directionality review; they are not silently discarded.", "",
              "| Node | POS | Clusters | Incoming | Outgoing | Cycle edges | Edge warnings | Validation |",
              "|---|---|---|---:|---:|---:|---|---|"]
    for item in result["uncovered_source_nodes"]:
        lines.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            item["lemma"], item["pos"], ", ".join(item["cluster_ids"]),
            len(item["incoming_within_cluster_edge_ids"]), len(item["outgoing_within_cluster_edge_ids"]),
            len(item["cycle_edge_ids"]), ", ".join(item["edge_review_reason_counts"].keys()) or "none",
            item["validation_status"] or "unknown"))
    lines += ["", "## Shared candidate members", "",
              "These lexical nodes are reachable from more than one Boku anchor within the same exploratory cluster. This is an overlap signal, not proof that the anchors belong to one family.", "",
              "| Member | POS | Reachable from anchors |", "|---|---|---|"]
    for item in result["shared_candidate_members"][:500]:
        lines.append("| {} | {} | {} |".format(
            item["lemma"], item["pos"], ", ".join(item["reachable_from_anchor_node_ids"])))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
