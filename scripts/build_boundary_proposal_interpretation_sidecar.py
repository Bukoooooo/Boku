#!/usr/bin/env python3
"""Build a read-only interpretation sidecar for MorphyNet boundary proposals.

The sidecar is a review-routing aid, not an adjudicator. It preserves source-row
snapshots, does not write to inputs, and never emits approval/decision fields.
"""
import argparse
import json
from pathlib import Path

FORBIDDEN_OUTPUT_KEYS = {
    "human_decision", "approved", "rejected", "production_approved",
    "decision", "approval", "rejection",
}

SHAPE_HINTS = {
    "technical_combining_form_candidate": ["COMBINING_FORM"],
    "possible_layered_derivation": ["LAYERED_DERIVATION"],
    "possible_parallel_or_analogical_formation": ["ANALOGICAL_OR_CONTRASTIVE"],
    "compound_or_lexicalized_form_candidate": ["COMPOUND_OR_BLEND"],
    "surface_alignment_only": ["DIRECT_AFFIXATION"],
    "surface_remainder_mismatch": ["UNRESOLVED"],
    "surface_alignment_unresolved": ["UNRESOLVED"],
    "pos_evidence_needs_review": ["SENSE_OR_POS_MISMATCH"],
    "pos_evidence_not_supported_by_wordnet": ["SENSE_OR_POS_MISMATCH"],
    "unresolved_lemma_or_pos": ["UNRESOLVED"],
    "unresolved_placeholder_endpoint": ["SOURCE_ANOMALY"],
}



import re


def _normal_pair(value):
    parts = [part.strip() for part in value.split("→", 1)]
    if len(parts) != 2:
        return None
    def endpoint(text):
        text = text.strip().strip("`").strip()
        if "#" not in text:
            return None
        lemma, pos = text.rsplit("#", 1)
        return (lemma.strip().casefold(), pos.strip().casefold())
    left, right = endpoint(parts[0]), endpoint(parts[1])
    return (left, right) if left and right else None


def _plain_markdown(text):
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def read_research_notes(paths):
    notes = {}
    unmatched = []
    for path in paths:
        kind = path.name.replace(".md", "")
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.lstrip().startswith("|") or "→" not in line:
                continue
            code_spans = re.findall(r"`([^`]+)`", line)
            pair_text = next((span for span in code_spans if "→" in span and "#" in span), None)
            pair = _normal_pair(pair_text) if pair_text else None
            if not pair:
                continue
            links = [{"label": label.strip(), "url": url.strip()} for label, url in
                     re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", line)]
            cells = [_plain_markdown(cell) for cell in line.strip().strip("|").split("|")]
            summary = " | ".join(cells[1:])[:1400]
            record = {
                "document": path.as_posix(),
                "line": line_number,
                "note_kind": kind,
                "recorded_pair": pair_text,
                "summary": summary,
                "source_links_as_recorded": links,
                "source_links_independently_verified": False,
            }
            notes.setdefault(pair, []).append(record)
    return notes


def _index(records, label):
    result = {}
    for item in records:
        key = item.get("edge_id")
        if not key or key in result:
            raise ValueError(f"{label}: missing or duplicate edge_id {key!r}")
        result[key] = item
    return result


def _has_placeholder(proposal):
    for endpoint in (proposal.get("source") or {}, proposal.get("target") or {}):
        if endpoint.get("placeholder") or not endpoint.get("lemma"):
            return True
    return False


def _source_anomaly(proposal, audit, shape):
    return (
        _has_placeholder(proposal)
        or audit.get("verification_status") == "placeholder_endpoint_unresolved"
        or shape.get("shape_category") == "unresolved_placeholder_endpoint"
    )


def build(proposal_doc, audit_doc, shape_doc, research_notes=None):
    proposals = _index(proposal_doc.get("proposals", []), "proposals")
    audits = _index(audit_doc.get("records", []), "source-row audit")
    shapes = _index(shape_doc.get("records", []), "shape diagnostics")
    ids = set(proposals)
    if ids != set(audits) or ids != set(shapes):
        raise ValueError(
            "Input edge_id sets differ: "
            f"proposals-only={sorted(ids - set(audits) - set(shapes))[:5]}, "
            f"audit-only={sorted(set(audits) - ids)[:5]}, "
            f"shape-only={sorted(set(shapes) - ids)[:5]}"
        )

    records = []
    note_index = research_notes or {}
    matched_note_count = 0
    unmatched_note_proposals = []
    for edge_id in sorted(ids):
        proposal, audit, shape = proposals[edge_id], audits[edge_id], shapes[edge_id]
        anomaly = _source_anomaly(proposal, audit, shape)
        shape_category = shape.get("shape_category", "unclassified")
        relationship = proposal.get("relationship", {})
        raw_rows = audit.get("source_rows", [])
        note_keys = set()
        for raw_row in raw_rows:
            raw = raw_row.get("source_record", {})
            source_lemma = raw.get("source_lemma")
            source_pos = raw.get("source_pos")
            target_lemma = raw.get("target_lemma")
            target_pos = relationship.get("target_pos") or raw.get("target_pos")
            if source_lemma and source_pos and target_lemma and target_pos:
                note_keys.add((
                    (source_lemma.casefold(), source_pos.casefold()),
                    (target_lemma.casefold(), target_pos.casefold()),
                ))
        if not note_keys:
            source = proposal.get("source") or {}
            target = proposal.get("target") or {}
            source_lemma = source.get("lemma") or source.get("display_lemma")
            target_lemma = target.get("lemma") or target.get("display_lemma")
            source_pos = relationship.get("source_pos") or source.get("pos")
            target_pos = relationship.get("target_pos") or target.get("pos")
            if source_lemma and source_pos and target_lemma and target_pos:
                note_keys.add(((source_lemma.casefold(), source_pos.casefold()),
                               (target_lemma.casefold(), target_pos.casefold())))
        linked_notes = [note for key in sorted(note_keys) for note in note_index.get(key, [])]
        if linked_notes:
            matched_note_count += 1
        else:
            unmatched_note_proposals.append(edge_id)
        candidates = SHAPE_HINTS.get(shape_category, ["UNRESOLVED"])
        if anomaly:
            candidates = ["SOURCE_ANOMALY"]
        records.append({
            "proposal_id": edge_id,
            "endpoints": {
                "source_lemma": proposal.get("source", {}).get("lemma"),
                "source_display": proposal.get("source", {}).get("display_lemma"),
                "source_pos_as_proposed": proposal.get("relationship", {}).get("source_pos"),
                "target_lemma": proposal.get("target", {}).get("lemma"),
                "target_display": proposal.get("target", {}).get("display_lemma"),
                "target_pos_as_proposed": proposal.get("relationship", {}).get("target_pos"),
            },
            "source_snapshot": {
                "dataset": proposal.get("provenance", {}).get("dataset"),
                "source_url": proposal.get("provenance", {}).get("source_url"),
                "license": proposal.get("provenance", {}).get("license"),
                "source_sha256": proposal.get("provenance", {}).get("source_sha256"),
                "source_rows": proposal.get("provenance", {}).get("source_rows", []),
                "audit_verification_status": audit.get("verification_status"),
                "audit_source_rows": audit.get("source_rows", []),
            },
            "research_note_links": linked_notes,
            "diagnostic_snapshot": {
                "component_priority": audit.get("component_priority"),
                "triage_label": shape.get("triage_label"),
                "shape_category": shape_category,
                "shape_rationale": shape.get("rationale"),
            },
            "research_interpretation": {
                "primary_class": "SOURCE_ANOMALY" if anomaly else "UNRESOLVED",
                "candidate_classes_for_human_review": candidates,
                "evidence_level": "E0_UNRESOLVED",
                "basis": (
                    "Source endpoint or source-row integrity requires resolution before "
                    "the proposed lexical relationship can be assessed."
                    if anomaly else
                    "Existing automated diagnostics and local research notes do not, "
                    "by themselves, establish a sourced formation or directed relationship."
                ),
                "not_a_decision": True,
            },
        })

    return {
        "schema_version": 1,
        "generated_by": "scripts/build_boundary_proposal_interpretation_sidecar.py",
        "input_snapshot": {
            "proposal_count": len(proposals),
            "proposal_schema_version": proposal_doc.get("schema_version"),
            "source_audit_schema_version": audit_doc.get("schema_version"),
            "shape_diagnostics_schema_version": shape_doc.get("schema_version"),
        },
        "policy": {
            "read_only_inputs": True,
            "diagnostic_hints_are_not_linguistic_evidence": True,
            "candidate_classes_require_human_review": True,
            "no_approval_or_rejection_fields": True,
            "no_production_family_edges": True,
            "evidence_level_requires_external_formation_sources": True,
        },
        "stats": {
            "proposal_count": len(records),
            "proposals_with_linked_research_notes": matched_note_count,
            "proposals_without_linked_research_notes": len(unmatched_note_proposals),
            "unmatched_proposal_ids": unmatched_note_proposals,
            "source_anomaly_routing_count": sum(
                r["research_interpretation"]["primary_class"] == "SOURCE_ANOMALY"
                for r in records
            ),
            "unresolved_research_count": sum(
                r["research_interpretation"]["primary_class"] == "UNRESOLVED"
                for r in records
            ),
            "e0_count": sum(
                r["research_interpretation"]["evidence_level"] == "E0_UNRESOLVED"
                for r in records
            ),
            "human_adjudications_created": 0,
            "production_edges_created": 0,
        },
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposals", type=Path, required=True)
    parser.add_argument("--source-audit", type=Path, required=True)
    parser.add_argument("--shape-diagnostics", type=Path, required=True)
    parser.add_argument("--research-note", type=Path, action="append", default=[])
    parser.add_argument("--out-json", type=Path, default=Path(
        "build/word-family-boundary-interpretation-sidecar.json"
    ))
    args = parser.parse_args()
    result = build(
        json.loads(args.proposals.read_text(encoding="utf-8")),
        json.loads(args.source_audit.read_text(encoding="utf-8")),
        json.loads(args.shape_diagnostics.read_text(encoding="utf-8")),
        read_research_notes(args.research_note),
    )
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result["stats"], sort_keys=True))


if __name__ == "__main__":
    main()
