#!/usr/bin/env python3
"""Partition exploratory word-family graphs without approving final families.

Only edges already flagged for a prefix/base-form shape mismatch are kept out of
connectivity. They remain in the output as unresolved cross-cluster links.
All directed source evidence is preserved.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

CUT_REASON = "prefix_relation_base_not_found_in_target"


class UnionFind:
    def __init__(self, values):
        self.parent = {value: value for value in values}

    def find(self, value):
        if self.parent[value] != value:
            self.parent[value] = self.find(self.parent[value])
        return self.parent[value]

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a != b:
            self.parent[max(a, b)] = min(a, b)


def edge_key(edge):
    return (edge.get("source"), edge.get("target"), edge.get("type"),
            edge.get("morpheme", ""), tuple(edge.get("source_rows", [])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", required=True, type=Path)
    parser.add_argument("--validation", required=True, type=Path)
    parser.add_argument("--out", type=Path, default=Path("build/word-family-graph-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-graph-audit.md"))
    args = parser.parse_args()

    candidate_data = json.loads(args.candidates.read_text(encoding="utf-8"))
    validation_data = json.loads(args.validation.read_text(encoding="utf-8"))
    validation_groups = validation_data.get("groups", [])
    output_groups, stats = [], Counter()

    for group_index, group in enumerate(candidate_data.get("groups", [])):
        members = group.get("members", [])
        words = [member["word"] for member in members]
        uf = UnionFind(words)
        val_group = validation_groups[group_index] if group_index < len(validation_groups) else {}
        val_edges = {edge_key(edge): edge for edge in val_group.get("relationships", [])}
        val_members = {member.get("word"): member for member in val_group.get("members", [])}
        kept_edges, quarantined_edges = [], []

        for edge in group.get("relationships", []):
            validated = val_edges.get(edge_key(edge), {})
            validation_summary = {
                "status": validated.get("validation_status"),
                "review_required": validated.get("review_required", True),
                "review_reasons": validated.get("review_reasons", []),
            }
            if CUT_REASON in validation_summary["review_reasons"]:
                quarantined_edges.append({
                    **edge, "validation": validation_summary,
                    "partition_reason": CUT_REASON, "connectivity_excluded": True,
                })
                continue
            uf.union(edge["source"], edge["target"])
            kept_edges.append({**edge, "validation": validation_summary})

        clusters = defaultdict(set)
        for word in words:
            clusters[uf.find(word)].add(word)
        cluster_records, word_to_cluster = [], {}

        ordered_clusters = sorted(clusters.values(), key=lambda values: min(values))
        for cluster_index, cluster_words in enumerate(ordered_clusters):
            cluster_members = [
                {**member, "lexical_validation": val_members.get(member["word"], {})}
                for member in members if member["word"] in cluster_words
            ]
            anchors = sorted(set(group.get("base_candidates", [])) & cluster_words)
            cluster_edges = [
                edge for edge in kept_edges
                if edge["source"] in cluster_words and edge["target"] in cluster_words
            ]
            degree = Counter()
            for edge in cluster_edges:
                degree[edge["source"]] += 1
                degree[edge["target"]] += 1
            hubs = [{"word": word, "degree": count}
                    for word, count in degree.most_common(10) if count >= 8]
            reasons = []
            if len(cluster_words) > 100:
                reasons.append("large_cluster_needs_family_boundary_review")
            if len(anchors) > 1:
                reasons.append("multiple_boku_base_candidates_need_review")
            cluster_records.append({
                "cluster_index": cluster_index,
                "base_candidates": anchors,
                "member_count": len(cluster_words),
                "edge_count": len(cluster_edges),
                "family_approved": False,
                "review_required": True,
                "review_reasons": reasons,
                "high_degree_nodes": hubs,
                "members": cluster_members,
                "relationships": cluster_edges,
            })
            for word in cluster_words:
                word_to_cluster[word] = cluster_index
            stats["clusters"] += 1
            stats["clusters_over_100"] += int(len(cluster_words) > 100)
            stats["clusters_with_multiple_boku_bases"] += int(len(anchors) > 1)

        for edge in quarantined_edges:
            edge["source_cluster"] = word_to_cluster.get(edge["source"])
            edge["target_cluster"] = word_to_cluster.get(edge["target"])
        output_groups.append({
            "source_component_index": group_index,
            "source_component_size": len(words),
            "source_base_candidates": group.get("base_candidates", []),
            "partitioned_cluster_count": len(cluster_records),
            "clusters": cluster_records,
            "quarantined_cross_cluster_edges": quarantined_edges,
            "family_approved": False,
        })
        stats["source_components"] += 1
        stats["components_split"] += int(len(cluster_records) > 1)
        stats["quarantined_edges"] += len(quarantined_edges)

    result = {
        "schema_version": 1,
        "generated_by": "scripts/audit_word_family_graph.py",
        "source": candidate_data.get("source", {}),
        "validation_sources": validation_data.get("sources", {}),
        "policy": {
            "final_word_families_approved": False,
            "only_cut_rule": CUT_REASON,
            "cut_edges_preserved_as_reviewable_cross_cluster_links": True,
            "all_relationships_remain_directed_and_source_evidenced": True,
            "other_review_flags_do_not_automatically_remove_edges": True,
        },
        "stats": dict(stats),
        "groups": output_groups,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Boku word-family graph structure audit", "",
        "Exploratory partition only. No family is approved and no production file is modified.", "",
        "## Partition rule", "",
        "- Only prefix edges flagged because the source base does not appear anywhere in the derived form are excluded from connectivity.",
        "- Every excluded edge is retained as a reviewable cross-cluster relationship.",
        "- Prefix forms may contain the base after an affix and may also add a suffix; this screen allows the base anywhere in the target.",
        "- This is a conservative diagnostic cut, not proof that an edge is wrong or that a resulting cluster is a true family.",
        "- All other edges and their original direction/evidence are preserved.", "", "## Counts", "",
    ]
    lines.extend("- **%s:** %s" % (key.replace("_", " "), format(value, ","))
                 for key, value in sorted(stats.items()))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
