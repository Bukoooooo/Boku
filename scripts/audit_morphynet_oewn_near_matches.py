#!/usr/bin/env python3
"""Audit non-exact MorphyNet/OEWN pairs for direction or POS near-matches.

Near-matches are diagnostic evidence only. They never replace exact directed
lemma-and-POS corroboration and never approve or reject a candidate edge.
"""
import argparse
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

from audit_morphynet_oewn_derivation_overlap import load_oewn_derivations


def build(queue_path, sense_relations_path):
    oewn_index, oewn_rows, skipped_scope_rows = load_oewn_derivations(sense_relations_path)
    by_lemma_pair = defaultdict(list)
    for key, relation_records in oewn_index.items():
        by_lemma_pair[(key[0], key[2])].append({
            "source_pos": key[1],
            "target_pos": key[3],
            "records": relation_records,
        })

    records = []
    stats = Counter()
    seen_edge_ids = set()
    with gzip.open(queue_path, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            item = json.loads(line)
            edge_id = item.get("edge_id")
            if not edge_id or edge_id in seen_edge_ids:
                raise ValueError(f"Missing or duplicate queue edge ID at line {line_number}: {edge_id!r}")
            seen_edge_ids.add(edge_id)
            if item.get("cross_source_review_tier") != "T2_no_exact_oewn_pair_match":
                continue

            source = (item.get("source_lemma") or "").casefold()
            target = (item.get("target_lemma") or "").casefold()
            source_pos = item.get("source_pos")
            target_pos = item.get("target_pos")
            if not all((source, target, source_pos, target_pos)) or source_pos == "unknown" or target_pos == "unknown":
                raise ValueError(f"T2 edge has unresolved lemma/POS fields: {edge_id}")

            same_direction = by_lemma_pair.get((source, target), [])
            reverse_direction = by_lemma_pair.get((target, source), [])
            if any((pair["source_pos"], pair["target_pos"]) == (source_pos, target_pos)
                   for pair in same_direction):
                raise ValueError(f"T2 edge unexpectedly has an exact OEWN match: {edge_id}")
            same_direction_variants = [
                pair for pair in same_direction
                if (pair["source_pos"], pair["target_pos"]) != (source_pos, target_pos)
            ]
            reverse_exact = [
                pair for pair in reverse_direction
                if (pair["source_pos"], pair["target_pos"]) == (target_pos, source_pos)
            ]
            reverse_variants = [
                pair for pair in reverse_direction
                if (pair["source_pos"], pair["target_pos"]) != (target_pos, source_pos)
            ]

            categories = []
            if same_direction_variants:
                categories.append("same_direction_lemma_pair_different_pos")
            if reverse_exact:
                categories.append("reverse_direction_exact_swapped_pos")
            if reverse_variants:
                categories.append("reverse_direction_lemma_pair_different_pos")
            if not categories:
                categories.append("no_directed_or_reverse_lemma_pair")

            alternative_groups = []
            for category, pairs in (
                ("same_direction_lemma_pair_different_pos", same_direction_variants),
                ("reverse_direction_exact_swapped_pos", reverse_exact),
                ("reverse_direction_lemma_pair_different_pos", reverse_variants),
            ):
                for pair in pairs:
                    alternative_groups.append({
                        "match_category": category,
                        "oewn_source_pos": pair["source_pos"],
                        "oewn_target_pos": pair["target_pos"],
                        "oewn_relation_records": pair["records"],
                    })
                    if category == "same_direction_lemma_pair_different_pos":
                        mismatch = (
                            "both" if pair["source_pos"] != source_pos and pair["target_pos"] != target_pos
                            else "source_only" if pair["source_pos"] != source_pos
                            else "target_only"
                        )
                        stats[f"same_direction_pos_pair_mismatch_{mismatch}"] += 1
                    elif category == "reverse_direction_lemma_pair_different_pos":
                        mismatch = (
                            "both" if pair["source_pos"] != target_pos and pair["target_pos"] != source_pos
                            else "oewn_source_only" if pair["source_pos"] != target_pos
                            else "oewn_target_only"
                        )
                        stats[f"reverse_direction_pos_pair_mismatch_{mismatch}"] += 1

            attached = sum(len(group["oewn_relation_records"]) for group in alternative_groups)
            stats["t2_edges"] += 1
            stats["edges_with_same_direction_pos_variant"] += int(bool(same_direction_variants))
            stats["edges_with_reverse_direction_exact_swapped_pos"] += int(bool(reverse_exact))
            stats["edges_with_reverse_direction_pos_variant"] += int(bool(reverse_variants))
            stats["edges_with_no_lemma_pair_match_either_direction"] += int(not alternative_groups)
            stats["edges_with_multiple_alternative_categories"] += int(len(categories) > 1)
            stats["alternative_oewn_relation_records_attached"] += attached
            records.append({
                "edge_id": edge_id,
                "source_node_id": item.get("source_node_id"),
                "target_node_id": item.get("target_node_id"),
                "source_lemma": item.get("source_lemma"),
                "source_pos": source_pos,
                "target_lemma": item.get("target_lemma"),
                "target_pos": target_pos,
                "morpheme": item.get("morpheme"),
                "morpheme_type": item.get("morpheme_type"),
                "cross_source_review_tier": item.get("cross_source_review_tier"),
                "alternative_match_categories": categories,
                "alternative_oewn_matches": alternative_groups,
                "alternative_oewn_relation_record_count": attached,
                "interpretation": (
                    "Near-match evidence only. POS-mismatched or reverse-direction OEWN records "
                    "are not exact corroboration for this MorphyNet edge and are not negative evidence."
                ),
                "human_decision": "pending",
                "production_approved": False,
            })

    stats["unique_queue_edge_ids"] = len(seen_edge_ids)
    stats["oewn_derivation_relation_rows_considered"] = oewn_rows
    stats["oewn_derivation_rows_outside_candidate_family_scope"] = skipped_scope_rows
    stats["human_decisions_added"] = 0
    stats["production_approvals"] = 0
    return {
        "schema_version": 1,
        "generated_by": "scripts/audit_morphynet_oewn_near_matches.py",
        "policy": {
            "only_t2_edges_audited": True,
            "near_matches_are_not_exact_corroboration": True,
            "reverse_direction_is_never_rewritten": True,
            "pos_mismatch_is_never_normalized_away": True,
            "no_fuzzy_or_spelling_similarity_matching": True,
            "unmatched_edges_are_not_rejected": True,
            "all_human_decisions_remain_pending": True,
            "no_production_approvals_created": True,
        },
        "stats": dict(stats),
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--sense-relations", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, default=Path("build/morphynet-oewn-near-match-audit.jsonl.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/morphynet-oewn-near-match-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/morphynet-oewn-near-match-audit.md"))
    args = parser.parse_args()
    result = build(args.queue, args.sense_relations)
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.out_gzip, "wt", encoding="utf-8", newline="\n") as stream:
        for record in result["records"]:
            stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    summary = {key: value for key, value in result.items() if key != "records"}
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = result["stats"]
    lines = [
        "# MorphyNet / OEWN near-match audit", "",
        "Diagnostic audit of T2 edges only. Same-lemma pairs with different POS and reverse-direction pairs are reported separately; none is exact corroboration for the MorphyNet edge.", "",
        f"- T2 edges audited: **{s['t2_edges']:,}**",
        f"- Same-direction lemma pairs with different POS: **{s['edges_with_same_direction_pos_variant']:,}**",
        f"- Reverse-direction pairs with exact swapped POS: **{s['edges_with_reverse_direction_exact_swapped_pos']:,}**",
        f"- Reverse-direction pairs with different POS: **{s['edges_with_reverse_direction_pos_variant']:,}**",
        f"- No directed or reverse lemma-pair match: **{s['edges_with_no_lemma_pair_match_either_direction']:,}**",
        f"- Edges with multiple alternative categories: **{s['edges_with_multiple_alternative_categories']:,}**",
        f"- Alternative OEWN relation records attached: **{s['alternative_oewn_relation_records_attached']:,}**",
        "", "All records remain pending. Near-matches neither approve nor reject the MorphyNet relationship.", "",
    ]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"near_match_audit_stats": s}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
