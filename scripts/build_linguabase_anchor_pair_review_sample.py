#!/usr/bin/env python3
"""Build a deterministic human-review sample of high-priority Linguabase pairs.

Only unique P1/P2 pairs are eligible:
- P1: both endpoints already occur in Boku.
- P2: one endpoint occurs in Boku and the pair has active MorphyNet corroboration.

Multiword and affix-like endpoints are excluded from this WordCard-focused sample,
but remain preserved in the full research queue. Linguabase relations stay
undirected and untyped. This script never approves a membership or edge.
"""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

REQUIRED = {
    "endpoint_a_casefold", "endpoint_b_casefold", "membership_rows",
    "source_row_ids", "source_membership_refs", "source_membership_records_json",
    "core_membership_rows", "full_membership_rows", "active_morphynet_rows",
    "quarantined_morphynet_rows", "morphynet_evidence_status",
    "boku_both_endpoint_rows", "boku_one_endpoint_rows", "boku_no_endpoint_rows",
    "multiword_endpoint_rows", "affix_like_endpoint_rows",
    "directionality", "relation_semantics", "human_decision", "approved",
    "oewn_exact_derivation_rows", "oewn_exact_pertainym_rows",
    "oewn_exact_participle_rows", "oewn_exact_other_sense_relation_rows",
    "oewn_derivation_a_to_b_rows", "oewn_derivation_b_to_a_rows",
    "oewn_exact_relation_source_sense_pairs", "oewn_exact_relation_evidence_status",
    "oewn_evidence_decision", "oewn_evidence_approved",
}


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def as_int(row, key):
    try:
        value = int(row[key])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"Invalid integer field {key!r}: {row.get(key)!r}") from exc
    if value < 0:
        raise ValueError(f"Negative count in {key!r}: {value}")
    return value


def pair_key(row):
    a = row["endpoint_a_casefold"].casefold()
    b = row["endpoint_b_casefold"].casefold()
    if not a or not b:
        raise ValueError(f"Invalid empty pair endpoint: {a!r}, {b!r}")
    return tuple(sorted((a, b)))


def classify_tier(row):
    both = as_int(row, "boku_both_endpoint_rows")
    one = as_int(row, "boku_one_endpoint_rows")
    active = as_int(row, "active_morphynet_rows")
    if both:
        return "P1_both_endpoints_in_boku"
    if one and active:
        return "P2_one_boku_endpoint_active_morphynet"
    return None


def validate_row(row):
    missing = REQUIRED - set(row)
    if missing:
        raise ValueError(f"Input is missing columns: {sorted(missing)}")
    if row["directionality"] != "undirected":
        raise ValueError(f"Linguabase pair must remain undirected, got {row['directionality']!r}")
    if row["relation_semantics"] != "morphological_or_etymological_kin_unspecified":
        raise ValueError(f"Unexpected relation semantics: {row['relation_semantics']!r}")
    if row["human_decision"] != "pending" or row["approved"].lower() != "false":
        raise ValueError("Input pair has a non-pending decision or approval state")
    if row["oewn_evidence_decision"] != "pending" or row["oewn_evidence_approved"].lower() != "false":
        raise ValueError("Input pair has a non-pending OEWN decision or approval state")
    oewn_counts = [
        as_int(row, "oewn_exact_derivation_rows"),
        as_int(row, "oewn_exact_pertainym_rows"),
        as_int(row, "oewn_exact_participle_rows"),
        as_int(row, "oewn_exact_other_sense_relation_rows"),
    ]
    oewn_total = sum(oewn_counts)
    oewn_status = row["oewn_exact_relation_evidence_status"]
    if oewn_status not in {
        "exact_oewn_sense_relation_match",
        "no_exact_oewn_sense_relation_match",
    }:
        raise ValueError(f"Unknown OEWN evidence status: {oewn_status!r}")
    if (oewn_status == "exact_oewn_sense_relation_match") != (oewn_total > 0):
        raise ValueError("OEWN evidence status/count mismatch")
    sense_pair_ids = row["oewn_exact_relation_source_sense_pairs"]
    sense_pair_count = len(sense_pair_ids.split("|")) if sense_pair_ids else 0
    if sense_pair_count != oewn_total:
        raise ValueError("OEWN sense-pair provenance count does not match relation counts")
    count = as_int(row, "membership_rows")
    if count < 1:
        raise ValueError("membership_rows must be at least 1")
    if count != len(row["source_row_ids"].split("|")):
        raise ValueError("source_row_ids count does not match membership_rows")
    if count != len(row["source_membership_refs"].split("|")):
        raise ValueError("source_membership_refs count does not match membership_rows")
    records = json.loads(row["source_membership_records_json"])
    if not isinstance(records, list) or len(records) != count:
        raise ValueError("source_membership_records_json count does not match membership_rows")
    status = row["morphynet_evidence_status"]
    if status not in {
        "active_morphynet_pair_corroboration",
        "quarantined_morphynet_match_only",
        "mixed_active_and_quarantined_morphynet_evidence",
        "no_morphynet_pair_match",
    }:
        raise ValueError(f"Unknown MorphyNet evidence status: {status!r}")
    active = as_int(row, "active_morphynet_rows")
    quarantined = as_int(row, "quarantined_morphynet_rows")
    consistent = {
        "active_morphynet_pair_corroboration": active > 0 and quarantined == 0,
        "quarantined_morphynet_match_only": active == 0 and quarantined > 0,
        "mixed_active_and_quarantined_morphynet_evidence": active > 0 and quarantined > 0,
        "no_morphynet_pair_match": active == 0 and quarantined == 0,
    }[status]
    if not consistent:
        raise ValueError(
            f"MorphyNet evidence status/count mismatch: {status!r}, "
            f"active={active}, quarantined={quarantined}"
        )


def load_selected_graph_edges(graph_path, selected):
    selected_keys = {pair_key(row) for row in selected}
    edges_by_pair = defaultdict(list)
    with graph_path.open("r", encoding="utf-8") as stream:
        graph = json.load(stream)
    edges = graph.get("edges")
    if not isinstance(edges, list):
        raise ValueError("Directed graph must contain an edges list")
    for edge in edges:
        source = str(edge.get("source_lemma", "")).casefold()
        target = str(edge.get("target_lemma", "")).casefold()
        if not source or not target:
            continue
        key = tuple(sorted((source, target)))
        if key not in selected_keys:
            continue
        evidence = edge.get("source_evidence") or {}
        validation = edge.get("validation") or {}
        edges_by_pair[key].append({
            "edge_id": edge.get("edge_id"),
            "source_lemma": edge.get("source_lemma"),
            "source_pos": edge.get("source_pos"),
            "source_pos_original": edge.get("source_pos_original"),
            "source_pos_resolution": edge.get("source_pos_resolution"),
            "target_lemma": edge.get("target_lemma"),
            "target_pos": edge.get("target_pos"),
            "target_pos_original": edge.get("target_pos_original"),
            "target_pos_resolution": edge.get("target_pos_resolution"),
            "relation_kind": edge.get("relation_kind"),
            "morpheme_type": edge.get("morpheme_type"),
            "morpheme": edge.get("morpheme"),
            "partition_status": edge.get("partition_status"),
            "partition_reason": edge.get("partition_reason"),
            "review_status": edge.get("review_status"),
            "validation_status": validation.get("status"),
            "review_reasons": validation.get("review_reasons", []),
            "source_dataset": evidence.get("dataset"),
            "source_name": evidence.get("source_name"),
            "source_license": evidence.get("license"),
            "source_url": evidence.get("source_url"),
            "source_sha256": evidence.get("source_sha256"),
            "source_rows": evidence.get("source_rows", []),
            "approved": edge.get("approved", False),
        })
    return graph, edges_by_pair


def build(args):
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    seen = set()
    strata = defaultdict(list)
    with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source, delimiter="\t")
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Input is missing columns: {sorted(missing)}")
        input_fields = list(reader.fieldnames)
        for row in reader:
            stats["input_unique_pairs"] += 1
            validate_row(row)
            key = pair_key(row)
            if key in seen:
                raise ValueError(f"Duplicate undirected pair in pair-level input: {key!r}")
            seen.add(key)
            tier = classify_tier(row)
            if tier is None:
                stats["non_p1_p2_pairs_excluded"] += 1
                continue
            # Count self-memberships only when they would otherwise qualify
            # for the P1/P2 WordCard review sample.
            if key[0] == key[1]:
                stats["self_membership_pairs_excluded"] += 1
                continue
            if as_int(row, "multiword_endpoint_rows") > 0:
                stats["multiword_p1_p2_pairs_excluded"] += 1
                continue
            if as_int(row, "affix_like_endpoint_rows") > 0:
                stats["affix_like_p1_p2_pairs_excluded"] += 1
                continue
            status = row["morphynet_evidence_status"]
            stratum = f"{tier}__{status}"
            selection_hash = hashlib.sha256(
                f"{args.seed}\0{stratum}\0{key[0]}\0{key[1]}".encode("utf-8")
            ).hexdigest()
            row["_sample_tier"] = tier
            row["_sample_stratum"] = stratum
            row["_selection_hash"] = selection_hash
            strata[stratum].append(row)
            stats[f"eligible_{tier}"] += 1

    selected = []
    stratum_summary = []
    for stratum, rows in sorted(strata.items()):
        rows.sort(key=lambda row: (row["_selection_hash"], row["endpoint_a_casefold"], row["endpoint_b_casefold"]))
        chosen = rows[:args.sample_per_stratum]
        selected.extend(chosen)
        tier = chosen[0]["_sample_tier"] if chosen else stratum.split("__", 1)[0]
        stratum_summary.append({
            "stratum": stratum,
            "tier": tier,
            "population_pairs": len(rows),
            "sampled_pairs": len(chosen),
            "sample_pair_keys": [
                [row["endpoint_a_casefold"], row["endpoint_b_casefold"]] for row in chosen
            ],
        })
        stats[f"selected_{tier}"] += len(chosen)
        stats[f"selected_{stratum}"] += len(chosen)

    selected.sort(key=lambda row: (
        row["_sample_tier"], row["_sample_stratum"], row["_selection_hash"]
    ))
    graph, graph_edges_by_pair = load_selected_graph_edges(args.graph, selected)
    graph_edge_count = len(graph["edges"])
    output_fields = list(dict.fromkeys(input_fields + [
        "review_sample_rank", "review_tier", "review_stratum", "selection_hash",
        "morphynet_edge_records_json", "morphynet_graph_edge_count",
        "morphynet_graph_connected_edge_count", "morphynet_graph_nonconnected_edge_count",
        "morphynet_graph_evidence_consistency",
        "review_status", "human_decision", "approved",
    ]))
    # The source pair audit already carries pending/false fields. Keep them
    # explicit and add a separate sample-review status.
    with gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=output_fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for rank, row in enumerate(selected, 1):
            out = dict(row)
            key = pair_key(row)
            graph_edges = graph_edges_by_pair.get(key, [])
            connected_count = sum(edge.get("partition_status") == "connected" for edge in graph_edges)
            nonconnected_count = len(graph_edges) - connected_count
            status = row["morphynet_evidence_status"]
            expected_connected = status in {
                "active_morphynet_pair_corroboration",
                "mixed_active_and_quarantined_morphynet_evidence",
            }
            expected_nonconnected = status in {
                "quarantined_morphynet_match_only",
                "mixed_active_and_quarantined_morphynet_evidence",
            }
            graph_consistency = (
                "consistent"
                if (connected_count > 0) == expected_connected
                and (nonconnected_count > 0) == expected_nonconnected
                else "mismatch"
            )
            stats["selected_pairs_with_graph_status_mismatch"] += int(graph_consistency == "mismatch")
            out.update({
                "review_sample_rank": rank,
                "review_tier": row["_sample_tier"],
                "review_stratum": row["_sample_stratum"],
                "selection_hash": row["_selection_hash"],
                "morphynet_edge_records_json": json.dumps(graph_edges, ensure_ascii=False, separators=(",", ":")),
                "morphynet_graph_edge_count": len(graph_edges),
                "morphynet_graph_connected_edge_count": connected_count,
                "morphynet_graph_nonconnected_edge_count": nonconnected_count,
                "morphynet_graph_evidence_consistency": graph_consistency,
                "review_status": "pending_human_review",
                "human_decision": "pending",
                "approved": "false",
            })
            for key in ("_sample_tier", "_sample_stratum", "_selection_hash"):
                out.pop(key, None)
            writer.writerow(out)

    stats["selected_unique_pairs"] = len(selected)
    for row in selected:
        stats["selected_pairs_with_exact_oewn_relation"] += int(
            row["oewn_exact_relation_evidence_status"] == "exact_oewn_sense_relation_match"
        )
        stats["selected_pairs_with_oewn_derivation"] += int(as_int(row, "oewn_exact_derivation_rows") > 0)
        stats["selected_pairs_with_oewn_pertainym"] += int(as_int(row, "oewn_exact_pertainym_rows") > 0)
        stats["selected_pairs_with_oewn_participle"] += int(as_int(row, "oewn_exact_participle_rows") > 0)
        stats["selected_pairs_with_oewn_other_relation"] += int(as_int(row, "oewn_exact_other_sense_relation_rows") > 0)
        stats["selected_pairs_with_oewn_derivation_both_directions"] += int(
            as_int(row, "oewn_derivation_a_to_b_rows") > 0
            and as_int(row, "oewn_derivation_b_to_a_rows") > 0
        )
    stats["human_approvals"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/build_linguabase_anchor_pair_review_sample.py",
        "source": {
            "filename": args.input.name,
            "path": args.input.as_posix(),
            "sha256": sha256_file(args.input),
            "input_unique_pair_count": stats["input_unique_pairs"],
            "coverage": "pinned Linguabase core family-membership pairs enriched with exact OEWN sense-relation diagnostics; source revisions and checksums are recorded in companion audit manifests",
        },
        "oewn": {
            "selected_pairs_with_exact_relation": stats["selected_pairs_with_exact_oewn_relation"],
            "selected_pairs_with_derivation": stats["selected_pairs_with_oewn_derivation"],
            "selected_pairs_with_pertainym": stats["selected_pairs_with_oewn_pertainym"],
            "selected_pairs_with_participle": stats["selected_pairs_with_oewn_participle"],
            "selected_pairs_with_other_relation": stats["selected_pairs_with_oewn_other_relation"],
            "selected_pairs_with_derivation_both_directions": stats["selected_pairs_with_oewn_derivation_both_directions"],
            "all_oewn_decisions_pending": True,
            "no_oewn_evidence_approved": True,
        },
        "graph": {
            "filename": args.graph.name,
            "path": args.graph.as_posix(),
            "sha256": sha256_file(args.graph),
            "total_graph_edge_count": graph_edge_count,
            "selected_pairs_with_morphynet_edges": sum(bool(graph_edges_by_pair.get(pair_key(row))) for row in selected),
            "selected_pairs_without_morphynet_edges": sum(not graph_edges_by_pair.get(pair_key(row)) for row in selected),
            "edge_details_include_exact_pos_and_review_partition": True,
            "selected_pair_status_consistency_mismatches": stats["selected_pairs_with_graph_status_mismatch"],
        },
        "selection": {
            "seed": args.seed,
            "sample_per_stratum": args.sample_per_stratum,
            "sampling_unit": "unique undirected casefolded endpoint pair",
            "strata": "P1/P2 tier crossed with MorphyNet evidence status",
            "filters": [
                "P1: both endpoints already occur in Boku",
                "P2: one Boku endpoint plus active MorphyNet pair corroboration",
                "self-membership pairs excluded from this word-level sample",
                "multiword endpoint pairs excluded from this word-level sample",
                "affix-like endpoint pairs excluded from this word-level sample",
            ],
            "deterministic_sha256_selection": True,
        },
        "policy": {
            "linguabase_relations_remain_undirected": True,
            "relation_type_not_inferred": True,
            "morphynet_corroboration_is_not_approval": True,
            "all_source_membership_provenance_preserved": True,
            "self_membership_pairs_excluded_from_sample": True,
            "self_memberships_remain_in_full_queue": True,
            "multiword_and_affix_like_rows_remain_in_full_queue": True,
            "sample_is_not_approval": True,
            "human_approvals": 0,
            "production_approvals": 0,
        },
        "stats": dict(stats),
        "strata": stratum_summary,
    }
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Linguabase Boku-anchor family-pair review sample", "",
        "This is a deterministic human-review worklist, not an approved family graph.", "",
        f"- Eligible P1/P2 unique pairs: **{sum(v for k, v in stats.items() if k.startswith('eligible_')):,}**",
        f"- Selected unique pairs: **{stats['selected_unique_pairs']:,}**",
        f"- Sample size per populated stratum: **{args.sample_per_stratum:,}**",
        f"- Seed: `{args.seed}`",
        f"- Non-P1/P2 pairs excluded: **{stats['non_p1_p2_pairs_excluded']:,}**",
        f"- Self-membership pairs excluded: **{stats['self_membership_pairs_excluded']:,}**",
        f"- Multiword P1/P2 pairs excluded: **{stats['multiword_p1_p2_pairs_excluded']:,}**",
        f"- Affix-like P1/P2 pairs excluded: **{stats['affix_like_p1_p2_pairs_excluded']:,}**",
        f"- Pair/graph evidence-status mismatches: **{stats['selected_pairs_with_graph_status_mismatch']:,}**", "",
        "## Strata", "",
        "| Tier / evidence status | Population pairs | Sampled pairs |",
        "|---|---:|---:|",
    ]
    lines.extend(
        f"| {item['stratum']} | {item['population_pairs']:,} | {item['sampled_pairs']:,} |"
        for item in stratum_summary
    )
    lines += [
        "", "## OEWN diagnostics", "",
        f"- Selected pairs with an exact OEWN sense-relation match: **{stats['selected_pairs_with_exact_oewn_relation']:,}**",
        f"- Selected pairs with OEWN derivation evidence: **{stats['selected_pairs_with_oewn_derivation']:,}**",
        f"- Selected pairs with OEWN pertainym evidence: **{stats['selected_pairs_with_oewn_pertainym']:,}**",
        f"- Selected pairs with OEWN participle evidence: **{stats['selected_pairs_with_oewn_participle']:,}**",
        f"- Selected pairs with OEWN other-relation evidence: **{stats['selected_pairs_with_oewn_other_relation']:,}**",
        f"- Selected pairs with OEWN derivation records in both directions: **{stats['selected_pairs_with_oewn_derivation_both_directions']:,}**",
        "All OEWN evidence decisions remain pending; no Linguabase pair is approved by an OEWN match.",
        "", "## Review constraints", "",
        "- Linguabase relations remain undirected; no derivational direction or relation type is inferred.",
        "- Active MorphyNet pair corroboration is a review signal, not an approval.",
        "- Matching MorphyNet graph edges are attached with exact source/target POS, morpheme, partition, and review reasons.",
        "- Pair-level MorphyNet status is cross-checked against the attached graph edges; any mismatch is flagged in the sample row and summary.",
        "- Exact OEWN sense-relation counts and source sense-pair IDs are retained as independent lexical diagnostics; they do not approve the Linguabase pair.",
        "- Source membership IDs, original orientations, and provenance records are retained.",
        "- Multiword and affix-like pairs are excluded from this WordCard-focused sample but remain in the full research queue.",
        "- Every selected pair remains pending human review; no production approval is created.", "",
    ]
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-anchor-pair-review-sample.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-anchor-pair-review-sample.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-anchor-pair-review-sample.md"))
    parser.add_argument("--seed", default="boku-linguabase-anchor-pairs-2026-12-11-v1")
    parser.add_argument("--sample-per-stratum", type=int, default=50)
    args = parser.parse_args()
    if args.sample_per_stratum < 1:
        parser.error("--sample-per-stratum must be at least 1")
    build(args)


if __name__ == "__main__":
    main()
