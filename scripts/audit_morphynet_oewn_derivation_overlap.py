#!/usr/bin/env python3
"""Cross-check directed MorphyNet derivations against Open English WordNet derivations."""
import argparse
import csv
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

SOURCE = {
    "name": "Open English WordNet",
    "release": "2025",
    "commit": "dc343f2683279ecbb13fab4e2fd778d7b162d287",
    "asset_sha256": "9ca6d1dcb75f822fdd66617f7d9da48142ace38dd544d6ad5e2feca1674ad3fe",
    "url": "https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition",
    "license": "CC BY 4.0 plus the underlying Princeton WordNet 3.1 license notice",
}
POS = {"n": "noun", "v": "verb", "a": "adjective", "s": "adjective", "r": "adverb"}


def open_tsv(path):
    path = Path(path)
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", newline="")
    return path.open("r", encoding="utf-8", newline="")


def pair_key(source_lemma, source_pos, target_lemma, target_pos):
    """Normalize case and OEWN POS codes only; never reverse edge direction."""
    return (
        (source_lemma or "").casefold(),
        POS.get(source_pos, source_pos),
        (target_lemma or "").casefold(),
        POS.get(target_pos, target_pos),
    )


def load_oewn_derivations(path):
    index = defaultdict(list)
    total_derivation_rows = 0
    skipped_scope_rows = 0
    with open_tsv(path) as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row.get("relation_type") != "derivation":
                continue
            total_derivation_rows += 1
            if row.get("family_review_scope") != "candidate_family_evidence":
                skipped_scope_rows += 1
                continue
            key = pair_key(
                row.get("source_lemma"), row.get("source_pos"),
                row.get("target_lemma"), row.get("target_pos"),
            )
            if not all(key) or key[1] == "unknown" or key[3] == "unknown":
                continue
            index[key].append({
                "source_dataset": row.get("source_dataset"),
                "source_revision": row.get("source_revision"),
                "source_entry_id": row.get("source_entry_id"),
                "source_sense_id": row.get("source_sense_id"),
                "source_lemma": row.get("source_lemma"),
                "source_pos_code": row.get("source_pos"),
                "source_pos_normalized": key[1],
                "source_synset_id": row.get("source_synset_id"),
                "target_entry_id": row.get("target_entry_id"),
                "target_sense_id": row.get("target_sense_id"),
                "target_lemma": row.get("target_lemma"),
                "target_pos_code": row.get("target_pos"),
                "target_pos_normalized": key[3],
                "target_synset_id": row.get("target_synset_id"),
                "relation_type": row.get("relation_type"),
                "relation_direction": row.get("relation_direction"),
                "family_review_scope": row.get("family_review_scope"),
                "target_resolved": row.get("target_resolved"),
                "human_decision": row.get("human_decision"),
                "approved": row.get("approved"),
            })
    return index, total_derivation_rows, skipped_scope_rows


def build(graph, sense_relations_path):
    oewn_index, oewn_derivation_rows, skipped_scope_rows = load_oewn_derivations(sense_relations_path)
    matches = []
    graph_derivation_edges = 0
    graph_pair_keys = set()
    matched_pair_keys = set()
    matched_oewn_records = 0
    unmatched_reasons = Counter()

    for edge in graph.get("edges", []):
        if edge.get("relation_kind") != "derivation":
            continue
        graph_derivation_edges += 1
        key = pair_key(
            edge.get("source_lemma"), edge.get("source_pos"),
            edge.get("target_lemma"), edge.get("target_pos"),
        )
        graph_pair_keys.add(key)
        if not all(key) or key[1] == "unknown" or key[3] == "unknown":
            unmatched_reasons["unresolved_lemma_or_pos"] += 1
            continue
        records = oewn_index.get(key, [])
        if not records:
            unmatched_reasons["no_exact_directed_lemma_pos_match"] += 1
            continue
        matched_pair_keys.add(key)
        matched_oewn_records += len(records)
        matches.append({
            "edge_id": edge.get("edge_id"),
            "source_node_id": edge.get("source_node_id"),
            "target_node_id": edge.get("target_node_id"),
            "source_lemma": edge.get("source_lemma"),
            "source_pos": edge.get("source_pos"),
            "target_lemma": edge.get("target_lemma"),
            "target_pos": edge.get("target_pos"),
            "morpheme": edge.get("morpheme"),
            "morpheme_type": edge.get("morpheme_type"),
            "morphynet_review_status": edge.get("review_status"),
            "morphynet_approved": edge.get("approved"),
            "morphynet_source_evidence": edge.get("source_evidence"),
            "oewn_derivation_records": records,
            "interpretation": (
                "Exact directed lemma-and-POS pair occurs in both sources. This is independent "
                "relationship corroboration for review, not automatic sense equivalence, family "
                "membership, edge approval, or learner-facing inclusion."
            ),
        })

    stats = {
        "graph_edges_total": len(graph.get("edges", [])),
        "morphynet_derivation_edges": graph_derivation_edges,
        "unique_morphynet_directed_lemma_pos_pairs": len(graph_pair_keys),
        "oewn_derivation_relation_rows": oewn_derivation_rows,
        "oewn_derivation_rows_outside_candidate_family_scope": skipped_scope_rows,
        "unique_oewn_directed_lemma_pos_pairs": len(oewn_index),
        "matched_morphynet_edges": len(matches),
        "matched_unique_directed_lemma_pos_pairs": len(matched_pair_keys),
        "matching_oewn_derivation_records": matched_oewn_records,
        "unmatched_morphynet_derivation_edges": graph_derivation_edges - len(matches),
        "unmatched_reason_counts": dict(sorted(unmatched_reasons.items())),
        "human_approvals": 0,
        "production_approvals": 0,
    }
    return {
        "schema_version": 1,
        "generated_by": "scripts/audit_morphynet_oewn_derivation_overlap.py",
        "source": SOURCE,
        "matching_rule": {
            "lemma_normalization": "casefold only",
            "pos_normalization": "OEWN n/v/a/s/r codes mapped to noun/verb/adjective/adjective/adverb",
            "direction": "exact source-to-target order only",
            "reverse_pair_matching": False,
            "fuzzy_or_spelling_similarity_matching": False,
        },
        "policy": {
            "diagnostic_only": True,
            "cross_source_match_is_not_automatic_approval": True,
            "sense_equivalence_requires_human_review": True,
            "family_boundary_requires_human_review": True,
            "source_relation_direction_preserved": True,
            "unmatched_edges_are_not_rejected": True,
            "no_human_decisions_changed": True,
        },
        "stats": stats,
        "matches": matches,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--sense-relations", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-morphynet-oewn-derivation-overlap.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-morphynet-oewn-derivation-overlap.md"))
    args = parser.parse_args()
    result = build(json.loads(args.graph.read_text(encoding="utf-8")), args.sense_relations)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = result["stats"]
    lines = [
        "# MorphyNet / Open English WordNet derivation overlap",
        "",
        "Diagnostic cross-source corroboration only. Exact directed lemma-and-POS matches are not auto-approved.",
        "",
        f"- MorphyNet derivation edges: **{s['morphynet_derivation_edges']:,}**",
        f"- Unique MorphyNet directed lemma/POS pairs: **{s['unique_morphynet_directed_lemma_pos_pairs']:,}**",
        f"- OEWN derivation relation rows: **{s['oewn_derivation_relation_rows']:,}**",
        f"- Unique OEWN directed lemma/POS pairs: **{s['unique_oewn_directed_lemma_pos_pairs']:,}**",
        f"- Matched MorphyNet edges: **{s['matched_morphynet_edges']:,}**",
        f"- Unique matched pairs: **{s['matched_unique_directed_lemma_pos_pairs']:,}**",
        f"- OEWN relation records attached: **{s['matching_oewn_derivation_records']:,}**",
        f"- Unmatched MorphyNet edges: **{s['unmatched_morphynet_derivation_edges']:,}**",
        f"- Human approvals: **{s['human_approvals']:,}**",
        "",
        "## Matched directed relationships",
        "",
        "| MorphyNet edge | Source → target | OEWN records | MorphyNet review |",
        "|---|---|---:|---|",
    ]
    for item in result["matches"]:
        lines.append(
            f"| {item['edge_id']} | {item['source_lemma']} ({item['source_pos']}) → "
            f"{item['target_lemma']} ({item['target_pos']}) | "
            f"{len(item['oewn_derivation_records']):,} | {item['morphynet_review_status']} |"
        )
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
