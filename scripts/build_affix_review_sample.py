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
ANOMALY_REASON_PARTS = ("placeholder", "source_base", "source_row", "missing_endpoint")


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


def target_profile(target_id, all_edges, pilot_edges):
    reasons = {
        reason
        for edge in pilot_edges
        for reason in edge.get("morphynet_validation_review_reasons", [])
    }
    unresolved = any(
        edge.get("cross_source_review_tier") == "T3_unresolved_lemma_or_pos"
        or edge.get("source_endpoint_resolution") != "resolved_source_annotation"
        or edge.get("target_endpoint_resolution") != "resolved_source_annotation"
        for edge in pilot_edges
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
    parents = sorted({edge.get("source_node_id") for edge in pilot_edges if edge.get("source_node_id")})
    if anomaly:
        primary = "source_or_endpoint_anomaly"
    elif pos_conflict:
        primary = "pos_or_morphology_conflict"
    elif inflection_flag:
        primary = "inflection_boundary_flag"
    elif len(affixes) > 1:
        primary = "competing_affix_segmentations"
    elif len(parents) > 1:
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
        "target_node_id": target_id,
        "target_lemma": pilot_edges[0].get("target_lemma"),
        "target_pos": pilot_edges[0].get("target_pos"),
        "primary_stratum": primary,
        "validation_bucket": bucket,
        "secondary_flags": {
            "source_or_endpoint_anomaly": anomaly,
            "pos_or_morphology_conflict": pos_conflict,
            "inflection_boundary_flag": inflection_flag,
            "competing_affix_segmentations": len(affixes) > 1,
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
        target_id = edge.get("target_node_id")
        if not edge_id or edge_id in seen_edge_ids:
            raise ValueError(f"Missing or duplicate edge_id: {edge_id!r}")
        if not target_id:
            raise ValueError(f"Edge {edge_id} has no target_node_id")
        seen_edge_ids.add(edge_id)
        by_target[target_id].append(edge)

    profiles = {}
    strata = defaultdict(list)
    for target_id, incoming in by_target.items():
        pilot_edges = [edge for edge in incoming if affix_id(edge) in PILOT_AFFIXES]
        if not pilot_edges:
            continue
        profile = target_profile(target_id, incoming, pilot_edges)
        profiles[target_id] = profile
        strata[(profile["primary_stratum"], profile["validation_bucket"])].append(target_id)

    selected = set()
    strata_manifest = []
    for (stratum, bucket), target_ids in sorted(strata.items()):
        ranked = sorted(
            target_ids,
            key=lambda target_id: (
                hashlib.sha256(
                    f"{seed}\0{stratum}\0{bucket}\0{target_id}".encode("utf-8")
                ).hexdigest(),
                target_id,
            ),
        )
        chosen = ranked[:sample_per_stratum]
        selected.update(chosen)
        strata_manifest.append({
            "stratum": stratum,
            "validation_bucket": bucket,
            "population_targets": len(target_ids),
            "sampled_targets": len(chosen),
            "target_node_ids": chosen,
        })

    selected_profiles = [profiles[target_id] for target_id in sorted(selected)]
    selected_edges = []
    for target_id in sorted(selected):
        for edge in sorted(by_target[target_id], key=lambda item: item["edge_id"]):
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
            "sample_is_not_approval": True,
            "all_incoming_derivation_edges_for_selected_targets_preserved": True,
            "clean_and_review_required_populations_sampled_separately": True,
            "human_decisions_added": 0,
            "edge_approvals_added": 0,
            "production_approved": False,
        },
        "sampling": {
            "seed": seed,
            "sample_per_populated_stratum_and_validation_bucket": sample_per_stratum,
            "pilot_affixes": sorted(PILOT_AFFIXES),
            "strata": strata_manifest,
        },
        "stats": {
            "candidate_target_count": len(profiles),
            "sampled_target_count": len(selected),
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
        f"- Candidate targets in pilot: **{payload['stats']['candidate_target_count']:,}**",
        f"- Sampled targets: **{payload['stats']['sampled_target_count']:,}**",
        f"- All incoming derivation edges retained: **{payload['stats']['sampled_incoming_edge_count']:,}**",
        f"- Pilot-affix edges: **{payload['stats']['sampled_pilot_edge_count']:,}**",
        f"- Other incoming edges retained for context: **{payload['stats']['sampled_other_incoming_edge_count']:,}**",
        f"- Review-required edges in sample: **{payload['stats']['sampled_review_required_edge_count']:,}**",
        f"- Non-review-required edges in sample: **{payload['stats']['sampled_non_review_required_edge_count']:,}**",
        f"- Pilot edges split: **{payload['stats']['sampled_pilot_review_required_edge_count']:,}** review-required, **{payload['stats']['sampled_pilot_non_review_required_edge_count']:,}** clean candidates",
        f"- Seed: `{payload['sampling']['seed']}`",
        f"- Sample size: {payload['sampling']['sample_per_populated_stratum_and_validation_bucket']} targets per populated stratum and validation bucket",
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
        "- Targets, not isolated edges, are sampled so every incoming MorphyNet derivation path for a selected target can be reviewed together.",
        "- Clean lexical-support candidates and review-required targets are separate sampling buckets.",
        "- Secondary flags are retained even when one primary stratum is assigned by precedence.",
        "- All selected-target incoming edge IDs and source-row evidence remain attached.",
        "- OEWN matches are pair-relatedness evidence only; they do not validate direction or sense.",
        "- This sample is a workload-selection aid, not an approval list.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True, help="Complete MorphyNet/OEWN JSONL.GZ review queue")
    parser.add_argument("--seed", default="boku-affix-pilot-2026-12-11-v1")
    parser.add_argument("--sample-per-stratum", type=int, default=20)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    records = list(read_jsonl_gzip(args.queue))
    payload = build_sample(records, seed=args.seed, sample_per_stratum=args.sample_per_stratum)
    payload["source"] = {
        "queue_filename": args.queue.name,
        "queue_sha256": sha256_file(args.queue),
        "queue_record_count": len(records),
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.write_text(render_report(payload), encoding="utf-8")


if __name__ == "__main__":
    main()
