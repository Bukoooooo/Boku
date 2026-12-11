#!/usr/bin/env python3
"""Apply research-only structured preassessments to the boundary interpretation sidecar.

Preassessments may identify a proposal by exact edge_id or by an exact
source-lemma/POS → target-lemma/POS tuple. This layer never records human
decisions, approvals, or production edges.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


ALLOWED_CLASSES = {
    "DIRECT_AFFIXATION",
    "LAYERED_DERIVATION",
    "COMBINING_FORM",
    "COMPOUND_OR_BLEND",
    "CLIPPING_OR_BACKFORMATION",
    "ANALOGICAL_OR_CONTRASTIVE",
    "HISTORICAL_FORMATION",
    "SHARED_ETYMOLOGICAL_BASE",
    "INFLECTION_OR_VARIANT",
    "SENSE_OR_POS_MISMATCH",
    "SOURCE_ANOMALY",
    "UNRELATED_OR_FALSE",
    "UNRESOLVED",
}
ALLOWED_EVIDENCE_LEVELS = {
    "E0_UNRESOLVED",
    "E1_LEXICAL_ATTESTATION",
    "E2_FORMATION_ANALYSIS",
    "E3_DIRECTIONAL_RELATION",
    "E4_INDEPENDENT_CORROBORATION",
}
ALLOWED_RECOMMENDATIONS = {
    "candidate_for_acceptance_review",
    "candidate_for_non_derivational_relation",
    "candidate_for_rejection_review",
    "insufficient_evidence",
}
FORBIDDEN_KEYS = {
    "decision",
    "human_decision",
    "human_review_status",
    "human_reviewer",
    "human_review_date",
    "human_notes",
    "edge_approved",
    "production_approved",
    "approved",
    "rejected",
    "approval",
}
PAIR_IDENTITY_FIELDS = ("source_lemma", "source_pos", "target_lemma", "target_pos")
REQUIRED_FIELDS = {
    "primary_class",
    "secondary_flags",
    "evidence_level",
    "evidence_direction",
    "provisional_recommendation",
    "formation_path",
    "supporting_evidence",
    "contrary_evidence",
    "unresolved_questions",
    "next_research_action",
    "evidence_note_path",
}


def _reject_forbidden_keys(value: Any, path: str = "root") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key in FORBIDDEN_KEYS:
                raise ValueError(f"Forbidden decision/approval field at {path}.{key}")
            _reject_forbidden_keys(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            _reject_forbidden_keys(child, f"{path}[{index}]")


def preassessment_identity(record: dict[str, Any]) -> str:
    if record.get("edge_id"):
        return record["edge_id"]
    if all(record.get(field) for field in PAIR_IDENTITY_FIELDS):
        source, source_pos, target, target_pos = (
            str(record[field]).strip() for field in PAIR_IDENTITY_FIELDS
        )
        return f"pair:{source.casefold()}#{source_pos.casefold()}->{target.casefold()}#{target_pos.casefold()}"
    raise ValueError("Preassessment must include edge_id or all four exact endpoint identity fields")


def validate_preassessment(record: dict[str, Any]) -> None:
    missing = REQUIRED_FIELDS - set(record)
    if missing:
        raise ValueError(f"Preassessment {record.get('edge_id', '<pair>')} missing fields: {sorted(missing)}")
    _reject_forbidden_keys(record, f"preassessment[{record.get('edge_id', '<pair>')}]")
    preassessment_identity(record)
    if record.get("edge_id") is not None and (not isinstance(record["edge_id"], str) or not record["edge_id"]):
        raise ValueError("edge_id must be a non-empty string when supplied")
    if record["primary_class"] not in ALLOWED_CLASSES:
        raise ValueError(f"Unsupported primary_class: {record['primary_class']}")
    if record["evidence_level"] not in ALLOWED_EVIDENCE_LEVELS:
        raise ValueError(f"Unsupported evidence_level: {record['evidence_level']}")
    if record["provisional_recommendation"] not in ALLOWED_RECOMMENDATIONS:
        raise ValueError(f"Unsupported provisional_recommendation: {record['provisional_recommendation']}")
    if not isinstance(record["secondary_flags"], list) or not all(isinstance(x, str) for x in record["secondary_flags"]):
        raise ValueError("secondary_flags must be a list of strings")
    if not isinstance(record["unresolved_questions"], list) or not all(isinstance(x, str) for x in record["unresolved_questions"]):
        raise ValueError("unresolved_questions must be a list of strings")
    for key in ("evidence_direction", "formation_path", "supporting_evidence", "contrary_evidence", "next_research_action", "evidence_note_path"):
        if not isinstance(record[key], str):
            raise ValueError(f"{key} must be a string")
    if "proposal_tier" in record and not isinstance(record["proposal_tier"], str):
        raise ValueError("proposal_tier must be a string when supplied")


def load_preassessments(path: Path) -> dict[str, dict[str, Any]]:
    document = json.loads(path.read_text(encoding="utf-8"))
    _reject_forbidden_keys(document, "preassessment_document")
    if document.get("schema_version") != 1:
        raise ValueError("Unsupported boundary preassessment schema_version")
    records = document.get("records")
    if not isinstance(records, list):
        raise ValueError("Preassessment document must contain a records list")
    indexed: dict[str, dict[str, Any]] = {}
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Every preassessment record must be an object")
        validate_preassessment(record)
        identity = preassessment_identity(record)
        if identity in indexed:
            raise ValueError(f"Duplicate preassessment identity: {identity}")
        indexed[identity] = record
    return indexed


def _endpoint_identity(record: dict[str, Any]) -> tuple[str, str, str, str] | None:
    endpoints = record.get("endpoints") or {}
    values = (
        endpoints.get("source_lemma"),
        endpoints.get("source_pos_as_proposed"),
        endpoints.get("target_lemma"),
        endpoints.get("target_pos_as_proposed"),
    )
    if not all(values):
        return None
    return (
        str(values[0]).casefold(),
        str(values[1]).casefold(),
        str(values[2]).casefold(),
        str(values[3]).casefold(),
    )


def apply_preassessments(
    sidecar: dict[str, Any],
    preassessments: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    _reject_forbidden_keys(sidecar, "sidecar_input")
    records = sidecar.get("records")
    if not isinstance(records, list):
        raise ValueError("Sidecar must contain a records list")
    by_id: dict[str, dict[str, Any]] = {}
    endpoint_index: dict[tuple[str, str, str, str], list[str]] = {}
    for record in records:
        proposal_id = record.get("proposal_id")
        if not proposal_id or proposal_id in by_id:
            raise ValueError(f"Missing or duplicate sidecar proposal_id: {proposal_id}")
        by_id[proposal_id] = record
        endpoint_key = _endpoint_identity(record)
        if endpoint_key:
            endpoint_index.setdefault(endpoint_key, []).append(proposal_id)

    resolved_preassessments: dict[str, dict[str, Any]] = {}
    for preassessment in preassessments.values():
        if preassessment.get("edge_id"):
            proposal_id = preassessment["edge_id"]
            if proposal_id not in by_id:
                raise ValueError(f"Preassessment references unknown proposal ID: {proposal_id}")
        else:
            pair_key = tuple(str(preassessment[field]).casefold() for field in PAIR_IDENTITY_FIELDS)
            matches = endpoint_index.get(pair_key, [])
            if len(matches) != 1:
                raise ValueError(
                    f"Exact endpoint identity {pair_key} matched {len(matches)} proposals; expected exactly one"
                )
            proposal_id = matches[0]
        if proposal_id in resolved_preassessments:
            raise ValueError(f"Multiple preassessments resolve to proposal ID: {proposal_id}")
        resolved_preassessments[proposal_id] = preassessment

    evidence_levels: Counter[str] = Counter()
    recommendations: Counter[str] = Counter()
    tiers: Counter[str] = Counter()
    identity_types: Counter[str] = Counter()
    for proposal_id, preassessment in resolved_preassessments.items():
        record = by_id[proposal_id]
        interpretation = record.get("research_interpretation", {})
        if interpretation.get("primary_class") == "SOURCE_ANOMALY":
            raise ValueError(f"Cannot preassess unresolved source anomaly: {proposal_id}")
        note_path = preassessment["evidence_note_path"]
        note_links = record.get("research_note_links", [])
        matching_notes = [note for note in note_links if note.get("document") == note_path]
        if not matching_notes:
            raise ValueError(f"No linked evidence note {note_path!r} for proposal {proposal_id}")

        source_links = []
        seen_urls = set()
        for note in matching_notes:
            for source in note.get("source_links_as_recorded", []):
                url = source.get("url")
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    source_links.append(source)

        candidate_classes = list(dict.fromkeys(
            [preassessment["primary_class"], *preassessment["secondary_flags"],
             *interpretation.get("candidate_classes_for_human_review", [])]
        ))
        interpretation.update({
            "primary_class": preassessment["primary_class"],
            "secondary_flags": preassessment["secondary_flags"],
            "candidate_classes_for_human_review": candidate_classes,
            "evidence_level": preassessment["evidence_level"],
            "evidence_direction": preassessment["evidence_direction"],
            "provisional_recommendation": preassessment["provisional_recommendation"],
            "formation_path": preassessment["formation_path"],
            "supporting_evidence": preassessment["supporting_evidence"],
            "contrary_evidence": preassessment["contrary_evidence"],
            "unresolved_questions": preassessment["unresolved_questions"],
            "next_research_action": preassessment["next_research_action"],
            "evidence_note_path": note_path,
            "evidence_note_kind": matching_notes[0].get("note_kind"),
            "evidence_sources_linked_from_note": source_links,
            "preassessment_tier": preassessment.get("proposal_tier"),
            "preassessment_applied": True,
            "not_a_decision": True,
        })
        record["research_interpretation"] = interpretation
        evidence_levels[preassessment["evidence_level"]] += 1
        recommendations[preassessment["provisional_recommendation"]] += 1
        if preassessment.get("proposal_tier"):
            tiers[preassessment["proposal_tier"]] += 1
        identity_types["edge_id" if preassessment.get("edge_id") else "exact_endpoint_tuple"] += 1

    sidecar["preassessment_policy"] = {
        "schema_version": 1,
        "preassessments_are_provisional_not_decisions": True,
        "human_review_required_for_every_proposal": True,
        "human_decisions_created": 0,
        "production_approvals_created": 0,
        "unmatched_proposals_remain_at_original_interpretation": True,
        "pair_matching_requires_unique_lemma_and_pos_endpoints": True,
    }
    stats = sidecar.setdefault("stats", {})
    stats["proposals_with_structured_preassessment"] = len(resolved_preassessments)
    stats["preassessment_evidence_level_counts"] = dict(sorted(evidence_levels.items()))
    stats["preassessment_recommendation_counts"] = dict(sorted(recommendations.items()))
    stats["preassessment_tier_counts"] = dict(sorted(tiers.items()))
    stats["preassessment_identity_type_counts"] = dict(sorted(identity_types.items()))
    stats["human_adjudications_created"] = 0
    stats["production_edges_created"] = 0
    _reject_forbidden_keys(sidecar, "sidecar_output")
    return sidecar


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sidecar-json", type=Path, required=True)
    parser.add_argument("--preassessments", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    args = parser.parse_args()

    sidecar = json.loads(args.sidecar_json.read_text(encoding="utf-8"))
    preassessments = load_preassessments(args.preassessments)
    output = apply_preassessments(sidecar, preassessments)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "proposals": len(output["records"]),
        "preassessed": output["stats"]["proposals_with_structured_preassessment"],
        "evidence_levels": output["stats"]["preassessment_evidence_level_counts"],
        "recommendations": output["stats"]["preassessment_recommendation_counts"],
        "tiers": output["stats"]["preassessment_tier_counts"],
        "human_adjudications_created": 0,
        "production_edges_created": 0,
    }, indent=2))


if __name__ == "__main__":
    main()
