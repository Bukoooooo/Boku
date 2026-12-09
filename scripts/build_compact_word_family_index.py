#!/usr/bin/env python3
"""Create a compact, loss-preserving array representation of the candidate index."""
import argparse
import gzip
import json
from pathlib import Path

NODE_FIELDS = [
    "node_id", "lemma", "normalized_lemma", "pos", "candidate_pos",
    "placeholder", "placeholder_reason", "boku_status", "lexical_validation_status",
    "scowl_attested", "wordnet_pos", "morphynet_pos", "review_reasons",
    "cluster_ids", "candidate_neighborhood_ids", "roles",
]
NEIGHBORHOOD_FIELDS = [
    "neighborhood_id", "neighborhood_type", "start_node_id", "cluster_id",
    "candidate_member_count", "candidate_edge_ids",
    "reachable_other_boku_anchor_node_ids", "review_reason_counts", "human_decision", "approved",
]
EDGE_FIELDS = [
    "edge_id", "present_in_graph", "source_node_id", "target_node_id",
    "source_lemma", "source_pos", "source_boku_status", "source_lexical_validation_status",
    "target_lemma", "target_pos", "target_boku_status", "target_lexical_validation_status",
    "relation_kind", "morpheme_type", "morpheme", "relationship_source_pos",
    "relationship_target_pos", "source_pos_original", "target_pos_original",
    "source_pos_resolution", "target_pos_resolution", "partition_status", "partition_reason",
    "source_component_index", "source_cluster_index", "target_cluster_index",
    "source_registry_id", "source_rows", "validation_status",
    "validation_review_required", "validation_review_reasons", "validation",
    "reviewed_morpheme_classification", "human_decision", "approved",
]


def compact(index):
    source_metadata = {}
    for edge in index.get("candidate_edge_index", {}).values():
        evidence = edge.get("source_evidence", {})
        if evidence:
            metadata = {key: value for key, value in evidence.items() if key != "source_rows"}
            key = json.dumps(metadata, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            source_metadata[key] = metadata
    sorted_source_keys = sorted(source_metadata)
    source_key_to_id = {key: i for i, key in enumerate(sorted_source_keys)}
    source_registry = [source_metadata[key] for key in sorted_source_keys]

    node_rows = []
    for node_id, node in sorted(index.get("node_index", {}).items()):
        node_rows.append([node.get(field) for field in NODE_FIELDS])

    neighborhood_rows = []
    for neighborhood_id, item in sorted(index.get("neighborhoods", {}).items()):
        neighborhood_rows.append([item.get(field) for field in NEIGHBORHOOD_FIELDS])

    edge_rows = []
    for edge_id, edge in sorted(index.get("candidate_edge_index", {}).items()):
        source = edge.get("source", {})
        target = edge.get("target", {})
        relationship = edge.get("relationship", {})
        evidence = edge.get("source_evidence", {})
        metadata = {key: value for key, value in evidence.items() if key != "source_rows"} if evidence else {}
        source_key = json.dumps(metadata, ensure_ascii=False, sort_keys=True, separators=(",", ":")) if metadata else None
        validation = edge.get("validation", {})
        values = {
            "edge_id": edge_id,
            "present_in_graph": edge.get("present_in_graph", False),
            "source_node_id": edge.get("source_node_id"),
            "target_node_id": edge.get("target_node_id"),
            "source_lemma": source.get("lemma"),
            "source_pos": source.get("pos"),
            "source_boku_status": source.get("boku_status"),
            "source_lexical_validation_status": source.get("lexical_validation_status"),
            "target_lemma": target.get("lemma"),
            "target_pos": target.get("pos"),
            "target_boku_status": target.get("boku_status"),
            "target_lexical_validation_status": target.get("lexical_validation_status"),
            "relation_kind": relationship.get("relation_kind"),
            "morpheme_type": relationship.get("morpheme_type"),
            "morpheme": relationship.get("morpheme"),
            "relationship_source_pos": relationship.get("source_pos"),
            "relationship_target_pos": relationship.get("target_pos"),
            "source_pos_original": relationship.get("source_pos_original"),
            "target_pos_original": relationship.get("target_pos_original"),
            "source_pos_resolution": relationship.get("source_pos_resolution"),
            "target_pos_resolution": relationship.get("target_pos_resolution"),
            "partition_status": relationship.get("partition_status"),
            "partition_reason": relationship.get("partition_reason"),
            "source_component_index": relationship.get("source_component_index"),
            "source_cluster_index": relationship.get("source_cluster_index"),
            "target_cluster_index": relationship.get("target_cluster_index"),
            "source_registry_id": source_key_to_id.get(source_key),
            "source_rows": evidence.get("source_rows", []),
            "validation_status": validation.get("status"),
            "validation_review_required": validation.get("review_required"),
            "validation_review_reasons": validation.get("review_reasons", []),
            "validation": validation,
            "reviewed_morpheme_classification": edge.get("reviewed_morpheme_classification"),
            "human_decision": edge.get("human_decision", "pending"),
            "approved": edge.get("approved", False),
        }
        edge_rows.append([values.get(field) for field in EDGE_FIELDS])

    return {
        "schema_version": 2,
        "format": "array_rows_v2",
        "policy": index.get("policy", {}),
        "stats": index.get("stats", {}),
        "node_fields": NODE_FIELDS,
        "nodes": node_rows,
        "lemma_index": index.get("lemma_index", {}),
        "multi_pos_lemmas": index.get("multi_pos_lemmas", {}),
        "shared_nodes": index.get("shared_nodes", []),
        "neighborhood_fields": NEIGHBORHOOD_FIELDS,
        "neighborhoods": neighborhood_rows,
        "edge_fields": EDGE_FIELDS,
        "edges": edge_rows,
        "source_registry": source_registry,
        "boku_anchors_without_neighborhood": index.get("boku_anchors_without_neighborhood", []),
        "uncovered_source_node_ids": index.get("uncovered_source_node_ids", []),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-candidate-index.compact.json"))
    parser.add_argument("--out-gzip", type=Path, default=Path("build/word-family-candidate-index.compact.json.gz"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-candidate-index.compact.md"))
    args = parser.parse_args()
    compact_index = compact(json.loads(args.input.read_text(encoding="utf-8")))
    raw = json.dumps(compact_index, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    compressed = gzip.compress(raw, compresslevel=9, mtime=0)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_bytes(raw)
    args.out_gzip.write_bytes(compressed)
    ratio = (1 - len(compressed) / len(raw)) * 100 if raw else 0
    report = [
        "# Compact Boku candidate-family index", "",
        "Loss-preserving, POS-aware array representation. It remains a research index, not an approved family database.", "",
        "## Output sizes", "",
        f"- Compact JSON: **{len(raw):,} bytes**",
        f"- Gzip JSON: **{len(compressed):,} bytes**",
        f"- Gzip size reduction: **{ratio:.1f}%**", "",
        "## Records", "",
        f"- Nodes: **{len(compact_index['nodes']):,}**",
        f"- Lemmas: **{len(compact_index['lemma_index']):,}**",
        f"- Neighborhoods: **{len(compact_index['neighborhoods']):,}**",
        f"- Directed candidate edges: **{len(compact_index['edges']):,}**",
        f"- Source registry entries: **{len(compact_index['source_registry']):,}**", "",
        "## Row field order", "",
        "- nodes: node_fields",
        "- neighborhoods: neighborhood_fields",
        "- edges: edge_fields", "",
        "Source rows remain attached to their edge; repeated dataset/license/URL/SHA metadata is stored once in source_registry.", "",
        "All edge and neighborhood decisions remain pending. No family or relationship is approved by compaction.",
    ]
    args.report.write_text("\n".join(report) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
