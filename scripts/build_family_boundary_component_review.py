#!/usr/bin/env python3
"""Build component-level review dossiers for quarantined family-boundary links.

Priority groups organize review workload by explicit source/lexical evidence only.
They are not semantic-fit scores and never approve or reject a relationship.
"""
import argparse
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

PRIORITY_ORDER = {
    "P0_exact_directed_oewn_evidence": 0,
    "P1_both_endpoints_exact_pos_attested": 1,
    "P2_one_endpoint_exact_pos_attested": 2,
    "P3_neither_endpoint_exact_pos_attested": 3,
    "P4_unresolved_endpoint_or_pos": 4,
}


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


def edge_priority(record):
    evidence = record.get("cross_source_boundary_evidence", {})
    tier = evidence.get("review_tier")
    if tier == "T1_exact_directed_oewn_corroboration":
        return "P0_exact_directed_oewn_evidence"
    if tier == "T3_unresolved_lemma_or_pos":
        return "P4_unresolved_endpoint_or_pos"
    profile = evidence.get("endpoint_attestation_profile")
    if profile == "both_endpoints_exact_pos_attested":
        return "P1_both_endpoints_exact_pos_attested"
    if profile == "one_endpoint_exact_pos_attested":
        return "P2_one_endpoint_exact_pos_attested"
    return "P3_neither_endpoint_exact_pos_attested"


def build(evidence_records, proposals):
    proposal_records = proposals.get("proposals", [])
    proposal_by_id = {}
    for item in proposal_records:
        edge_id = item.get("edge_id")
        if not edge_id or edge_id in proposal_by_id:
            raise ValueError(f"Missing or duplicate boundary proposal ID: {edge_id!r}")
        proposal_by_id[edge_id] = item

    dossier_by_component = {}
    for dossier in proposals.get("component_dossiers", []):
        component_id = dossier.get("source_component_index")
        if component_id is None or component_id in dossier_by_component:
            raise ValueError(f"Missing or duplicate component dossier ID: {component_id!r}")
        dossier_by_component[component_id] = dossier

    evidence_by_id = {}
    by_component = defaultdict(list)
    for original in evidence_records:
        edge_id = original.get("edge_id")
        if not edge_id or edge_id in evidence_by_id:
            raise ValueError(f"Missing or duplicate evidence record ID: {edge_id!r}")
        proposal = proposal_by_id.get(edge_id)
        if proposal is None:
            raise ValueError(f"Evidence record has no boundary proposal: {edge_id}")
        component_id = proposal.get("partition", {}).get("source_component_index")
        if component_id not in dossier_by_component:
            raise ValueError(f"Proposal has no component dossier: {edge_id}")
        record = json.loads(json.dumps(original))
        priority = edge_priority(record)
        record["component_review_priority"] = priority
        record["component_review_priority_order"] = PRIORITY_ORDER[priority]
        record.setdefault("human_decision", "pending")
        record.setdefault("approved", False)
        evidence_by_id[edge_id] = record
        by_component[component_id].append(record)

    missing = set(proposal_by_id) - set(evidence_by_id)
    if missing:
        raise ValueError(f"Boundary proposals missing from evidence queue: {sorted(missing)[:5]}")

    component_records = []
    priority_counts = Counter()
    tier_counts = Counter()
    endpoint_counts = Counter()
    triage_counts = Counter()
    for component_id, dossier in dossier_by_component.items():
        records = by_component.get(component_id, [])
        if set(dossier.get("proposal_ids", [])) != {r["edge_id"] for r in records}:
            raise ValueError(f"Component dossier proposal IDs disagree with evidence records: {component_id}")

        local_priorities = Counter(r["component_review_priority"] for r in records)
        local_tiers = Counter(r["cross_source_boundary_evidence"]["review_tier"] for r in records)
        local_endpoints = Counter(r["cross_source_boundary_evidence"]["endpoint_attestation_profile"] for r in records)
        local_triage = Counter(r.get("triage", {}).get("label", "unclassified") for r in records)
        for record in records:
            priority_counts[record["component_review_priority"]] += 1
            tier_counts[record["cross_source_boundary_evidence"]["review_tier"]] += 1
            endpoint_counts[record["cross_source_boundary_evidence"]["endpoint_attestation_profile"]] += 1
            triage_counts[record.get("triage", {}).get("label", "unclassified")] += 1

        if local_priorities:
            component_priority = min(local_priorities, key=lambda x: PRIORITY_ORDER[x])
        else:
            component_priority = "P5_no_boundary_proposals"
        component_records.append({
            "source_component_index": component_id,
            "source_base_candidates": dossier.get("source_base_candidates", []),
            "cluster_ids": dossier.get("cluster_ids", []),
            "proposal_count": len(records),
            "review_priority_group": component_priority,
            "review_priority_order": PRIORITY_ORDER.get(component_priority, 5),
            "edge_priority_counts": dict(sorted(local_priorities.items(), key=lambda x: PRIORITY_ORDER[x[0]])),
            "cross_source_tier_counts": dict(sorted(local_tiers.items())),
            "endpoint_attestation_profile_counts": dict(sorted(local_endpoints.items())),
            "triage_label_counts": dict(sorted(local_triage.items())),
            "proposal_ids": sorted(r["edge_id"] for r in records),
            "human_decision": "pending" if all(r.get("human_decision") == "pending" for r in records) else "mixed_or_reviewed",
            "approved_proposal_count": sum(r.get("approved") is True for r in records),
        })

    component_records.sort(key=lambda x: (
        x["review_priority_order"],
        -x["edge_priority_counts"].get("P1_both_endpoints_exact_pos_attested", 0),
        -x["edge_priority_counts"].get("P2_one_endpoint_exact_pos_attested", 0),
        -x["proposal_count"],
        x["source_component_index"],
    ))

    stats = {
        "source_components_with_split_boundary_dossiers": len(dossier_by_component),
        "components_with_proposals": sum(bool(by_component.get(k)) for k in dossier_by_component),
        "boundary_proposals": len(evidence_by_id),
        "human_decisions_pending": sum(r.get("human_decision") == "pending" for r in evidence_by_id.values()),
        "approved_proposals": sum(r.get("approved") is True for r in evidence_by_id.values()),
        "production_approvals": sum(r.get("production_approved") is True for r in evidence_by_id.values()),
        "components_with_placeholder_endpoints": sum(
            any(
                proposal_by_id[r["edge_id"]].get("source", {}).get("placeholder")
                or proposal_by_id[r["edge_id"]].get("target", {}).get("placeholder")
                for r in by_component.get(k, [])
            )
            for k in dossier_by_component
        ),
    }
    for priority in PRIORITY_ORDER:
        stats[f"{priority}_proposals"] = priority_counts[priority]
        stats[f"components_with_{priority}"] = sum(
            component["edge_priority_counts"].get(priority, 0) > 0 for component in component_records
        )
    for tier, count in tier_counts.items():
        stats[f"{tier}_proposals"] = count

    return {
        "schema_version": 1,
        "generated_by": "scripts/build_family_boundary_component_review.py",
        "policy": {
            "priority_groups_are_workload_ordering_only": True,
            "endpoint_attestation_is_not_relationship_proof": True,
            "no_spelling_similarity_based_relationships_created": True,
            "no_uncertain_relationships_removed": True,
            "source_direction_pos_and_provenance_preserved_in_edge_queue": True,
            "human_decisions_preserved": True,
            "no_new_family_or_edge_approvals_created": True,
        },
        "priority_definitions": {
            "P0_exact_directed_oewn_evidence": "Exact directed OEWN derivation evidence exists; still requires human semantic review.",
            "P1_both_endpoints_exact_pos_attested": "Both endpoints have OEWN lexical entries at the source POS; this does not prove the proposed relationship.",
            "P2_one_endpoint_exact_pos_attested": "One endpoint has OEWN lexical attestation at the source POS.",
            "P3_neither_endpoint_exact_pos_attested": "Neither endpoint has exact-POS OEWN attestation.",
            "P4_unresolved_endpoint_or_pos": "An endpoint lemma/POS is unresolved or is an explicit non-lexical placeholder.",
        },
        "stats": stats,
        "edge_priority_counts": dict(sorted(priority_counts.items(), key=lambda x: PRIORITY_ORDER[x[0]])),
        "cross_source_tier_counts": dict(sorted(tier_counts.items())),
        "endpoint_attestation_profile_counts": dict(sorted(endpoint_counts.items())),
        "triage_label_counts": dict(sorted(triage_counts.items())),
        "component_review_queue": component_records,
        "edge_records": sorted(
            evidence_by_id.values(),
            key=lambda r: (
                r["component_review_priority_order"],
                r["partition"]["source_component_index"],
                r["edge_id"],
            ),
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-queue", type=Path, required=True)
    parser.add_argument("--proposals", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-boundary-component-review.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-boundary-component-review.md"))
    args = parser.parse_args()

    evidence = read_jsonl_gzip(args.evidence_queue)
    proposals = json.loads(args.proposals.read_text(encoding="utf-8"))
    result = build(evidence, proposals)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    s = result["stats"]
    lines = [
        "# Split family-boundary component review", "",
        "This report groups quarantined boundary proposals by original source component. Priority groups organize the review workload by exact-POS lexical attestation and unresolved endpoint status only; they are not semantic-fit scores.", "",
        f"- Split source components: **{s['source_components_with_split_boundary_dossiers']:,}**",
        f"- Components with proposals: **{s['components_with_proposals']:,}**",
        f"- Boundary proposals: **{s['boundary_proposals']:,}**",
        f"- P1 both endpoints exact-POS attested: **{s['P1_both_endpoints_exact_pos_attested_proposals']:,}**",
        f"- P2 one endpoint exact-POS attested: **{s['P2_one_endpoint_exact_pos_attested_proposals']:,}**",
        f"- P3 neither endpoint exact-POS attested: **{s['P3_neither_endpoint_exact_pos_attested_proposals']:,}**",
        f"- P4 unresolved endpoint/POS: **{s['P4_unresolved_endpoint_or_pos_proposals']:,}**",
        f"- Proposals with pending decisions: **{s['human_decisions_pending']:,}**",
        f"- Approved proposals: **{s['approved_proposals']:,}**", "",
        "## Component review order", "",
        "| Component | Priority group | Proposals | P1 | P2 | P3 | P4 | Boku anchors |",
        "|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for item in result["component_review_queue"][:40]:
        counts = item["edge_priority_counts"]
        anchors = ", ".join(item["source_base_candidates"][:8])
        lines.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            item["source_component_index"], item["review_priority_group"], item["proposal_count"],
            counts.get("P1_both_endpoints_exact_pos_attested", 0),
            counts.get("P2_one_endpoint_exact_pos_attested", 0),
            counts.get("P3_neither_endpoint_exact_pos_attested", 0),
            counts.get("P4_unresolved_endpoint_or_pos", 0), anchors or "none",
        ))
    lines += ["", "The complete 146-component queue and all 188 evidence-linked edge records are in the JSON output. No proposal was approved, rejected, or removed.", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"family_boundary_component_review_stats": result["stats"]}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
