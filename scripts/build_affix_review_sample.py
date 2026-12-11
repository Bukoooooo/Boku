#!/usr/bin/env python3
"""Build a reproducible, target-centred sample for the ten-affix review pilot.

The sample includes clean lexical-support candidates and review-required edges.
Every incoming MorphyNet derivation edge for a selected target is retained,
including competing analyses outside the ten pilot affixes. This is a review
manifest only; it never makes decisions.
"""
import argparse
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

PILOT_AFFIXES = {
    "prefix:un", "prefix:re", "prefix:pre", "prefix:dis",
    "suffix:ness", "suffix:ment", "suffix:able", "suffix:less",
    "suffix:ful", "suffix:tion",
}
INFLECTIONAL_SUFFIXES = {"ed", "es", "est", "ing", "s"}
POS_REASONS = {"endpoint_pos_evidence_needs_review", "edge_pos_not_supported_by_wordnet"}
ANOMALY_REASON_PARTS = ("placeholder", "source_base", "source_row", "missing_endpoint", "base_not_found")


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_jsonl_gzip(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at line {line_number}: {exc}") from exc


def affix_id(edge):
    kind, morpheme = edge.get("morpheme_type"), edge.get("morpheme")
    return f"{kind}:{morpheme}" if kind and morpheme else None


def target_profile(target_lemma, all_edges, pilot_edges):
    reasons = {
        reason
        for edge in all_edges
        for reason in edge.get("morphynet_validation_review_reasons", [])
    }
    unresolved = any(
        edge.get("cross_source_review_tier") == "T3_unresolved_lemma_or_pos"
        or edge.get("source_endpoint_resolution") != "resolved_source_annotation"
        or edge.get("target_endpoint_resolution") != "resolved_source_annotation"
        for edge in all_edges
    )
    anomaly = unresolved or any(
        any(part in reason for part in ANOMALY_REASON_PARTS)
        for reason in reasons
    )
    pos_conflict = bool(reasons & POS_REASONS)
    inflection_flag = any(
        edge.get("morpheme_type") == "suffix"
        and edge.get("morpheme") in INFLECTIONAL_SUFFIXES
        for edge in all_edges
    )
    affixes = sorted({affix_id(edge) for edge in pilot_edges if affix_id(edge)})
    all_affixes = sorted({affix_id(edge) for edge in all_edges if affix_id(edge)})
    parents = sorted({edge.get("source_node_id") for edge in pilot_edges if edge.get("source_node_id")})
    parents_by_affix = defaultdict(set)
    for edge in pilot_edges:
        if affix_id(edge) and edge.get("source_node_id"):
            parents_by_affix[affix_id(edge)].add(edge["source_node_id"])
    same_affix_multiple_parents = any(len(values) > 1 for values in parents_by_affix.values())
    if anomaly:
        primary = "source_or_endpoint_anomaly"
    elif pos_conflict:
        primary = "pos_or_morphology_conflict"
    elif inflection_flag:
        primary = "inflection_boundary_flag"
    elif len(all_affixes) > 1:
        primary = "competing_affix_segmentations"
    elif same_affix_multiple_parents:
        primary = "same_affix_multiple_parents"
    else:
        primary = "lower_risk_comparison"

    clean_candidate = all(
        edge.get("morphynet_validation_review_required") is False
        and edge.get("morphynet_validation_status") == "lexically_supported_candidate"
        for edge in pilot_edges
    )
    bucket = "clean_candidate" if clean_candidate else "review_required"
    return {
        "target_lemma": target_lemma,
        "target_node_ids": sorted({edge["target_node_id"] for edge in all_edges if edge.get("target_node_id")}),
        "target_pos": sorted({edge.get("target_pos") for edge in all_edges if edge.get("target_pos")}),
        "primary_stratum": primary,
        "validation_bucket": bucket,
        "validation_bucket_scope": "pilot_affix_edges_only",
        "all_incoming_affixes": all_affixes,
        "secondary_flags": {
            "source_or_endpoint_anomaly": anomaly,
            "pos_or_morphology_conflict": pos_conflict,
            "inflection_boundary_flag": inflection_flag,
            "competing_affix_segmentations": len(all_affixes) > 1,
            "same_affix_multiple_parents": same_affix_multiple_parents,
            "multiple_pilot_parents": len(parents) > 1,
        },
        "pilot_affixes": affixes,
        "pilot_parent_node_ids": parents,
        "pilot_edge_ids": sorted(edge["edge_id"] for edge in pilot_edges),
        "all_incoming_edge_ids": sorted(edge["edge_id"] for edge in all_edges),
        "incoming_edge_count": len(all_edges),
    }


def build_sample(records, seed="boku-affix-pilot-2026-12-11-v1", sample_per_stratum=20):
    if sample_per_stratum < 1:
        raise ValueError("sample_per_stratum must be at least 1")
    by_target = defaultdict(list)
    seen_edge_ids = set()
    for edge in records:
        edge_id = edge.get("edge_id")
        target_lemma = edge.get("target_lemma")
        if not edge_id or edge_id in seen_edge_ids:
            raise ValueError(f"Missing or duplicate edge_id: {edge_id!r}")
        if not target_lemma:
            raise ValueError(f"Edge {edge_id} has no target_lemma")
        seen_edge_ids.add(edge_id)
        by_target[target_lemma].append(edge)

    profiles = {}
    strata = defaultdict(list)
    for target_lemma, incoming in by_target.items():
        pilot_edges = [edge for edge in incoming if affix_id(edge) in PILOT_AFFIXES]
        if not pilot_edges:
            continue
        profile = target_profile(target_lemma, incoming, pilot_edges)
        profiles[target_lemma] = profile
        strata[(profile["primary_stratum"], profile["validation_bucket"])].append(target_lemma)

    selected = set()
    strata_manifest = []
    for (stratum, bucket), target_lemmas in sorted(strata.items()):
        ranked = sorted(
            target_lemmas,
            key=lambda target_lemma: (
                hashlib.sha256(
                    f"{seed}\0{stratum}\0{bucket}\0{target_lemma}".encode("utf-8")
                ).hexdigest(),
                target_lemma,
            ),
        )
        chosen = ranked[:sample_per_stratum]
        selected.update(chosen)
        strata_manifest.append({
            "stratum": stratum,
            "validation_bucket": bucket,
            "population_targets": len(target_lemmas),
            "sampled_targets": len(chosen),
            "target_lemmas": chosen,
        })

    selected_profiles = [profiles[target_lemma] for target_lemma in sorted(selected)]
    selected_edges = []
    for target_lemma in sorted(selected):
        for edge in sorted(by_target[target_lemma], key=lambda item: item["edge_id"]):
            selected_edges.append({
                "in_pilot_affix_scope": affix_id(edge) in PILOT_AFFIXES,
                "edge": edge,
            })

    counts = Counter()
    for item in selected_edges:
        edge = item["edge"]
        scope = "pilot" if item["in_pilot_affix_scope"] else "other"
        counts["pilot_edges" if scope == "pilot" else "other_incoming_edges"] += 1
        is_review_required = (
            edge.get("morphynet_validation_review_required") is True
            or edge.get("morphynet_validation_status") == "review_required"
        )
        status = "review_required" if is_review_required else "non_review_required"
        counts[f"{scope}_{status}_edges"] += 1
        counts[f"{status}_edges"] += 1

    return {
        "schema_version": 1,
        "generated_by": "scripts/build_affix_review_sample.py",
        "policy": {
            "research_only": True,
            "source_scope": "complete Boku-anchored exported graph only; not the full MorphyNet source dataset",
            "complete_exported_graph_derivation_edge_coverage": True,
            "complete_morphynet_source_dataset_coverage": False,
            "stratum_labels_are_not_confidence_ratings": True,
            "sample_is_not_approval": True,
            "all_incoming_derivation_edges_for_selected_target_lemmas_preserved_across_pos": True,
            "clean_and_review_required_populations_sampled_separately": True,
            "human_decisions_added": 0,
            "edge_approvals_added": 0,
            "production_approved": False,
        },
        "sampling": {
            "seed": seed,
            "sample_per_populated_stratum_and_validation_bucket": sample_per_stratum,
            "sampling_unit": "target lemma across all POS-specific graph nodes",
            "validation_bucket_basis": "pilot-affix edges only; non-pilot incoming edges are retained and separately counted",
            "pilot_affixes": sorted(PILOT_AFFIXES),
            "strata": strata_manifest,
        },
        "stats": {
            "candidate_target_count": len(profiles),
            "candidate_target_node_count": sum(len(profile["target_node_ids"]) for profile in profiles.values()),
            "sampled_target_count": len(selected),
            "sampled_target_node_count": sum(len(profile["target_node_ids"]) for profile in selected_profiles),
            "sampled_incoming_edge_count": len(selected_edges),
            "sampled_pilot_edge_count": counts["pilot_edges"],
            "sampled_other_incoming_edge_count": counts["other_incoming_edges"],
            "sampled_review_required_edge_count": counts["review_required_edges"],
            "sampled_non_review_required_edge_count": counts["non_review_required_edges"],
            "sampled_pilot_review_required_edge_count": counts["pilot_review_required_edges"],
            "sampled_pilot_non_review_required_edge_count": counts["pilot_non_review_required_edges"],
            "sampled_other_review_required_edge_count": counts["other_review_required_edges"],
            "sampled_other_non_review_required_edge_count": counts["other_non_review_required_edges"],
            "strata_count": len(strata_manifest),
            "source_queue_record_count": len(records),
        },
        "targets": selected_profiles,
        "incoming_edges": selected_edges,
    }


def render_report(payload):
    lines = [
        "# Ten-affix target-centred review sample",
        "",
        "Research-only sample manifest. No human decisions or approvals are created.",
        "",
        "- Source scope: complete Boku-anchored exported graph only, not all MorphyNet source components",
        f"- Candidate target lemmas in pilot: **{payload['stats']['candidate_target_count']:,}**",
        f"- Candidate POS-specific target nodes: **{payload['stats']['candidate_target_node_count']:,}**",
        f"- Sampled target lemmas: **{payload['stats']['sampled_target_count']:,}**",
        f"- Sampled POS-specific target nodes: **{payload['stats']['sampled_target_node_count']:,}**",
        f"- All incoming derivation edges retained across POS: **{payload['stats']['sampled_incoming_edge_count']:,}**",
        f"- Pilot-affix edges: **{payload['stats']['sampled_pilot_edge_count']:,}**",
        f"- Other incoming edges retained for context: **{payload['stats']['sampled_other_incoming_edge_count']:,}**",
        f"- Review-required edges in sample: **{payload['stats']['sampled_review_required_edge_count']:,}**",
        f"- Non-review-required edges in sample: **{payload['stats']['sampled_non_review_required_edge_count']:,}**",
        f"- Pilot edges split: **{payload['stats']['sampled_pilot_review_required_edge_count']:,}** review-required, **{payload['stats']['sampled_pilot_non_review_required_edge_count']:,}** clean candidates",
        f"- Context edges split: **{payload['stats']['sampled_other_review_required_edge_count']:,}** review-required, **{payload['stats']['sampled_other_non_review_required_edge_count']:,}** non-review-required",
        f"- Seed: `{payload['sampling']['seed']}`",
        f"- Sample size: {payload['sampling']['sample_per_populated_stratum_and_validation_bucket']} target lemmas per populated stratum and validation bucket",
        "",
        "## Strata",
        "",
        "| Primary stratum | Validation bucket | Population targets | Sampled targets |",
        "|---|---|---:|---:|",
    ]
    for item in payload["sampling"]["strata"]:
        lines.append(
            f"| `{item['stratum']}` | `{item['validation_bucket']}` | "
            f"{item['population_targets']:,} | {item['sampled_targets']:,} |"
        )
    lines.extend([
        "",
        "## Sampling safeguards",
        "",
        "- A spelling is sampled once across its POS-specific graph nodes, so every incoming MorphyNet derivation path for the WordCard is reviewed together.",
        "- Clean lexical-support candidates and review-required targets are separate buckets for pilot-affix edges only; context edges may have separate review requirements.",
        "- A spelling is sampled once across its POS-specific graph nodes, so competing POS analyses are reviewed together.",
        "- Secondary flags are retained even when one primary stratum is assigned by precedence.",
        "- The lower-risk comparison stratum means only that no higher-priority flag fired; it is not an approval or confidence rating.",
        "- All selected-target incoming edge IDs and source-row evidence remain attached.",
        "- OEWN matches are pair-relatedness evidence only; they do not validate direction or sense.",
        "- This sample is a workload-selection aid, not an approval list.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True, help="Complete Boku-anchored MorphyNet/OEWN JSONL.GZ review queue")
    parser.add_argument("--seed", default="boku-affix-pilot-2026-12-11-v1")
    parser.add_argument("--sample-per-stratum", type=int, default=20)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    records = list(read_jsonl_gzip(args.queue))
    payload = build_sample(records, seed=args.seed, sample_per_stratum=args.sample_per_stratum)
    payload["source"] = {
        "queue_filename": args.queue.name,
        "coverage_scope": "Boku-anchored exported graph only; unanchored source components are outside this queue",
        "queue_sha256": sha256_file(args.queue),
        "queue_record_count": len(records),
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.write_text(render_report(payload), encoding="utf-8")


if __name__ == "__main__":
    main()
