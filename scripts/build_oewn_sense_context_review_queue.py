#!/usr/bin/env python3
"""Attach exact OEWN synset definitions/examples to cross-source T1 review records.

This is a sense-context aid for human review, not an automatic sense match or approval.
"""
import argparse
import csv
import gzip
import json
from collections import Counter
from pathlib import Path


def parse_json_list(value, field_name, synset_id):
    if not value:
        return []
    try:
        parsed = json.loads(value)
    except (TypeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid {field_name} JSON for synset {synset_id}") from exc
    if not isinstance(parsed, list):
        raise ValueError(f"{field_name} must be a JSON list for synset {synset_id}")
    return parsed


def load_synsets(path):
    contexts = {}
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        required = {"synset_id", "pos_label", "definitions_json", "examples_json"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"OEWN synsets input is missing columns: {sorted(missing)}")
        for row in reader:
            synset_id = row.get("synset_id", "")
            if not synset_id:
                raise ValueError("OEWN synset row has no synset_id")
            context = {
                "synset_id": synset_id,
                "pos_code": row.get("pos_code"),
                "pos_label": row.get("pos_label"),
                "ili": row.get("ili"),
                "definitions": parse_json_list(row.get("definitions_json"), "definitions", synset_id),
                "examples": parse_json_list(row.get("examples_json"), "examples", synset_id),
            }
            previous = contexts.get(synset_id)
            if previous is not None and previous != context:
                raise ValueError(f"Conflicting duplicate OEWN synset ID: {synset_id}")
            contexts[synset_id] = context
    return contexts


def build(queue_path, synsets_path):
    synsets = load_synsets(synsets_path)
    records = []
    stats = Counter()
    seen_edge_ids = set()
    all_source_synset_ids = set()
    all_target_synset_ids = set()
    with gzip.open(queue_path, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            item = json.loads(line)
            edge_id = item.get("edge_id")
            if not edge_id or edge_id in seen_edge_ids:
                raise ValueError(f"Missing or duplicate queue edge ID at line {line_number}: {edge_id!r}")
            seen_edge_ids.add(edge_id)
            if item.get("cross_source_review_tier") != "T1_exact_directed_oewn_corroboration":
                continue
            relation_records = item.get("oewn_derivation_records", [])
            if not relation_records:
                raise ValueError(f"T1 edge has no OEWN relation records: {edge_id}")

            enriched_relations = []
            source_contexts = {}
            target_contexts = {}
            source_sense_ids = set()
            target_sense_ids = set()
            missing_synset_ids = set()
            for relation in relation_records:
                if relation.get("relation_type") != "derivation":
                    raise ValueError(f"Non-derivation relation in T1 edge {edge_id}")
                if relation.get("source_lemma", "").casefold() != item.get("source_lemma", "").casefold() or \
                   relation.get("target_lemma", "").casefold() != item.get("target_lemma", "").casefold():
                    raise ValueError(f"OEWN relation lemma mismatch for {edge_id}")
                if relation.get("source_pos_normalized") != item.get("source_pos") or \
                   relation.get("target_pos_normalized") != item.get("target_pos"):
                    raise ValueError(f"OEWN relation POS mismatch for {edge_id}")
                source_synset_id = relation.get("source_synset_id")
                target_synset_id = relation.get("target_synset_id")
                if source_synset_id:
                    all_source_synset_ids.add(source_synset_id)
                if target_synset_id:
                    all_target_synset_ids.add(target_synset_id)
                source_context = synsets.get(source_synset_id)
                target_context = synsets.get(target_synset_id)
                if source_context is None:
                    missing_synset_ids.add(source_synset_id or "[missing-source-synset-id]")
                else:
                    source_contexts[source_synset_id] = source_context
                    stats["relation_records_with_source_examples"] += int(bool(source_context["examples"]))
                if target_context is None:
                    missing_synset_ids.add(target_synset_id or "[missing-target-synset-id]")
                else:
                    target_contexts[target_synset_id] = target_context
                    stats["relation_records_with_target_examples"] += int(bool(target_context["examples"]))
                if relation.get("source_sense_id"):
                    source_sense_ids.add(relation["source_sense_id"])
                if relation.get("target_sense_id"):
                    target_sense_ids.add(relation["target_sense_id"])
                enriched_relations.append({
                    **relation,
                    "source_synset_context": source_context,
                    "target_synset_context": target_context,
                })

            status = "complete" if not missing_synset_ids else "partial_or_missing"
            stats["t1_edges"] += 1
            stats["oewn_relation_records"] += len(enriched_relations)
            stats["edges_with_multiple_source_synsets"] += int(len(source_contexts) > 1)
            stats["edges_with_multiple_target_synsets"] += int(len(target_contexts) > 1)
            stats["edges_with_multiple_source_senses"] += int(len(source_sense_ids) > 1)
            stats["edges_with_multiple_target_senses"] += int(len(target_sense_ids) > 1)
            stats["edges_with_missing_synset_context"] += int(bool(missing_synset_ids))
            records.append({
                "edge_id": edge_id,
                "source_node_id": item.get("source_node_id"),
                "target_node_id": item.get("target_node_id"),
                "source_lemma": item.get("source_lemma"),
                "source_pos": item.get("source_pos"),
                "target_lemma": item.get("target_lemma"),
                "target_pos": item.get("target_pos"),
                "morpheme": item.get("morpheme"),
                "morpheme_type": item.get("morpheme_type"),
                "morphynet_source_evidence": item.get("source_evidence"),
                "cross_source_review_tier": item.get("cross_source_review_tier"),
                "oewn_derivation_record_count": len(enriched_relations),
                "oewn_relation_records_with_sense_context": enriched_relations,
                "source_synset_contexts": [source_contexts[key] for key in sorted(source_contexts)],
                "target_synset_contexts": [target_contexts[key] for key in sorted(target_contexts)],
                "unique_source_sense_ids": sorted(source_sense_ids),
                "unique_target_sense_ids": sorted(target_sense_ids),
                "sense_context_status": status,
                "missing_synset_ids": sorted(missing_synset_ids),
                "human_decision": "pending",
                "production_approved": False,
            })

    stats["unique_queue_edge_ids"] = len(seen_edge_ids)
    stats["unique_t1_edge_ids"] = stats["t1_edges"]
    stats["unique_source_synsets_referenced"] = len(all_source_synset_ids)
    stats["unique_target_synsets_referenced"] = len(all_target_synset_ids)
    stats["relation_endpoint_context_slots"] = stats["oewn_relation_records"] * 2
    stats["endpoint_contexts_with_examples"] = (
        stats["relation_records_with_source_examples"] + stats["relation_records_with_target_examples"]
    )
    stats["endpoint_contexts_without_examples"] = (
        stats["relation_endpoint_context_slots"] - stats["endpoint_contexts_with_examples"]
    )
    stats["human_decisions_added"] = 0
    stats["production_approvals"] = 0
    return {
        "schema_version": 1,
        "generated_by": "scripts/build_oewn_sense_context_review_queue.py",
        "source": {
            "dataset": "Open English WordNet",
            "release": "2025",
            "commit": "dc343f2683279ecbb13fab4e2fd778d7b162d287",
            "asset_sha256": "9ca6d1dcb75f822fdd66617f7d9da48142ace38dd544d6ad5e2feca1674ad3fe",
            "license": "CC BY 4.0 plus the underlying Princeton WordNet 3.1 license notice",
        },
        "policy": {
            "only_exact_directed_t1_matches_enriched": True,
            "synset_context_is_not_automatic_sense_equivalence": True,
            "definitions_and_examples_are_source_context_only": True,
            "relation_direction_and_source_sense_ids_preserved": True,
            "missing_synset_context_is_reported_not_inferred": True,
            "all_human_decisions_remain_pending": True,
            "no_production_approvals_created": True,
        },
        "stats": dict(stats),
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--synsets", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, default=Path("build/oewn-sense-context-review-queue.jsonl.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/oewn-sense-context-review-queue.json"))
    parser.add_argument("--report", type=Path, default=Path("build/oewn-sense-context-review-queue.md"))
    args = parser.parse_args()
    result = build(args.queue, args.synsets)
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.out_gzip, "wt", encoding="utf-8", newline="\n") as stream:
        for record in result["records"]:
            stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    summary = {key: value for key, value in result.items() if key != "records"}
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    stats = result["stats"]
    lines = [
        "# OEWN synset sense-context review queue", "",
        "This queue enriches only exact directed MorphyNet/OEWN T1 matches with the source synset definitions and examples. These contexts help human sense review; they do not establish sense equivalence or approve a relationship.", "",
        f"- T1 MorphyNet edges: **{stats['t1_edges']:,}**",
        f"- OEWN derivation relation records: **{stats['oewn_relation_records']:,}**",
        f"- Edges with multiple source synsets: **{stats['edges_with_multiple_source_synsets']:,}**",
        f"- Edges with multiple target synsets: **{stats['edges_with_multiple_target_synsets']:,}**",
        f"- Edges with multiple source senses: **{stats['edges_with_multiple_source_senses']:,}**",
        f"- Edges with multiple target senses: **{stats['edges_with_multiple_target_senses']:,}**",
        f"- Edges with missing synset context: **{stats['edges_with_missing_synset_context']:,}**",
        f"- Relation endpoints with usage examples: **{stats['endpoint_contexts_with_examples']:,} / {stats['relation_endpoint_context_slots']:,}**",
        f"- Relation endpoints without usage examples: **{stats['endpoint_contexts_without_examples']:,}**",
        f"- Human decisions added: **0**",
        f"- Production approvals: **0**", "",
        "Every record remains pending. Missing synset context is reported explicitly, never guessed.", "",
    ]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
