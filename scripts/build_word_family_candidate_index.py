#!/usr/bin/env python3
"""Build a POS-safe word-to-candidate-neighborhood lookup index."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def build(graph, atlas):
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    memberships = defaultdict(set)
    roles = defaultdict(set)
    neighborhoods = {}
    edge_index = {edge["edge_id"]: edge for edge in graph.get("edges", [])}
    candidate_edge_ids = set()

    def add_neighborhood(record, kind, start_key):
        start_id = record[start_key]
        neighborhood_id = "{}:{}".format(kind, start_id)
        member_ids = sorted(set([start_id] + record.get("candidate_member_node_ids", [])))
        candidate_edge_ids.update(record.get("candidate_edge_ids", []))
        neighborhoods[neighborhood_id] = {
            "neighborhood_id": neighborhood_id,
            "neighborhood_type": kind,
            "start_node_id": start_id,
            "cluster_id": record.get("cluster_id"),
            "candidate_member_count": len(member_ids) - 1,
            "candidate_edge_ids": record.get("candidate_edge_ids", []),
            "reachable_other_boku_anchor_node_ids": record.get("reachable_other_boku_anchor_node_ids", []),
            "review_reason_counts": record.get("review_reason_counts", {}),
            "human_decision": "pending",
            "approved": False,
        }
        for node_id in member_ids:
            if node_id not in nodes:
                continue
            memberships[node_id].add(neighborhood_id)
            roles[node_id].add("anchor" if node_id == start_id else "candidate_member")
        roles[start_id].add(kind)

    for record in atlas.get("anchor_neighborhoods", []):
        add_neighborhood(record, "boku_anchor", "anchor_node_id")
    for record in atlas.get("source_root_neighborhoods", []):
        add_neighborhood(record, "source_root", "source_root_candidate_node_id")

    uncovered_ids = {item["node_id"] for item in atlas.get("uncovered_source_nodes", [])}
    boku_anchors_without_neighborhood = []
    ambiguous_pos_boku_placeholders = []
    node_index = {}
    lemma_index = defaultdict(list)
    pos_counts_by_lemma = defaultdict(set)
    for node_id, node in nodes.items():
        if node.get("boku_status") == "not_a_lexical_item":
            continue
        if node.get("placeholder") and node.get("placeholder_reason") != "ambiguous_pos":
            continue
        lexical = node.get("lexical_evidence", {})
        candidate_ids = sorted(memberships.get(node_id, set()))
        node_roles = sorted(roles.get(node_id, set()))
        if node_id in uncovered_ids:
            node_roles.append("uncovered_cycle_or_directionality_candidate")
        if node.get("placeholder_reason") == "ambiguous_pos":
            node_roles.append("ambiguous_pos_unresolved")
            if node.get("boku_status") == "in_boku_vocabulary":
                ambiguous_pos_boku_placeholders.append(node_id)
        elif node.get("boku_status") == "in_boku_vocabulary" and not candidate_ids:
            node_roles.append("boku_anchor_without_neighborhood")
            boku_anchors_without_neighborhood.append(node_id)
        profile = {
            "node_id": node_id,
            "lemma": node.get("lemma"),
            "normalized_lemma": node.get("normalized_lemma", node.get("lemma")),
            "pos": node.get("pos"),
            "candidate_pos": node.get("candidate_pos", []),
            "placeholder": node.get("placeholder", False),
            "placeholder_reason": node.get("placeholder_reason"),
            "boku_status": node.get("boku_status"),
            "lexical_validation_status": lexical.get("validation_status"),
            "scowl_attested": lexical.get("scowl_attested"),
            "wordnet_pos": lexical.get("wordnet_pos", []),
            "morphynet_pos": lexical.get("morphynet_pos", []),
            "review_reasons": lexical.get("review_reasons", []),
            "cluster_ids": node.get("exploratory_cluster_ids", []),
            "candidate_neighborhood_ids": candidate_ids,
            "roles": sorted(set(node_roles)),
        }
        node_index[node_id] = profile
        lemma = profile["normalized_lemma"]
        if lemma:
            lemma_index[lemma].append(node_id)
            pos_counts_by_lemma[lemma].add(profile["pos"])

    multi_pos_lemmas = {
        lemma: sorted(node_ids)
        for lemma, node_ids in lemma_index.items()
        if len(pos_counts_by_lemma[lemma]) > 1
    }
    membership_counts = Counter(len(item["candidate_neighborhood_ids"]) for item in node_index.values())
    shared_nodes = [
        {"node_id": node_id, "lemma": item["lemma"], "pos": item["pos"],
         "candidate_neighborhood_ids": item["candidate_neighborhood_ids"]}
        for node_id, item in node_index.items() if len(item["candidate_neighborhood_ids"]) > 1
    ]
    shared_nodes.sort(key=lambda item: (-len(item["candidate_neighborhood_ids"]), item["lemma"] or "", item["node_id"]))

    candidate_edge_index = {}
    for edge_id in sorted(candidate_edge_ids):
        edge = edge_index.get(edge_id)
        if edge is None:
            candidate_edge_index[edge_id] = {"edge_id": edge_id, "present_in_graph": False}
            continue
        source_id, target_id = edge.get("source_node_id"), edge.get("target_node_id")
        source_node, target_node = nodes.get(source_id, {}), nodes.get(target_id, {})
        candidate_edge_index[edge_id] = {
            "edge_id": edge_id,
            "present_in_graph": True,
            "source_node_id": source_id,
            "target_node_id": target_id,
            "source": {
                "lemma": source_node.get("lemma"), "pos": source_node.get("pos"),
                "boku_status": source_node.get("boku_status"),
                "lexical_validation_status": source_node.get("lexical_evidence", {}).get("validation_status"),
            },
            "target": {
                "lemma": target_node.get("lemma"), "pos": target_node.get("pos"),
                "boku_status": target_node.get("boku_status"),
                "lexical_validation_status": target_node.get("lexical_evidence", {}).get("validation_status"),
            },
            "relationship": {
                key: edge.get(key) for key in (
                    "relation_kind", "morpheme_type", "morpheme", "source_pos", "target_pos",
                    "source_pos_original", "target_pos_original",
                    "source_pos_resolution", "target_pos_resolution", "partition_status",
                    "partition_reason", "source_component_index", "source_cluster_index", "target_cluster_index")
            },
            "source_evidence": edge.get("source_evidence", {}),
            "validation": edge.get("validation", {}),
            "reviewed_morpheme_classification": edge.get("reviewed_morpheme_classification"),
            "human_decision": "pending",
            "approved": False,
        }
    for lemma in lemma_index:
        lemma_index[lemma] = sorted(lemma_index[lemma])

    return {
        "schema_version": 3,
        "generated_by": "scripts/build_word_family_candidate_index.py",
        "policy": {
            "lookup_index_not_an_approved_family_database": True,
            "candidate_edge_index_preserves_source_provenance_and_validation": True,
            "missing_edge_records_are_explicitly_reported": True,
            "part_of_speech_is_preserved_in_node_ids": True,
            "shared_memberships_are_not_collapsed": True,
            "uncovered_cycle_or_directionality_nodes_remain_searchable": True,
            "no_edges_or_families_are_approved": True,
            "human_decision_required_before_learner_facing_use": True,
        },
        "stats": {
            "lexical_nodes_indexed": len(node_index),
            "unique_lemmas_indexed": len(lemma_index),
            "lemmas_with_multiple_pos_nodes": len(multi_pos_lemmas),
            "boku_anchors_with_candidate_neighborhoods": sum(
                item["boku_status"] == "in_boku_vocabulary" and bool(item["candidate_neighborhood_ids"])
                for item in node_index.values()
            ),
            "boku_anchors_without_neighborhoods": len(boku_anchors_without_neighborhood),
            "ambiguous_pos_boku_placeholders": len(ambiguous_pos_boku_placeholders),
            "source_candidates_with_neighborhoods": sum(
                item["boku_status"] == "source_attested_not_in_boku" and bool(item["candidate_neighborhood_ids"])
                for item in node_index.values()
            ),
            "uncovered_source_candidates": len(uncovered_ids),
            "nodes_in_multiple_candidate_neighborhoods": len(shared_nodes),
            "candidate_neighborhoods": len(neighborhoods),
            "candidate_edges_indexed": len(candidate_edge_index),
            "candidate_edges_missing_from_graph": sum(not edge.get("present_in_graph") for edge in candidate_edge_index.values()),
            "candidate_edges_with_source_provenance": sum(bool(edge.get("source_evidence")) for edge in candidate_edge_index.values()),
            "approved_candidate_edges": sum(edge.get("approved", False) for edge in candidate_edge_index.values()),
            "approved_neighborhoods": sum(item["approved"] for item in neighborhoods.values()),
            "pending_neighborhoods": sum(item["human_decision"] == "pending" for item in neighborhoods.values()),
            "neighborhood_membership_count_distribution": dict(sorted(membership_counts.items())),
        },
        "node_index": node_index,
        "lemma_index": dict(sorted(lemma_index.items())),
        "multi_pos_lemmas": multi_pos_lemmas,
        "neighborhoods": neighborhoods,
        "candidate_edge_index": candidate_edge_index,
        "shared_nodes": shared_nodes,
        "boku_anchors_without_neighborhood": sorted(boku_anchors_without_neighborhood),
        "ambiguous_pos_boku_placeholder_node_ids": sorted(ambiguous_pos_boku_placeholders),
        "uncovered_source_node_ids": sorted(uncovered_ids),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--neighborhoods", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-candidate-index.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-candidate-index.md"))
    args = parser.parse_args()
    result = build(json.loads(args.graph.read_text(encoding="utf-8")),
                   json.loads(args.neighborhoods.read_text(encoding="utf-8")))
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Boku word-family candidate lookup index", "",
        "POS-preserving search index over pending candidate neighborhoods. This is not an approved family database.", "",
        "## Summary", "",
    ]
    lines.extend(f"- {key.replace('_', ' ')}: **{value:,}**" if isinstance(value, int) else
                 f"- {key.replace('_', ' ')}: {value}" for key, value in result["stats"].items())
    lines += ["", "## Most-shared candidate nodes", "",
              "| Word | POS | Candidate neighborhoods |", "|---|---|---|"]
    for item in result["shared_nodes"][:250]:
        lines.append("| {} | {} | {} |".format(
            item["lemma"], item["pos"], ", ".join(item["candidate_neighborhood_ids"])))
    lines += ["", "## Multi-POS lemmas", "",
              "| Lemma | POS-specific node IDs |", "|---|---|"]
    for lemma, node_ids in sorted(result["multi_pos_lemmas"].items())[:250]:
        lines.append("| {} | {} |".format(lemma, ", ".join(node_ids)))
    lines += ["", "## Uncovered source nodes", "",
              "These remain searchable even though no current candidate neighborhood reaches them.", "",
              "| Node ID |", "|---|"]
    lines.extend(f"| `{node_id}` |" for node_id in result["uncovered_source_node_ids"])
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
