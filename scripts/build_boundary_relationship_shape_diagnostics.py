#!/usr/bin/env python3
"""Create conservative relationship-shape diagnostics for boundary proposals.

Labels are review-routing hints only. This module never changes source edges,
family membership, approval fields, or human decisions.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

# Exact reviewed examples only. These are hypotheses, not linguistic decisions.
PARALLEL_FORMATION_PAIRS = {
    ("accelerate", "decelerate"),
    ("explosion", "implosion"),
    ("inflate", "deflate"),
    ("promote", "demote"),
    ("interpolate", "extrapolate"),
    ("complex", "multiplex"),
    ("broadcast", "cybercast"),
    ("broadcast", "multicast"),
    ("singleton", "multiton"),
    ("universe", "metaverse"),
    ("universe", "superverse"),
    ("navigation", "astrogation"),
    ("entertainment", "agritainment"),
    ("teleportation", "chronoportation"),
    ("predict", "retrodict"),
    ("prejudice", "postjudice"),
    ("prototype", "pretotype"),
}
LAYERED_DERIVATION_PAIRS = {
    ("accompany", "unaccompanied"),
    ("capsule", "encapsulation"),
}
COMPOUND_OR_LEXICALIZED_PAIRS = {
    ("destroy", "self-destruct"),
    ("educational", "co-ed"),
    ("electronics", "bionics"),
    ("transportation", "teleportation"),
    ("university", "multiversity"),
}
TECHNICAL_COMBINING_FORMS = {
    "ammonio", "baro", "boro", "calori", "chrono", "cryo", "cyber",
    "immuno", "lyso", "myo", "neuro", "pharmaco", "photo", "poly",
    "radio", "synapto", "tele", "topo", "xeno",
}


def normalized(value):
    return str(value or "").strip().casefold().replace("_", "")


def classify(record):
    source = record.get("source") or {}
    target = record.get("target") or {}
    relationship = record.get("relationship") or {}
    validation = record.get("validation") or {}
    triage = record.get("triage") or {}
    shape = triage.get("shape_triage") or {}
    source_lemma = source.get("lemma")
    target_lemma = target.get("lemma")
    source_pos = relationship.get("source_pos") or source.get("pos") or "unknown"
    target_pos = relationship.get("target_pos") or target.get("pos") or "unknown"
    pair = (normalized(source_lemma), normalized(target_lemma))
    reasons = set(validation.get("review_reasons", []))
    reasons.update(triage.get("validation_review_reasons", []))
    morpheme = normalized(relationship.get("morpheme", "")).strip("-")

    if source.get("placeholder") or target.get("placeholder"):
        category = "unresolved_placeholder_endpoint"
        rationale = "At least one endpoint is represented by a placeholder node, often because its required POS-specific node is missing; resolve the endpoint before linguistic review."
    elif not source_lemma or not target_lemma or source_pos == "unknown" or target_pos == "unknown":
        category = "unresolved_lemma_or_pos"
        rationale = "An endpoint lemma or POS is unresolved; do not infer a lexical node."
    elif "edge_pos_not_supported_by_wordnet" in reasons:
        category = "pos_evidence_not_supported_by_wordnet"
        rationale = "The proposed edge POS is not supported by the WordNet cross-check; this is a review flag, not proof the POS is wrong."
    elif any("pos" in reason for reason in reasons):
        category = "pos_evidence_needs_review"
        rationale = "Endpoint POS evidence is ambiguous or incomplete; inspect all lexical sources before assigning a definitive POS."
    elif pair in LAYERED_DERIVATION_PAIRS:
        category = "possible_layered_derivation"
        rationale = "Reviewed example suggests an intermediate or multi-step path; verify each direct edge independently."
    elif pair in PARALLEL_FORMATION_PAIRS:
        category = "possible_parallel_or_analogical_formation"
        rationale = "The pair may reflect a contrastive or analogical formation, prefix substitution, or an assimilated allomorph; verify whether the source is the direct base or a model form."
    elif pair in COMPOUND_OR_LEXICALIZED_PAIRS:
        category = "compound_or_lexicalized_form_candidate"
        rationale = "The pair may be a compound, lexicalized form, or coined construction; verify constituent boundaries and whether the source is a direct base."
    elif morpheme in TECHNICAL_COMBINING_FORMS:
        category = "technical_combining_form_candidate"
        rationale = "Morpheme label may represent a technical combining form; verify constituent boundaries and specialist evidence."
    elif shape.get("category") in {"prefix_plus_exact_base", "prefix_plus_near_base_edit_1", "prefix_plus_near_base_edit_2"}:
        category = "surface_alignment_only"
        rationale = "The string shape aligns with the proposed prefix and base; this is not morphological proof."
    elif shape.get("category") == "generic_placeholder_source":
        category = "unresolved_placeholder_endpoint"
        rationale = "The source is a generic prefix placeholder, not a lexical base."
    elif shape.get("category") == "no_obvious_surface_alignment":
        category = "surface_alignment_unresolved"
        rationale = "The proposed prefix/base relationship is not visible in the spelling; historical or source-specific evidence is needed."
    else:
        category = "surface_remainder_mismatch"
        rationale = "The target remainder differs from the source lemma; inspect allomorphy, intermediate forms, and source analysis."

    return {
        "edge_id": record["edge_id"],
        "source_lemma": source_lemma,
        "source_pos": source_pos,
        "target_lemma": target_lemma,
        "target_pos": target_pos,
        "morpheme": relationship.get("morpheme"),
        "source_rows": record.get("provenance", {}).get("source_rows", []),
        "component_priority": record.get("component_review_priority"),
        "triage_label": triage.get("label"),
        "shape_category": category,
        "rationale": rationale,
        "human_decision": record.get("human_decision", "pending"),
        "approved": record.get("approved", False),
        "production_approved": record.get("production_approved", False),
    }


def build(component_review):
    records = component_review.get("edge_records", [])
    seen = set()
    diagnostics = []
    counts = Counter()
    for record in records:
        edge_id = record.get("edge_id")
        if not edge_id or edge_id in seen:
            raise ValueError(f"Missing or duplicate edge ID: {edge_id!r}")
        seen.add(edge_id)
        diagnostic = classify(record)
        diagnostics.append(diagnostic)
        counts[diagnostic["shape_category"]] += 1

    diagnostics.sort(key=lambda item: (
        item.get("component_priority") or "",
        item.get("source_rows") or [],
        item["edge_id"],
    ))
    return {
        "schema_version": 2,
        "generated_by": "scripts/build_boundary_relationship_shape_diagnostics.py",
        "policy": {
            "diagnostic_only": True,
            "shape_labels_are_not_linguistic_decisions": True,
            "source_relationships_are_not_modified": True,
            "human_decisions_preserved": True,
            "no_approvals_or_rejections_created": True,
            "no_family_membership_created": True,
        },
        "stats": {
            "proposal_count": len(diagnostics),
            "shape_category_counts": dict(sorted(counts.items())),
            "pending_decisions": sum(x["human_decision"] == "pending" for x in diagnostics),
            "approved_proposals": sum(x["approved"] is True for x in diagnostics),
            "production_approvals": sum(x["production_approved"] is True for x in diagnostics),
        },
        "records": diagnostics,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-boundary-shape-diagnostics.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-boundary-shape-diagnostics.md"))
    args = parser.parse_args()
    result = build(json.loads(args.input.read_text(encoding="utf-8")))
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    stats = result["stats"]
    lines = [
        "# Boundary relationship-shape diagnostics", "",
        "Diagnostic-only labels for review routing. They do not validate or invalidate a relationship and do not modify source rows or decisions.", "",
        f"- Proposals: **{stats['proposal_count']:,}**",
        f"- Pending decisions: **{stats['pending_decisions']:,}**",
        f"- Approved proposals: **{stats['approved_proposals']:,}**",
        f"- Production approvals: **{stats['production_approvals']:,}**", "",
        "| Shape category | Proposals |", "|---|---:|",
    ]
    lines.extend(f"| {key} | {value:,} |" for key, value in result["stats"]["shape_category_counts"].items())
    lines += ["", "## Proposal diagnostics", "", "| Source → target | Morpheme | Category | Source row |", "|---|---|---|---:|"]
    for item in result["records"]:
        lines.append("| {}#{} → {}#{} | {} | {} | {} |".format(
            item["source_lemma"] or "[unresolved]", item["source_pos"],
            item["target_lemma"] or "[unresolved]", item["target_pos"],
            item["morpheme"] or "—", item["shape_category"],
            ", ".join(map(str, item["source_rows"])) or "—",
        ))
    lines += ["", "No source relationship, family boundary, approval, or human decision is changed by this report.", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"boundary_relationship_shape_diagnostics": stats}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
