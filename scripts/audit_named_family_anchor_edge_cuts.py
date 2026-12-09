#!/usr/bin/env python3
"""Find small undirected edge cuts between named-family anchors.

This is a structural review aid only. It preserves directed source edges and
provenance, does not infer linguistic relationships, and never approves edges.
"""
import argparse
import json
from collections import defaultdict, deque
from pathlib import Path

INF = 10**9


class Dinic:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, source, target, capacity):
        forward = [target, capacity, None]
        reverse = [source, 0, forward]
        forward[2] = reverse
        self.graph[source].append(forward)
        self.graph[target].append(reverse)

    def max_flow(self, source, sink, limit=4):
        total = 0
        while total < limit:
            level = {source: 0}
            queue = deque([source])
            while queue:
                node = queue.popleft()
                for edge in self.graph[node]:
                    if edge[1] > 0 and edge[0] not in level:
                        level[edge[0]] = level[node] + 1
                        queue.append(edge[0])
            if sink not in level:
                break
            cursor = defaultdict(int)

            def send(node, amount):
                if node == sink:
                    return amount
                edges = self.graph[node]
                while cursor[node] < len(edges):
                    edge = edges[cursor[node]]
                    if edge[1] > 0 and level.get(edge[0]) == level[node] + 1:
                        pushed = send(edge[0], min(amount, edge[1]))
                        if pushed:
                            edge[1] -= pushed
                            edge[2][1] += pushed
                            return pushed
                    cursor[node] += 1
                return 0

            while total < limit:
                pushed = send(source, limit - total)
                if not pushed:
                    break
                total += pushed
        reachable = {source}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            for edge in self.graph[node]:
                if edge[1] > 0 and edge[0] not in reachable:
                    reachable.add(edge[0])
                    queue.append(edge[0])
        return total, reachable


def edge_cut_for_pair(node_ids, edges, source_id, target_id, limit=4):
    flow = Dinic()
    for node_id in node_ids:
        flow.graph.setdefault(("node", node_id), [])
    edge_nodes = {}
    for index, edge in enumerate(edges):
        u, v = edge["source_node_id"], edge["target_node_id"]
        if u not in node_ids or v not in node_ids or u == v:
            continue
        edge_in, edge_out = ("edge-in", index), ("edge-out", index)
        edge_nodes[index] = edge
        flow.add_edge(("node", u), edge_in, INF)
        flow.add_edge(("node", v), edge_in, INF)
        flow.add_edge(edge_in, edge_out, 1)
        flow.add_edge(edge_out, ("node", u), INF)
        flow.add_edge(edge_out, ("node", v), INF)
    value, reachable = flow.max_flow(("node", source_id), ("node", target_id), limit)
    if value >= limit:
        return {"edge_connectivity_at_least": limit, "cut_edges": [], "cut_complete": False}
    cut = [edge for index, edge in edge_nodes.items()
           if ("edge-in", index) in reachable and ("edge-out", index) not in reachable]
    cut.sort(key=lambda e: e.get("edge_id", ""))
    return {"edge_connectivity": value, "cut_edges": cut, "cut_complete": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--seeds", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-anchor-edge-cuts.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-anchor-edge-cuts.md"))
    parser.add_argument("--max-cut-size", type=int, default=3)
    parser.add_argument("--max-pairs", type=int, default=5000)
    args = parser.parse_args()

    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    seeds = json.loads(args.seeds.read_text(encoding="utf-8"))
    nodes = {n["node_id"]: n for n in graph.get("nodes", [])}
    clusters = {c["cluster_id"]: c for c in graph.get("exploratory_clusters", [])}
    node_clusters = defaultdict(set)
    for node_id, node in nodes.items():
        for cluster_id in node.get("exploratory_cluster_ids", []):
            node_clusters[node_id].add(cluster_id)
    cluster_node_ids = defaultdict(set)
    for node_id, cluster_ids in node_clusters.items():
        for cluster_id in cluster_ids:
            cluster_node_ids[cluster_id].add(node_id)
    edges_by_cluster = defaultdict(list)
    excluded_statuses = {
        "cross_cluster_review", "intra_cluster_quarantined_review",
        "cluster_assignment_unresolved_review"
    }
    for edge in graph.get("edges", []):
        if edge.get("partition_status") in excluded_statuses:
            continue
        common_clusters = node_clusters.get(edge.get("source_node_id"), set()) & node_clusters.get(edge.get("target_node_id"), set())
        for cluster_id in common_clusters:
            edges_by_cluster[cluster_id].append(edge)

    cases = []
    disconnected_cases = []
    pair_count = 0
    disconnected_pairs = 0
    truncated_pairs = False
    named_cluster_ids = set()
    for family in seeds.get("families", []):
        expected = set(family.get("expected_lemmas", []))
        selected_clusters = set()
        for node_id, node in nodes.items():
            if node.get("lemma") in expected and node_clusters.get(node_id):
                selected_clusters.update(node_clusters[node_id])
        named_cluster_ids.update(selected_clusters)
        for cluster_id in sorted(selected_clusters):
            cluster = clusters[cluster_id]
            anchors = [nid for nid in cluster.get("anchor_node_ids", [])
                       if nid in nodes and nodes[nid].get("lemma") in expected]
            anchors = sorted(set(anchors))
            if len(anchors) < 2:
                continue
            cluster_edges = edges_by_cluster[cluster_id]
            for i, source_id in enumerate(anchors):
                for target_id in anchors[i + 1:]:
                    if pair_count >= max(0, args.max_pairs):
                        truncated_pairs = True
                        break
                    pair_count += 1
                    result = edge_cut_for_pair(cluster_node_ids[cluster_id],
                                               cluster_edges, source_id, target_id,
                                               limit=max(1, args.max_cut_size + 1))
                    if result.get("cut_complete") and result.get("edge_connectivity", 0) == 0:
                        disconnected_pairs += 1
                        disconnected_cases.append({
                            "family_id": family["family_id"], "cluster_id": cluster_id,
                            "source_anchor": source_id, "target_anchor": target_id,
                            "source_lemma": nodes[source_id].get("lemma"),
                            "target_lemma": nodes[target_id].get("lemma"),
                            "source_pos": nodes[source_id].get("pos"),
                            "target_pos": nodes[target_id].get("pos"),
                            "human_decision": "pending", "approved": False,
                        })
                        continue
                    if result.get("cut_complete") and result.get("edge_connectivity", 0) <= args.max_cut_size:
                        cases.append({
                            "family_id": family["family_id"], "cluster_id": cluster_id,
                            "source_anchor": source_id, "target_anchor": target_id,
                            "source_lemma": nodes[source_id].get("lemma"),
                            "target_lemma": nodes[target_id].get("lemma"),
                            "source_pos": nodes[source_id].get("pos"),
                            "target_pos": nodes[target_id].get("pos"),
                            "edge_connectivity": result["edge_connectivity"],
                            "cut_edges": [{
                                **cut_edge,
                                "source_placeholder": bool(nodes.get(cut_edge.get("source_node_id"), {}).get("placeholder", False)),
                                "target_placeholder": bool(nodes.get(cut_edge.get("target_node_id"), {}).get("placeholder", False)),
                            } for cut_edge in result["cut_edges"]],
                            "human_decision": "pending", "approved": False,
                        })
                if truncated_pairs:
                    break
            if truncated_pairs:
                break
        if truncated_pairs:
            break

    cases.sort(key=lambda x: (x["edge_connectivity"], x["family_id"], x["cluster_id"],
                              x["source_anchor"], x["target_anchor"]))
    stats = {
        "named_families_considered": len(seeds.get("families", [])),
        "anchor_pairs_examined": pair_count,
        "anchor_pairs_disconnected_in_exported_induced_graph": disconnected_pairs,
        "anchor_pairs_with_cut_at_or_below_threshold": len(cases),
        "one_edge_cuts": sum(c["edge_connectivity"] == 1 for c in cases),
        "two_edge_cuts": sum(c["edge_connectivity"] == 2 for c in cases),
        "three_edge_cuts": sum(c["edge_connectivity"] == 3 for c in cases),
        "cases_with_placeholder_cut_endpoints": sum(any(e.get("source_placeholder") or e.get("target_placeholder") for e in c["cut_edges"]) for c in cases),
        "unique_placeholder_nodes_in_named_family_clusters": len({
            nid for nid, cluster_ids in node_clusters.items()
            if nodes[nid].get("placeholder") and cluster_ids & named_cluster_ids
        }),
        "pair_scan_truncated": truncated_pairs,
        "max_cut_size": args.max_cut_size,
    }
    output = {
        "schema_version": 1,
        "generated_by": "scripts/audit_named_family_anchor_edge_cuts.py",
        "policy": {
            "diagnostic_only": True,
            "undirected_connectivity_is_not_a_directed_derivation_claim": True,
            "cut_edges_retain_original_direction_and_source_provenance": True,
            "structural_cuts_are_not_linguistic_proof": True,
            "no_edge_or_family_is_approved_or_rejected": True,
            "only_existing_graph_edges_are_examined": True,
        },
        "stats": stats,
        "cases": cases,
        "disconnected_anchor_pairs": disconnected_cases,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Named-family anchor edge-cut audit", "",
             "Structural diagnostics only. The undirected edge cut is not a directed derivation claim, linguistic proof, or family decision.",
             "Every cut edge below is an existing source-backed relationship, shown in its original direction with provenance retained.", "",
             "## Summary", ""]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" if isinstance(value, int) else f"- **{key.replace('_', ' ')}:** {value}"
                 for key, value in stats.items())
    lines += ["", "## Anchor pairs disconnected in the exported induced graph", "",
              "These pairs are not edge cuts. They indicate that two expected Boku anchors assigned to the same exploratory cluster are not connected by the exported internal edge set. Investigate graph membership, edge export, and anchor assignment before interpreting family structure.", "",
              "| Family | Cluster | Anchor A | Anchor B |", "|---|---|---|---|"]
    for item in disconnected_cases:
        lines.append(f"| {item['family_id']} | {item['cluster_id']} | {item['source_anchor']} | {item['target_anchor']} |")
    for case in cases:
        lines += ["", f"## {case['family_id']} / {case['cluster_id']}", "",
                  f"- Anchor pair: `{case['source_anchor']}` → `{case['target_anchor']}`",
                  f"- Undirected edge connectivity: **{case['edge_connectivity']}**",
                  "- Human decision: pending; no approval is implied.", "",
                  "| Edge ID | Original directed relationship | POS | Relation | Morpheme | Dataset | Source rows | License | Validation flags |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for edge in case["cut_edges"]:
            ev = edge.get("source_evidence", {})
            val = edge.get("validation", {})
            lines.append("| {} | {} → {} | {} → {} | {} | {} | {} | {} | {} | {} |".format(
                edge.get("edge_id", ""), edge.get("source_lemma", ""), edge.get("target_lemma", ""),
                edge.get("source_pos", ""), edge.get("target_pos", ""), edge.get("relation_kind", ""),
                edge.get("morpheme", ""), ev.get("dataset", ""), ", ".join(map(str, ev.get("source_rows", []))),
                ev.get("license", ""), ", ".join(val.get("review_reasons", []))))
            if edge.get("source_placeholder") or edge.get("target_placeholder"):
                lines.append("  - **Placeholder endpoint warning:** this structural cut touches an unresolved POS/lexical placeholder; it is not a validated lexical bridge.")
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
