#!/usr/bin/env python3
"""Build a complete MorphyNet derivation review queue enriched by exact OEWN overlap."""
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

def build(graph, overlap):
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
        if match:
            if key(edge) != key(match):
                raise ValueError(f"Overlap pair does not match graph edge {edge_id}")
            tier = "T1_exact_directed_oewn_corroboration"
            oewn_records = match.get("oewn_derivation_records", [])
        else:
            if not all((edge.get("source_lemma"), edge.get("source_pos"),
                        edge.get("target_lemma"), edge.get("target_pos"))) or \
               edge.get("source_pos") == "unknown" or edge.get("target_pos") == "unknown":
                tier = "T3_unresolved_lemma_or_pos"
            else:
                tier = "T2_no_exact_oewn_pair_match"
            oewn_records = []
        record = {
            "edge_id": edge_id,
            "source_node_id": edge.get("source_node_id"),
            "target_node_id": edge.get("target_node_id"),
            "source_lemma": edge.get("source_lemma"),
            "source_pos": edge.get("source_pos"),
            "target_lemma": edge.get("target_lemma"),
            "target_pos": edge.get("target_pos"),
            "morpheme": edge.get("morpheme"),
            "morpheme_type": edge.get("morpheme_type"),
            "review_status": edge.get("review_status"),
            "morphynet_approved": edge.get("approved"),
            "source_evidence": edge.get("source_evidence"),
            "cross_source_review_tier": tier,
            "oewn_derivation_record_count": len(oewn_records),
            "oewn_derivation_records": oewn_records,
            "human_decision": "pending",
            "production_approved": False,
        }
        records.append(record)
        stats[tier] += 1
        stats["morphynet_derivation_edges"] += 1
        stats["edges_with_source_evidence"] += int(bool(edge.get("source_evidence")))
        stats["oewn_records_attached"] += len(oewn_records)

    if by_id:
        raise ValueError(f"Overlap contains edge IDs absent from graph: {sorted(by_id)[:5]}")
    stats["unique_graph_edge_ids"] = len(graph_ids)
    stats["human_decisions_added"] = 0
    stats["production_approvals"] = 0
    return {
        "schema_version": 1,
        "generated_by": "scripts/build_morphynet_oewn_review_queue.py",
        "policy": {
            "complete_derivation_edge_coverage": True,
            "cross_source_match_is_not_approval": True,
            "no_direction_or_pos_inference": True,
            "unmatched_edges_are_not_rejected": True,
            "all_human_decisions_remain_pending": True,
            "production_approvals_added": 0,
        },
        "tier_definitions": {
            "T1_exact_directed_oewn_corroboration": "Exact directed lemma-and-POS pair occurs in MorphyNet and OEWN derivation records.",
            "T2_no_exact_oewn_pair_match": "Resolved MorphyNet pair has no exact directed OEWN match; this is not negative evidence.",
            "T3_unresolved_lemma_or_pos": "One or more endpoint lemma/POS fields are unresolved.",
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
        "# MorphyNet / OEWN derivation review queue", "",
        "Complete review queue for every MorphyNet derivation edge. OEWN overlap is corroborating evidence only; it does not approve an edge or establish sense equivalence.", "",
        f"- Total derivation edges: **{s['morphynet_derivation_edges']:,}**",
        f"- T1 exact directed OEWN corroboration: **{s['T1_exact_directed_oewn_corroboration']:,}**",
        f"- T2 resolved pair without exact OEWN match: **{s['T2_no_exact_oewn_pair_match']:,}**",
        f"- T3 unresolved lemma/POS: **{s['T3_unresolved_lemma_or_pos']:,}**",
        f"- OEWN relation records attached: **{s['oewn_records_attached']:,}**",
        "", "T2 is not a rejection category. Source direction and POS are preserved exactly. Every record remains pending; no production approval is created.", "",
    ]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")

if __name__ == "__main__":
    main()
