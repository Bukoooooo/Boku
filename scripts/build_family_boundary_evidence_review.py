#!/usr/bin/env python3
"""Join split-boundary proposals to MorphyNet/OEWN review tiers and near-match evidence.

This is a diagnostic review aid. Missing OEWN relations are never treated as
negative evidence, and no source edge or family is approved or rejected.
"""
import argparse
import gzip
import json
from collections import Counter
from pathlib import Path


def read_jsonl_gzip(path):
    records = []
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if line.strip():
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at {path}:{line_number}: {exc}") from exc
    return records


def unique_index(records, label):
    result = {}
    for item in records:
        edge_id = item.get("edge_id")
        if not edge_id or edge_id in result:
            raise ValueError(f"Missing or duplicate {label} edge ID: {edge_id!r}")
        result[edge_id] = item
    return result


def build(proposals, queue_path, near_matches_path):
    proposal_records = proposals.get("proposals", [])
    proposal_index = unique_index(proposal_records, "proposal")
    queue_index = unique_index(read_jsonl_gzip(queue_path), "review queue")
    near_index = unique_index(read_jsonl_gzip(near_matches_path), "near-match audit")

    output = []
    stats = Counter()
    tier_by_triage = Counter()
    endpoint_profiles = Counter()
    near_categories = Counter()

    for original in proposal_records:
        edge_id = original["edge_id"]
        queue_item = queue_index.get(edge_id)
        if queue_item is None:
            raise ValueError(f"Boundary proposal missing from complete MorphyNet queue: {edge_id}")

        tier = queue_item.get("cross_source_review_tier")
        if tier not in {
            "T1_exact_directed_oewn_corroboration",
            "T2_no_exact_oewn_pair_match",
            "T3_unresolved_lemma_or_pos",
        }:
            raise ValueError(f"Unknown cross-source tier for {edge_id}: {tier!r}")

        near = near_index.get(edge_id)
        if tier == "T2_no_exact_oewn_pair_match" and near is None:
            raise ValueError(f"T2 boundary proposal missing from near-match audit: {edge_id}")
        if near is not None and near.get("cross_source_review_tier") != tier:
            raise ValueError(f"Near-match tier disagrees with complete queue for {edge_id}")

        item = json.loads(json.dumps(original))
        oewn = item.get("oewn_2025_evidence", {})
        source_status = oewn.get("source_endpoint", {}).get("status", "not_enriched")
        target_status = oewn.get("target_endpoint", {}).get("status", "not_enriched")
        source_exact = source_status == "attested_exact_pos"
        target_exact = target_status == "attested_exact_pos"
        if source_exact and target_exact:
            endpoint_profile = "both_endpoints_exact_pos_attested"
        elif source_exact or target_exact:
            endpoint_profile = "one_endpoint_exact_pos_attested"
        else:
            endpoint_profile = "neither_endpoint_exact_pos_attested"

        near_categories_for_edge = near.get("alternative_match_categories", []) if near else []
        for category in near_categories_for_edge:
            near_categories[category] += 1

        triage_label = item.get("triage", {}).get("label", "unclassified")
        tier_by_triage[(triage_label, tier)] += 1
        endpoint_profiles[endpoint_profile] += 1
        stats[tier] += 1
        stats["proposals_with_placeholder_endpoint"] += int(
            bool(item.get("source", {}).get("placeholder") or item.get("target", {}).get("placeholder"))
        )
        stats["proposals_with_near_match_records"] += int(
            bool(near and near.get("alternative_oewn_relation_record_count", 0))
        )
        stats["alternative_oewn_relation_records"] += (
            near.get("alternative_oewn_relation_record_count", 0) if near else 0
        )
        stats["exact_directed_oewn_relation_records"] += queue_item.get("oewn_derivation_record_count", 0)

        item["cross_source_boundary_evidence"] = {
            "review_tier": tier,
            "queue_source_lemma": queue_item.get("source_lemma"),
            "queue_source_pos": queue_item.get("source_pos"),
            "queue_target_lemma": queue_item.get("target_lemma"),
            "queue_target_pos": queue_item.get("target_pos"),
            "exact_directed_oewn_relation_record_count": queue_item.get("oewn_derivation_record_count", 0),
            "near_match_categories": near_categories_for_edge,
            "alternative_oewn_relation_record_count": (
                near.get("alternative_oewn_relation_record_count", 0) if near else 0
            ),
            "endpoint_attestation_profile": endpoint_profile,
            "source_endpoint_status": source_status,
            "target_endpoint_status": target_status,
            "interpretation": (
                "No exact directed OEWN pair match is not negative evidence."
                if tier == "T2_no_exact_oewn_pair_match" else
                "One or more endpoint lemma/POS fields are unresolved; this is not rejection evidence."
                if tier == "T3_unresolved_lemma_or_pos" else
                "Exact directed OEWN corroboration is evidence only, not an approval."
            ),
        }
        item.setdefault("human_decision", "pending")
        item.setdefault("approved", False)
        output.append(item)

    missing_near_ids = set(near_index) - set(queue_index)
    if missing_near_ids:
        raise ValueError(f"Near-match audit contains IDs absent from complete queue: {sorted(missing_near_ids)[:5]}")

    stats["proposals"] = len(output)
    stats["proposals_with_both_endpoints_exact_pos_attested"] = endpoint_profiles["both_endpoints_exact_pos_attested"]
    stats["proposals_with_one_endpoint_exact_pos_attested"] = endpoint_profiles["one_endpoint_exact_pos_attested"]
    stats["proposals_with_neither_endpoint_exact_pos_attested"] = endpoint_profiles["neither_endpoint_exact_pos_attested"]
    stats["human_decisions_pending"] = sum(x.get("human_decision") == "pending" for x in output)
    stats["approved_proposals"] = sum(x.get("approved") is True for x in output)
    stats["production_approvals"] = sum(x.get("production_approved") is True for x in output)

    tier_summary = {k: stats[k] for k in (
        "T1_exact_directed_oewn_corroboration",
        "T2_no_exact_oewn_pair_match",
        "T3_unresolved_lemma_or_pos",
    )}
    return {
        "schema_version": 1,
        "generated_by": "scripts/build_family_boundary_evidence_review.py",
        "policy": {
            "diagnostic_only": True,
            "no_oewn_match_is_negative_evidence": True,
            "near_matches_are_not_exact_corroboration": True,
            "source_direction_and_pos_are_not_rewritten": True,
            "all_proposals_remain_pending": True,
            "no_new_family_or_edge_approvals_created": True,
            "no_proposals_removed": True,
        },
        "stats": dict(stats),
        "tier_counts": tier_summary,
        "endpoint_attestation_profiles": dict(sorted(endpoint_profiles.items())),
        "near_match_category_counts": dict(sorted(near_categories.items())),
        "triage_by_cross_source_tier": [
            {"triage_label": label, "cross_source_review_tier": tier, "count": count}
            for (label, tier), count in sorted(tier_by_triage.items())
        ],
        "records": output,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposals", type=Path, required=True)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--near-matches", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, default=Path("build/word-family-boundary-evidence-review.jsonl.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/word-family-boundary-evidence-review.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-boundary-evidence-review.md"))
    args = parser.parse_args()

    result = build(json.loads(args.proposals.read_text(encoding="utf-8")), args.queue, args.near_matches)
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.out_gzip, "wt", encoding="utf-8", newline="") as stream:
        for record in result["records"]:
            stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    summary = {k: v for k, v in result.items() if k != "records"}
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    s = result["stats"]
    lines = [
        "# Family-boundary cross-source evidence review", "",
        "Diagnostic-only join of split-boundary proposals, the complete MorphyNet/OEWN queue, and OEWN near-match audit. No relationship is approved or rejected.", "",
        f"- Proposals: **{s['proposals']:,}**",
        f"- T1 exact directed OEWN corroboration: **{s.get('T1_exact_directed_oewn_corroboration', 0):,}**",
        f"- T2 no exact OEWN pair match: **{s.get('T2_no_exact_oewn_pair_match', 0):,}**",
        f"- T3 unresolved lemma/POS: **{s.get('T3_unresolved_lemma_or_pos', 0):,}**",
        f"- Both endpoints attested at exact POS: **{s['proposals_with_both_endpoints_exact_pos_attested']:,}**",
        f"- One endpoint attested at exact POS: **{s['proposals_with_one_endpoint_exact_pos_attested']:,}**",
        f"- Neither endpoint attested at exact POS: **{s['proposals_with_neither_endpoint_exact_pos_attested']:,}**",
        f"- Proposals with placeholder endpoints: **{s['proposals_with_placeholder_endpoint']:,}**",
        f"- Alternative OEWN relation records: **{s['alternative_oewn_relation_records']:,}**",
        f"- Pending decisions: **{s['human_decisions_pending']:,}**",
        f"- Approvals: **{s['approved_proposals']:,}**", "",
        "## Triage label by cross-source tier", "",
        "| Triage label | Cross-source tier | Proposals |", "|---|---|---:|",
    ]
    lines += [
        f"| {x['triage_label']} | {x['cross_source_review_tier']} | {x['count']:,} |"
        for x in result["triage_by_cross_source_tier"]
    ]
    lines += ["", "## Endpoint attestation profiles", "", "| Profile | Proposals |", "|---|---:|"]
    lines += [f"| {k} | {v:,} |" for k, v in result["endpoint_attestation_profiles"].items()]
    lines += ["", "T2 absence is not negative evidence. T3 means the source pair is unresolved. Exact POS attestation is lexical evidence, not proof of a derivational relationship. Every proposal remains pending.", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"family_boundary_evidence_review_stats": result["stats"]}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
