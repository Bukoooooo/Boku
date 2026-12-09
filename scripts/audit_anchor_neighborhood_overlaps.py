#!/usr/bin/env python3
"""Summarize shared descendants and reachability between Boku anchor neighborhoods."""
import argparse
import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


def build(graph, atlas):
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    anchor_records = {item["anchor_node_id"]: item for item in atlas.get("anchor_neighborhoods", [])}
    pair_members = defaultdict(set)
    for shared in atlas.get("shared_candidate_members", []):
        anchors = sorted(set(shared.get("reachable_from_anchor_node_ids", [])))
        for left, right in combinations(anchors, 2):
            left_cluster = anchor_records.get(left, {}).get("cluster_id")
            right_cluster = anchor_records.get(right, {}).get("cluster_id")
            if left_cluster != right_cluster:
                continue
            pair_members[(left_cluster, left, right)].add(shared["node_id"])

    pairs = []
    for (cluster_id, left, right), member_ids in pair_members.items():
        left_record, right_record = anchor_records[left], anchor_records[right]
        left_reaches_right = right in left_record.get("reachable_other_boku_anchor_node_ids", [])
        right_reaches_left = left in right_record.get("reachable_other_boku_anchor_node_ids", [])
        examples = []
        validation_counts = Counter()
        review_reason_counts = Counter()
        scowl_attested_count = 0
        wordnet_supported_count = 0
        for node_id in sorted(member_ids):
            node = nodes.get(node_id, {})
            lexical = node.get("lexical_evidence", {})
            validation_counts[lexical.get("validation_status") or "unknown"] += 1
            review_reason_counts.update(lexical.get("review_reasons", []))
            scowl_attested_count += bool(lexical.get("scowl_attested"))
            wordnet_supported_count += bool(lexical.get("wordnet_pos"))
            if len(examples) < 50:
                examples.append({
                    "node_id": node_id,
                    "lemma": node.get("lemma"),
                    "pos": node.get("pos"),
                    "validation_status": lexical.get("validation_status"),
                    "scowl_attested": lexical.get("scowl_attested"),
                    "wordnet_pos": lexical.get("wordnet_pos", []),
                    "review_reasons": lexical.get("review_reasons", []),
                })
        pairs.append({
            "cluster_id": cluster_id,
            "source_component_index": left_record.get("source_component_index"),
            "left_anchor_node_id": left,
            "left_anchor_lemma": left_record.get("anchor_lemma"),
            "left_anchor_pos": left_record.get("anchor_pos"),
            "right_anchor_node_id": right,
            "right_anchor_lemma": right_record.get("anchor_lemma"),
            "right_anchor_pos": right_record.get("anchor_pos"),
            "shared_candidate_member_count": len(member_ids),
            "shared_member_validation_status_counts": dict(sorted(validation_counts.items())),
            "shared_member_review_reason_counts": dict(sorted(review_reason_counts.items())),
            "shared_member_scowl_attested_count": scowl_attested_count,
            "shared_member_wordnet_supported_count": wordnet_supported_count,
            "shared_candidate_member_examples": examples,
            "left_reaches_right_anchor": left_reaches_right,
            "right_reaches_left_anchor": right_reaches_left,
            "mutually_reachable_anchors": left_reaches_right and right_reaches_left,
            "human_decision": "pending",
            "approved": False,
        })
    pairs.sort(key=lambda item: (
        -item["shared_candidate_member_count"], item["cluster_id"],
        item["left_anchor_lemma"] or "", item["right_anchor_lemma"] or ""
    ))
    multi_anchor_clusters = defaultdict(list)
    for anchor_id, record in anchor_records.items():
        multi_anchor_clusters[record["cluster_id"]].append(anchor_id)
    cluster_summaries = []
    for cluster_id, anchor_ids in multi_anchor_clusters.items():
        if len(anchor_ids) < 2:
            continue
        pair_rows = [item for item in pairs if item["cluster_id"] == cluster_id]
        shared_member_ids = set()
        for (pair_cluster_id, _left, _right), member_ids in pair_members.items():
            if pair_cluster_id == cluster_id:
                shared_member_ids.update(member_ids)
        cluster_summaries.append({
            "cluster_id": cluster_id,
            "source_component_index": anchor_records[anchor_ids[0]].get("source_component_index"),
            "anchor_node_ids": sorted(anchor_ids),
            "anchor_count": len(anchor_ids),
            "overlap_pair_count": len(pair_rows),
            "shared_candidate_member_count": len(shared_member_ids),
            "human_decision": "pending",
            "approved": False,
        })
    cluster_summaries.sort(key=lambda item: (-item["overlap_pair_count"], -item["anchor_count"], item["cluster_id"]))
    return {
        "schema_version": 1,
        "generated_by": "scripts/audit_anchor_neighborhood_overlaps.py",
        "policy": {
            "overlap_is_not_proof_of_one_shared_family": True,
            "reachability_is_reported_as_directional_evidence_only": True,
            "no_clusters_are_merged_or_split": True,
            "no_relationships_or_families_are_approved": True,
            "human_decision_required": True,
        },
        "stats": {
            "boku_anchor_neighborhoods": len(anchor_records),
            "clusters_with_multiple_boku_anchors": len(cluster_summaries),
            "anchor_pairs_with_shared_candidate_members": len(pairs),
            "shared_descendant_pair_memberships": sum(item["shared_candidate_member_count"] for item in pairs),
            "pairs_with_one_way_anchor_reachability": sum(
                item["left_reaches_right_anchor"] != item["right_reaches_left_anchor"] for item in pairs
            ),
            "pairs_with_mutual_anchor_reachability": sum(item["mutually_reachable_anchors"] for item in pairs),
            "approved_pairs": sum(item["approved"] for item in pairs),
            "pending_pairs": sum(item["human_decision"] == "pending" for item in pairs),
        },
        "anchor_pair_overlaps": pairs,
        "multi_anchor_cluster_summaries": cluster_summaries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--neighborhoods", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-anchor-overlap-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-anchor-overlap-audit.md"))
    args = parser.parse_args()
    result = build(json.loads(args.graph.read_text(encoding="utf-8")),
                   json.loads(args.neighborhoods.read_text(encoding="utf-8")))
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Boku anchor-neighborhood overlap audit", "",
        "Shared descendants and directed anchor reachability are review signals, not proof that two words belong to one family.", "",
        "## Summary", "",
    ]
    lines.extend(f"- {key.replace('_', ' ')}: **{value:,}**" for key, value in result["stats"].items())
    lines += ["", "## Largest overlapping anchor pairs", "",
              "| Cluster | Left anchor | Right anchor | Shared | Both-source support | No external support | SCOWL | WordNet | Direction | Examples |",
              "|---|---|---|---:|---:|---:|---:|---:|---|---|"]
    for item in result["anchor_pair_overlaps"][:500]:
        examples = ", ".join(f"{x['lemma']}#{x['pos']}" for x in item["shared_candidate_member_examples"][:8])
        validation = item["shared_member_validation_status_counts"]
        lines.append("| {} | {}#{} | {}#{} | {} | {} | {} | {} | {} | {} / {} | {} |".format(
            item["cluster_id"], item["left_anchor_lemma"], item["left_anchor_pos"],
            item["right_anchor_lemma"], item["right_anchor_pos"],
            item["shared_candidate_member_count"], validation.get("supported_by_both_sources", 0),
            validation.get("no_external_source_match", 0), item["shared_member_scowl_attested_count"],
            item["shared_member_wordnet_supported_count"], item["left_reaches_right_anchor"],
            item["right_reaches_left_anchor"], examples))
    lines += ["", "## Multi-anchor clusters", "",
              "| Cluster | Anchors | Overlap pairs | Shared member examples count |", "|---|---:|---:|---:|"]
    for item in result["multi_anchor_cluster_summaries"][:250]:
        lines.append("| {} | {} | {} | {} |".format(
            item["cluster_id"], item["anchor_count"], item["overlap_pair_count"],
            item["shared_candidate_member_count"]))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
