#!/usr/bin/env python3
"""Prioritize exact MorphyNet/OEWN T1 edges for human sense-pair review.

This is a workload-ordering aid only. It does not assess semantic fit, approve
relations, or infer a single intended sense from multiple dictionary senses.
"""
import argparse
import gzip
import json
from collections import Counter
from pathlib import Path


def build(queue_path):
    records = []
    stats = Counter()
    seen = set()
    with gzip.open(queue_path, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            item = json.loads(line)
            edge_id = item.get("edge_id")
            if not edge_id or edge_id in seen:
                raise ValueError(f"Missing or duplicate edge ID at line {line_number}: {edge_id!r}")
            seen.add(edge_id)
            if item.get("cross_source_review_tier") != "T1_exact_directed_oewn_corroboration":
                continue
            relations = item.get("oewn_relation_records_with_sense_context", [])
            source_ids = set(item.get("unique_source_sense_ids", []))
            target_ids = set(item.get("unique_target_sense_ids", []))
            source_contexts = item.get("source_synset_contexts", [])
            target_contexts = item.get("target_synset_contexts", [])
            source_examples = sum(bool(x.get("examples")) for x in source_contexts)
            target_examples = sum(bool(x.get("examples")) for x in target_contexts)
            source_definitions = sum(bool(x.get("definitions")) for x in source_contexts)
            target_definitions = sum(bool(x.get("definitions")) for x in target_contexts)
            pair_count = len(relations)
            if not source_ids or not target_ids or pair_count == 0:
                raise ValueError(f"T1 edge lacks explicit sense-pair evidence: {edge_id}")
            if item.get("sense_context_status") != "complete":
                context_status = "partial_or_missing"
            else:
                context_status = "complete"
            if len(source_ids) > 1 and len(target_ids) > 1:
                ambiguity = "multiple_source_and_target_senses"
                priority = 1
            elif len(source_ids) > 1 or len(target_ids) > 1:
                ambiguity = "multiple_senses_on_one_endpoint"
                priority = 2
            else:
                ambiguity = "single_source_and_target_sense"
                priority = 3
            if source_examples and target_examples:
                example_coverage = "examples_on_both_endpoints"
            elif source_examples:
                example_coverage = "source_examples_only"
            elif target_examples:
                example_coverage = "target_examples_only"
            else:
                example_coverage = "no_examples_on_either_endpoint"
            record = {
                "edge_id": edge_id,
                "source_node_id": item.get("source_node_id"),
                "target_node_id": item.get("target_node_id"),
                "source_lemma": item.get("source_lemma"),
                "source_pos": item.get("source_pos"),
                "target_lemma": item.get("target_lemma"),
                "target_pos": item.get("target_pos"),
                "morpheme": item.get("morpheme"),
                "morpheme_type": item.get("morpheme_type"),
                "oewn_relation_record_count": pair_count,
                "unique_source_sense_count": len(source_ids),
                "unique_target_sense_count": len(target_ids),
                "unique_source_synset_count": len({x.get("synset_id") for x in source_contexts}),
                "unique_target_synset_count": len({x.get("synset_id") for x in target_contexts}),
                "source_synset_context_count": len(source_contexts),
                "target_synset_context_count": len(target_contexts),
                "source_synset_contexts_with_examples": source_examples,
                "target_synset_contexts_with_examples": target_examples,
                "source_synset_contexts_with_definitions": source_definitions,
                "target_synset_contexts_with_definitions": target_definitions,
                "sense_context_status": context_status,
                "sense_ambiguity_class": ambiguity,
                "example_coverage_class": example_coverage,
                "review_priority_order": priority,
                "interpretation": "Ordering reflects sense multiplicity and context availability only. It is not a semantic-fit score or an approval decision.",
                "human_decision": "pending",
                "production_approved": False,
            }
            records.append(record)
            stats["t1_edges"] += 1
            stats[f"ambiguity_{ambiguity}"] += 1
            stats[f"examples_{example_coverage}"] += 1
            stats[f"context_{context_status}"] += 1
            stats["oewn_relation_records"] += pair_count
            stats["edges_with_more_than_one_sense_pair"] += int(pair_count > 1)
            stats["edges_with_examples_on_both_endpoints"] += int(source_examples > 0 and target_examples > 0)
            stats["edges_with_no_examples_on_either_endpoint"] += int(source_examples == 0 and target_examples == 0)
    records.sort(key=lambda x: (
        x["review_priority_order"],
        -x["oewn_relation_record_count"],
        -x["unique_source_sense_count"],
        -x["unique_target_sense_count"],
        x["source_lemma"] or "",
        x["target_lemma"] or "",
        x["edge_id"],
    ))
    stats["unique_queue_edge_ids"] = len(seen)
    stats["human_decisions_added"] = 0
    stats["production_approvals"] = 0
    return {
        "schema_version": 1,
        "generated_by": "scripts/prioritize_oewn_sense_pair_review.py",
        "policy": {
            "only_exact_directed_t1_edges_included": True,
            "priority_is_not_semantic_fit": True,
            "sense_multiplicity_is_not_evidence_against_edge": True,
            "examples_are_context_not_proof": True,
            "no_sense_pair_selected_as_canonical": True,
            "all_human_decisions_remain_pending": True,
            "no_production_approvals_created": True,
        },
        "stats": dict(stats),
        "records": records,
    }


def write_prioritized_jsonl_gzip(records, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8", newline="\\n") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/oewn-sense-pair-review-priorities.json"))
    parser.add_argument("--out-gzip", type=Path, default=Path("build/oewn-sense-pair-review-priorities.jsonl.gz"))
    parser.add_argument("--report", type=Path, default=Path("build/oewn-sense-pair-review-priorities.md"))
    args = parser.parse_args()
    result = build(args.queue)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps({k: v for k, v in result.items() if k != "records"}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_prioritized_jsonl_gzip(result["records"], args.out_gzip)
    report = [
        "# OEWN sense-pair review priorities", "",
        "This queue orders exact directed T1 edges for human review by sense multiplicity and availability of dictionary context. It does not score semantic fit or select a canonical sense pair.", "",
        f"- T1 edges: **{result['stats']['t1_edges']:,}**",
        f"- Edges with multiple sense-pair records: **{result['stats']['edges_with_more_than_one_sense_pair']:,}**",
        f"- Multiple source and target senses: **{result['stats'].get('ambiguity_multiple_source_and_target_senses', 0):,}**",
        f"- Multiple senses on one endpoint: **{result['stats'].get('ambiguity_multiple_senses_on_one_endpoint', 0):,}**",
        f"- Single source and target sense: **{result['stats'].get('ambiguity_single_source_and_target_sense', 0):,}**",
        f"- Edges with examples on both endpoints: **{result['stats']['edges_with_examples_on_both_endpoints']:,}**",
        f"- Edges with no examples on either endpoint: **{result['stats']['edges_with_no_examples_on_either_endpoint']:,}**",
        "", "All records remain pending. Multiplicity is not negative evidence, and examples are context rather than proof.", "",
    ]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(report), encoding="utf-8")
    print(json.dumps({"sense_pair_review_priority_stats": result["stats"]}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
