#!/usr/bin/env python3
"""Create evidence-complete, diagnostic-only proposals for split family boundaries."""
import argparse
import json
from collections import Counter
from pathlib import Path

INFLECTION_REASONS = {"possible_inflection_or_comparative_suffix", "possible_inflectional_relationship"}


def endpoint_profile(node, node_id):
    if not node:
        return {"node_id": node_id, "present": False, "placeholder": True,
                "lemma": None, "pos": None, "boku_status": "missing_node",
                "lexical_evidence": {}, "exploratory_cluster_ids": [],
                "source_component_indices": []}
    lexical = node.get("lexical_evidence", {})
    is_placeholder = bool(node.get("placeholder", False) or node.get("boku_status") == "not_a_lexical_item")
    return {
        "node_id": node_id, "present": not is_placeholder, "lemma": node.get("lemma"),
        "display_lemma": node.get("display_lemma"), "pos": node.get("pos"),
        "boku_status": node.get("boku_status"), "placeholder": is_placeholder,
        "lexical_evidence": {
            "scowl_attested": lexical.get("scowl_attested"),
            "wordnet_pos": lexical.get("wordnet_pos", []),
            "morphynet_pos": lexical.get("morphynet_pos", []),
            "validation_status": lexical.get("validation_status"),
            "review_required": lexical.get("review_required"),
            "review_reasons": lexical.get("review_reasons", []),
            "wordnet_sense_count": len(lexical.get("wordnet_senses", [])),
        },
        "exploratory_cluster_ids": node.get("exploratory_cluster_ids", []),
        "source_component_indices": node.get("source_component_indices", []),
    }


def triage(edge, source, target):
    """Explainable sorting hint only; never evidence or an approval decision."""
    validation = edge.get("validation", {})
    reasons = set(validation.get("review_reasons", []))
    shape = edge.get("surface_form_triage", {})
    source_lex = source.get("lexical_evidence", {})
    target_lex = target.get("lexical_evidence", {})
    source_supported = bool(source_lex.get("scowl_attested") or source_lex.get("wordnet_pos"))
    target_supported = bool(target_lex.get("scowl_attested") or target_lex.get("wordnet_pos"))
    pos_aligned = (edge.get("source_pos") == edge.get("target_pos") and
                   edge.get("source_pos_resolution") == "source_annotation" and
                   edge.get("target_pos_resolution") == "source_annotation")
    distance = shape.get("edit_distance_from_source_base")
    if source.get("placeholder") or target.get("placeholder") or not source.get("lemma") or not target.get("lemma"):
        label = "unresolved_endpoint_review"
    elif reasons & INFLECTION_REASONS:
        label = "possible_inflectional_noise"
    elif shape.get("category") in {"generic_placeholder_source", "no_obvious_surface_alignment"}:
        label = "surface_alignment_unresolved"
    elif shape.get("category") == "prefix_present_but_stem_far" or (distance is not None and distance >= 3):
        label = "surface_remainder_mismatch_review"
    elif shape.get("category") in {"prefix_plus_near_base_edit_1", "prefix_plus_near_base_edit_2"}:
        label = "near_base_variant_review"
    elif (shape.get("category") == "prefix_plus_exact_base" and source_supported
          and target_supported and pos_aligned):
        label = "surface_aligned_bridge_candidate"
    else:
        label = "needs_lexical_and_morphological_review"
    return {
        "label": label, "source_endpoint_lexically_supported": source_supported,
        "target_endpoint_lexically_supported": target_supported,
        "endpoint_pos_annotations_aligned": pos_aligned,
        "shape_triage": shape, "validation_review_reasons": sorted(reasons),
        "warning": "Triage label only. It is not a linguistic conclusion and does not approve or reject the relationship.",
    }


def build(graph, boundary):
    nodes = {n["node_id"]: n for n in graph.get("nodes", [])}
    edges = {e["edge_id"]: e for e in graph.get("edges", [])}
    components = {c["source_component_index"]: c for c in graph.get("source_components", [])}
    proposals = []
    for queued in boundary.get("cross_cluster_edges", []):
        edge = edges.get(queued["edge_id"], queued)
        source = endpoint_profile(nodes.get(edge.get("source_node_id")), edge.get("source_node_id"))
        target = endpoint_profile(nodes.get(edge.get("target_node_id")), edge.get("target_node_id"))
        component = components.get(edge.get("source_component_index"), {})
        source_cluster_id = "cluster:{}:{}".format(edge.get("source_component_index"), edge.get("source_cluster_index"))
        target_cluster_id = "cluster:{}:{}".format(edge.get("source_component_index"), edge.get("target_cluster_index"))
        proposals.append({
            "proposal_id": edge["edge_id"], "edge_id": edge["edge_id"],
            "source": source, "target": target,
            "relationship": {k: edge.get(k) for k in (
                "relation_kind", "morpheme_type", "morpheme", "source_pos", "target_pos",
                "source_pos_original", "target_pos_original", "source_pos_resolution", "target_pos_resolution")},
            "provenance": edge.get("source_evidence", {}),
            "validation": edge.get("validation", {}),
            "partition": {
                "status": edge.get("partition_status"), "reason": edge.get("partition_reason"),
                "connectivity_excluded": edge.get("connectivity_excluded"),
                "source_component_index": edge.get("source_component_index"),
                "source_cluster_id": source_cluster_id, "target_cluster_id": target_cluster_id,
                "component_cluster_ids": component.get("cluster_ids", []),
            },
            "triage": triage(edge, source, target),
            "human_decision": "pending", "approved": False,
        })
    counts = Counter(p["triage"]["label"] for p in proposals)
    split_component_ids = {c.get("source_component_index") for c in boundary.get("split_source_components", [])}
    proposal_component_ids = {p["partition"].get("source_component_index") for p in proposals}
    provenance_complete = sum(
        bool(p["provenance"].get("dataset") and p["provenance"].get("source_url")
             and p["provenance"].get("license") and p["provenance"].get("source_rows"))
        for p in proposals
    )
    proposals_by_component = {}
    for proposal in proposals:
        component_id = proposal["partition"].get("source_component_index")
        proposals_by_component.setdefault(component_id, []).append(proposal["proposal_id"])
    component_dossiers = []
    for component in boundary.get("split_source_components", []):
        component_id = component.get("source_component_index")
        proposal_ids = sorted(proposals_by_component.get(component_id, []))
        component_dossiers.append({
            "source_component_index": component_id,
            "source_base_candidates": component.get("source_base_candidates", []),
            "cluster_ids": component.get("cluster_ids", []),
            "cross_cluster_edge_ids": component.get("cross_cluster_edge_ids", []),
            "proposal_ids": proposal_ids,
            "proposal_count": len(proposal_ids),
            "human_decision": "pending",
            "approved": False,
        })
    component_dossiers.sort(key=lambda item: (-item["proposal_count"], item["source_component_index"]))
    return {
        "schema_version": 2, "generated_by": "scripts/build_family_boundary_proposals.py",
        "policy": {
            "diagnostic_only": True, "triage_labels_are_not_linguistic_proof": True,
            "no_false_friend_conclusions_from_spelling_distance": True,
            "no_edges_approved_or_rejected": True, "no_source_evidence_discarded": True,
            "derivation_kept_separate_from_inflection": True,
            "human_decision_required_for_every_proposal": True,
        },
        "stats": {
            "proposals": len(proposals),
            "split_source_components": len(split_component_ids),
            "split_components_covered": len(split_component_ids & proposal_component_ids),
            "split_components_without_proposals": len(split_component_ids - proposal_component_ids),
            "components_with_proposals": len(proposal_component_ids),
            "proposals_with_complete_provenance": provenance_complete,
            "proposals_missing_provenance_fields": len(proposals) - provenance_complete,
            "triage_label_counts": dict(sorted(counts.items())),
            "approved_proposals": sum(p["approved"] for p in proposals),
            "pending_proposals": sum(p["human_decision"] == "pending" for p in proposals),
        },
        "proposals": proposals,
        "component_dossiers": component_dossiers,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--boundary-review", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-boundary-proposals.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-boundary-proposals.md"))
    args = parser.parse_args()
    result = build(json.loads(args.graph.read_text(encoding="utf-8")),
                   json.loads(args.boundary_review.read_text(encoding="utf-8")))
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Evidence-linked family-boundary proposals", "",
        "All rows are pending human review. Labels are triage hints, not linguistic conclusions. No edge is approved or rejected.", "",
        "## Summary", "", f"- Proposals: **{result['stats']['proposals']:,}**",
        f"- Split source components: **{result['stats']['split_source_components']:,}**",
        f"- Split components covered by proposals: **{result['stats']['split_components_covered']:,}**",
        f"- Split components without proposals: **{result['stats']['split_components_without_proposals']:,}**",
        f"- Proposals with complete source provenance: **{result['stats']['proposals_with_complete_provenance']:,} / {result['stats']['proposals']:,}**",
        f"- Pending: **{result['stats']['pending_proposals']:,}**", "",
        "## Triage labels", "", "| Label | Count |", "|---|---:|",
    ]
    lines += [f"| {label} | {count:,} |" for label, count in result["stats"]["triage_label_counts"].items()]
    lines += ["", "## Proposals", "",
              "| Edge | Source → target | POS | Lexical support | Triage | Source | License | Rows | Validation reasons |",
              "|---|---|---|---|---|---|---|---|---|"]
    for proposal in result["proposals"]:
        rel, provenance, validation = proposal["relationship"], proposal["provenance"], proposal["validation"]
        source_lex = proposal["source"]["lexical_evidence"]
        target_lex = proposal["target"]["lexical_evidence"]
        source_support = source_lex.get("validation_status") or ("placeholder" if proposal["source"].get("placeholder") else "unknown")
        target_support = target_lex.get("validation_status") or ("placeholder" if proposal["target"].get("placeholder") else "unknown")
        source_url = provenance.get("source_url", "")
        source_name = provenance.get("dataset", "unknown")
        source_label = f"[{source_name}]({source_url})" if source_url else source_name
        lines.append("| `{}` | {} → {} | {} → {} | {} / {} | {} | {} | {} | {} | {} |".format(
            proposal["edge_id"], proposal["source"].get("lemma") or proposal["source"].get("display_lemma"),
            proposal["target"].get("lemma") or proposal["target"].get("display_lemma"),
            rel.get("source_pos"), rel.get("target_pos"), source_support, target_support,
            proposal["triage"]["label"], source_label, provenance.get("license", "not recorded"),
            ", ".join(map(str, provenance.get("source_rows", []))),
            ", ".join(validation.get("review_reasons", []))))
    lines += ["", "## Split-component dossiers", "",
              "| Component | Clusters | Candidate bases | Cross-cluster proposals | Decision |",
              "|---:|---:|---|---:|---|"]
    for dossier in result["component_dossiers"]:
        lines.append("| {} | {} | {} | {} | {} |".format(
            dossier["source_component_index"], len(dossier["cluster_ids"]),
            ", ".join(dossier["source_base_candidates"]) or "unresolved",
            dossier["proposal_count"], dossier["human_decision"]))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
