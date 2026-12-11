#!/usr/bin/env python3
"""Build a complete review queue for the Boku-anchored MorphyNet graph, enriched by OEWN overlap."""
import argparse
import gzip
import json
from collections import Counter
from pathlib import Path

def key(item):
    return (
        (item.get("source_lemma") or "").casefold(),
        item.get("source_pos"),
        (item.get("target_lemma") or "").casefold(),
        item.get("target_pos"),
    )

def endpoint_resolution(nodes, edge, side):
    node_id = edge.get(f"{side}_node_id")
    node = nodes.get(node_id) if node_id else None
    if node_id and node is None:
        return "missing_graph_node"
    if node and (node.get("placeholder") or node.get("boku_status") == "not_a_lexical_item"):
        return "placeholder_node"
    lemma = edge.get(f"{side}_lemma")
    pos = edge.get(f"{side}_pos")
    if not lemma or not pos or pos == "unknown":
        return "missing_lemma_or_pos"
    resolution = edge.get(f"{side}_pos_resolution")
    if resolution == "source_annotation":
        return "source_annotation"
    if resolution == "single_member_pos_fallback":
        return "single_member_pos_fallback"
    if resolution == "ambiguous_member_pos":
        return "ambiguous_member_pos"
    if resolution == "no_pos_evidence":
        return "no_pos_evidence"
    return "resolution_unspecified"


UNRESOLVED_ENDPOINT_RESOLUTIONS = {
    "missing_graph_node", "placeholder_node", "missing_lemma_or_pos",
    "ambiguous_member_pos", "no_pos_evidence",
}


def build(graph, overlap):
    nodes = {}
    for node in graph.get("nodes", []):
        node_id = node.get("node_id")
        if not node_id or node_id in nodes:
            raise ValueError(f"Missing or duplicate graph node ID: {node_id!r}")
        nodes[node_id] = node

    by_id = {}
    for match in overlap.get("matches", []):
        edge_id = match.get("edge_id")
        if not edge_id or edge_id in by_id:
            raise ValueError(f"Missing or duplicate overlap edge ID: {edge_id!r}")
        by_id[edge_id] = match

    records = []
    stats = Counter()
    graph_ids = set()
    for edge in graph.get("edges", []):
        if edge.get("relation_kind") != "derivation":
            continue
        edge_id = edge.get("edge_id")
        if not edge_id or edge_id in graph_ids:
            raise ValueError(f"Missing or duplicate graph edge ID: {edge_id!r}")
        graph_ids.add(edge_id)
        match = by_id.pop(edge_id, None)
        if match and key(edge) != key(match):
            raise ValueError(f"Overlap pair does not match graph edge {edge_id}")

        validation = edge.get("validation") or {}
        validation_status = validation.get("status", "missing_validation")
        validation_review_required = bool(validation.get("review_required", False))
        validation_review_reasons = validation.get("review_reasons", [])

        source_resolution = endpoint_resolution(nodes, edge, "source")
        target_resolution = endpoint_resolution(nodes, edge, "target")
        unresolved = (
            source_resolution in UNRESOLVED_ENDPOINT_RESOLUTIONS
            or target_resolution in UNRESOLVED_ENDPOINT_RESOLUTIONS
        )
        if unresolved:
            tier = "T3_unresolved_lemma_or_pos"
        elif match:
            tier = "T1_exact_directed_oewn_corroboration"
        else:
            tier = "T2_no_exact_oewn_pair_match"
        oewn_records = match.get("oewn_derivation_records", []) if match else []
        oewn_resolved = sum(
            str(record.get("target_resolved", "")).strip().lower() == "true"
            for record in oewn_records
        )
        oewn_unresolved = len(oewn_records) - oewn_resolved
        if not oewn_records:
            oewn_sense_resolution = "no_oewn_match"
        elif oewn_resolved == len(oewn_records):
            oewn_sense_resolution = "all_target_senses_resolved"
        elif oewn_resolved == 0:
            oewn_sense_resolution = "unresolved_target_senses_only"
        else:
            oewn_sense_resolution = "mixed_target_sense_resolution"

        if source_resolution in UNRESOLVED_ENDPOINT_RESOLUTIONS or target_resolution in UNRESOLVED_ENDPOINT_RESOLUTIONS:
            pos_provenance = "unresolved_or_ambiguous"
        elif "single_member_pos_fallback" in {source_resolution, target_resolution}:
            pos_provenance = "member_pos_fallback_present"
        elif source_resolution == target_resolution == "source_annotation":
            pos_provenance = "both_source_annotations"
        else:
            pos_provenance = "resolution_unspecified"

        if match and unresolved:
            match_status = "exact_pair_record_present_but_endpoint_unresolved"
        elif match and oewn_resolved == 0:
            match_status = "exact_lemma_pos_pair_match_unresolved_oewn_target_only"
        elif match:
            match_status = "exact_lemma_pos_pair_match_with_resolved_oewn_target"
        else:
            match_status = "no_exact_pair_match"
        record = {
            "edge_id": edge_id,
            "source_node_id": edge.get("source_node_id"),
            "target_node_id": edge.get("target_node_id"),
            "source_lemma": edge.get("source_lemma"),
            "source_pos": edge.get("source_pos"),
            "source_pos_original": edge.get("source_pos_original"),
            "source_pos_resolution": edge.get("source_pos_resolution"),
            "target_lemma": edge.get("target_lemma"),
            "target_pos": edge.get("target_pos"),
            "target_pos_original": edge.get("target_pos_original"),
            "target_pos_resolution": edge.get("target_pos_resolution"),
            "morpheme": edge.get("morpheme"),
            "morpheme_type": edge.get("morpheme_type"),
            "graph_review_status": edge.get("review_status"),
            "morphynet_validation_status": validation_status,
            "morphynet_validation_review_required": validation_review_required,
            "morphynet_validation_review_reasons": validation_review_reasons,
            "morphynet_approved": edge.get("approved"),
            "source_evidence": edge.get("source_evidence"),
            "source_endpoint_resolution": source_resolution,
            "target_endpoint_resolution": target_resolution,
            "pos_provenance_status": pos_provenance,
            "cross_source_match_status": match_status,
            "cross_source_review_tier": tier,
            "oewn_derivation_record_count": len(oewn_records),
            "oewn_resolved_target_sense_record_count": oewn_resolved,
            "oewn_unresolved_target_sense_record_count": oewn_unresolved,
            "oewn_sense_resolution_status": oewn_sense_resolution,
            "oewn_derivation_records": oewn_records,
            "human_decision": "pending",
            "production_approved": False,
        }
        records.append(record)
        stats[tier] += 1
        stats["morphynet_derivation_edges"] += 1
        stats[f"morphynet_validation_status:{validation_status}"] += 1
        stats["morphynet_validation_review_required_edges"] += int(validation_review_required)
        for reason in validation_review_reasons:
            stats[f"morphynet_validation_reason:{reason}"] += 1
        stats["edges_with_source_evidence"] += int(bool(edge.get("source_evidence")))
        stats["edges_with_placeholder_endpoint"] += int(
            source_resolution == "placeholder_node" or target_resolution == "placeholder_node"
        )
        stats["edges_with_unresolved_endpoint"] += int(unresolved)
        stats["oewn_records_attached"] += len(oewn_records)
        stats["oewn_resolved_target_sense_records"] += oewn_resolved
        stats["oewn_unresolved_target_sense_records"] += oewn_unresolved
        stats["edges_with_unresolved_oewn_target_sense_records"] += int(oewn_unresolved > 0)
        stats["edges_with_unresolved_oewn_targets_only"] += int(bool(oewn_records) and oewn_resolved == 0)
        stats[f"pos_provenance:{pos_provenance}"] += 1
        stats[f"oewn_sense_resolution:{oewn_sense_resolution}"] += 1

    if by_id:
        raise ValueError(f"Overlap contains edge IDs absent from graph: {sorted(by_id)[:5]}")
    for tier in (
        "T1_exact_directed_oewn_corroboration",
        "T2_no_exact_oewn_pair_match",
        "T3_unresolved_lemma_or_pos",
    ):
        stats[tier] += 0
    stats["unique_graph_edge_ids"] = len(graph_ids)
    stats["human_decisions_added"] = 0
    stats["production_approvals"] = 0
    return {
        "schema_version": 1,
        "generated_by": "scripts/build_morphynet_oewn_review_queue.py",
        "policy": {
            "complete_exported_graph_derivation_edge_coverage": True,
            "complete_morphynet_source_dataset_coverage": False,
            "source_graph_scope": "Boku-anchored exported components only; unanchored MorphyNet source components are excluded",
            "morphynet_validation_status_and_review_reasons_preserved": True,
            "cross_source_match_is_not_approval": True,
            "oewn_derivation_is_symmetric_and_direction_neutral": True,
            "oewn_cannot_establish_base_to_derived_direction": True,
            "no_direction_or_pos_inference": True,
            "pos_resolution_provenance_preserved": True,
            "member_pos_fallback_is_not_source_annotation": True,
            "oewn_target_sense_resolution_preserved": True,
            "explicit_placeholder_nodes_are_not_treated_as_lexical_endpoints": True,
            "unmatched_edges_are_not_rejected": True,
            "all_human_decisions_remain_pending": True,
            "production_approvals_added": 0,
        },
        "tier_definitions": {
            "T1_exact_directed_oewn_corroboration": "Exact lemma-and-POS pair occurs in MorphyNet and OEWN derivational-relatedness records. Inspect endpoint POS provenance and OEWN target-sense resolution; OEWN's relation is symmetric and does not corroborate base-to-derived direction.",
            "T2_no_exact_oewn_pair_match": "Resolved MorphyNet pair has no exact lemma-and-POS pair match in OEWN; this is not negative evidence.",
            "T3_unresolved_lemma_or_pos": "One or more endpoint lemma/POS fields are unresolved, or a graph endpoint is an explicit non-lexical placeholder.",
        },
        "stats": dict(stats),
        "records": records,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--overlap", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, default=Path("build/morphynet-oewn-review-queue.jsonl.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/morphynet-oewn-review-queue.json"))
    parser.add_argument("--report", type=Path, default=Path("build/morphynet-oewn-review-queue.md"))
    args = parser.parse_args()
    result = build(json.loads(args.graph.read_text(encoding="utf-8")),
                   json.loads(args.overlap.read_text(encoding="utf-8")))
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.out_gzip, "wt", encoding="utf-8", newline="\n") as stream:
        for record in result["records"]:
            stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    summary = {k: v for k, v in result.items() if k != "records"}
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = result["stats"]
    lines = [
        "# Boku-anchored MorphyNet / OEWN derivation review queue", "",
        "Complete review queue for every MorphyNet derivation edge in the exported Boku-anchored graph. It does not include source components without an existing Boku-vocabulary or curated-family anchor. OEWN overlap corroborates a lemma/POS relationship pair only; its symmetric relation does not establish base-to-derived direction, approve an edge, or establish sense equivalence.", "",
        f"- Boku-anchored graph derivation edges: **{s['morphynet_derivation_edges']:,}**",
        f"- T1 exact OEWN lemma/POS-pair corroboration: **{s['T1_exact_directed_oewn_corroboration']:,}**",
        f"- T2 resolved pair without exact OEWN lemma/POS-pair match: **{s['T2_no_exact_oewn_pair_match']:,}**",
        f"- T3 unresolved lemma/POS: **{s['T3_unresolved_lemma_or_pos']:,}**",
        f"- OEWN relation records attached: **{s['oewn_records_attached']:,}**",
        f"- OEWN target-sense records resolved: **{s['oewn_resolved_target_sense_records']:,}**",
        f"- OEWN target-sense records unresolved: **{s['oewn_unresolved_target_sense_records']:,}**",
        f"- Edges with one or more member-POS fallbacks: **{s.get('pos_provenance:member_pos_fallback_present', 0):,}**",
        "", "T2 is not a rejection category. MorphyNet source direction and POS are preserved exactly. OEWN derivational relatedness is symmetric and supplies no base-to-derived direction. Every record remains pending; no production approval is created.", "",
    ]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")

if __name__ == "__main__":
    main()
