#!/usr/bin/env python3
"""Find directed alternative paths for connectivity-quarantined source edges.

Alternative paths are supporting structural context, not proof that a direct
edge is valid. All source edges and their provenance remain unchanged.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

EXCLUDED = {
    "cross_cluster_review", "intra_cluster_quarantined_review",
    "cluster_assignment_unresolved_review"
}


def edge_profile(edge):
    return {key: edge.get(key) for key in (
        "edge_id", "source_node_id", "target_node_id", "source_lemma", "target_lemma",
        "source_pos", "target_pos", "relation_kind", "morpheme_type", "morpheme",
        "source_evidence", "validation", "partition_status", "review_status", "approved"
    )}


def find_paths(source, target, adjacency, excluded_edge_id, max_hops=3, max_paths=5):
    found = []
    stack = [(source, [], {source})]
    while stack and len(found) < max_paths:
        node, path, seen = stack.pop()
        if len(path) >= max_hops:
            continue
        for edge in reversed(adjacency.get(node, [])):
            if edge.get("edge_id") == excluded_edge_id:
                continue
            next_node = edge.get("target_node_id")
            if not next_node or next_node in seen:
                continue
            next_path = path + [edge]
            if next_node == target:
                found.append(next_path)
                if len(found) >= max_paths:
                    break
            else:
                stack.append((next_node, next_path, seen | {next_node}))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-quarantined-edge-paths.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-quarantined-edge-paths.md"))
    parser.add_argument("--max-hops", type=int, default=3)
    parser.add_argument("--max-paths-per-edge", type=int, default=5)
    args = parser.parse_args()

    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    adjacency = defaultdict(list)
    for edge in graph.get("edges", []):
        if edge.get("partition_status") in EXCLUDED:
            continue
        adjacency[edge.get("source_node_id")].append(edge)
    for source in adjacency:
        adjacency[source].sort(key=lambda e: (e.get("target_node_id", ""), e.get("edge_id", "")))

    quarantined = [e for e in graph.get("edges", [])
                   if e.get("partition_status") == "intra_cluster_quarantined_review"]
    records = []
    for edge in sorted(quarantined, key=lambda e: e.get("edge_id", "")):
        paths = find_paths(edge.get("source_node_id"), edge.get("target_node_id"),
                           adjacency, edge.get("edge_id"), args.max_hops,
                           args.max_paths_per_edge)
        records.append({
            "edge_id": edge.get("edge_id"),
            "source_node_id": edge.get("source_node_id"),
            "target_node_id": edge.get("target_node_id"),
            "source_lemma": edge.get("source_lemma"),
            "target_lemma": edge.get("target_lemma"),
            "source_pos": edge.get("source_pos"),
            "target_pos": edge.get("target_pos"),
            "morpheme_type": edge.get("morpheme_type"),
            "morpheme": edge.get("morpheme"),
            "surface_form_triage": edge.get("surface_form_triage", {}),
            "original_edge": edge_profile(edge),
            "alternative_path_count": len(paths),
            "alternative_paths": [[edge_profile(item) for item in path] for path in paths],
            "path_search_max_hops": args.max_hops,
            "human_decision": "pending",
            "approved": False,
        })

    stats = {
        "quarantined_edges_reviewed": len(records),
        "edges_with_alternative_directed_paths": sum(bool(x["alternative_paths"]) for x in records),
        "edges_without_alternative_directed_paths": sum(not x["alternative_paths"] for x in records),
        "alternative_paths_found": sum(x["alternative_path_count"] for x in records),
        "max_hops": args.max_hops,
        "max_paths_per_edge": args.max_paths_per_edge,
    }
    output = {
        "schema_version": 1,
        "generated_by": "scripts/audit_quarantined_edge_alternate_paths.py",
        "policy": {
            "diagnostic_only": True,
            "alternative_path_does_not_approve_quarantined_edge": True,
            "no_path_found_does_not_reject_quarantined_edge": True,
            "paths_follow_original_directed_edges": True,
            "source_provenance_is_preserved": True,
            "quarantined_edges_are_not_deleted_or_rewritten": True,
        },
        "stats": stats,
        "edges": records,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Quarantined edge alternate-path audit", "",
             "Directed alternate paths provide context only. They do not approve the quarantined direct edge. No path found is not proof of an invalid relationship.", "",
             "## Summary", ""]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in stats.items())
    for item in records:
        original = item["original_edge"]
        evidence = original.get("source_evidence", {})
        validation = original.get("validation", {})
        lines += ["", f"## {item['source_lemma']} ({item['source_pos']}) → {item['target_lemma']} ({item['target_pos']})", "",
                  f"- Edge ID: `{item['edge_id']}`; source rows: {', '.join(map(str, evidence.get('source_rows', [])))}",
                  f"- Original relation: {item['morpheme_type']} `{item['morpheme']}`; dataset: {evidence.get('dataset', '')}; license: {evidence.get('license', '')}",
                  f"- Surface triage: {item['surface_form_triage'].get('category', 'unknown')}; validation flags: {', '.join(validation.get('review_reasons', [])) or 'none'}",
                  f"- Alternative directed paths: **{item['alternative_path_count']}**; human decision remains pending.", ""]
        for index, path in enumerate(item["alternative_paths"], 1):
            lines.append(f"### Alternative path {index}")
            for step in path:
                ev = step.get("source_evidence", {})
                lines.append("- {} ({}) → {} ({}) via {} `{}`; {} rows {}".format(
                    step.get("source_lemma", ""), step.get("source_pos", ""),
                    step.get("target_lemma", ""), step.get("target_pos", ""),
                    step.get("morpheme_type", ""), step.get("morpheme", ""),
                    ev.get("dataset", ""), ",".join(map(str, ev.get("source_rows", [])))))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
