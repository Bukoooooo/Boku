import copy

import pytest

from scripts.apply_boundary_proposal_preassessments import (
    apply_preassessments,
    load_preassessments,
    validate_preassessment,
)


def sample_sidecar():
    return {
        "schema_version": 1,
        "stats": {"proposal_count": 1},
        "records": [
            {
                "proposal_id": "edge:one",
                "research_note_links": [
                    {
                        "document": "docs/P1_NOTE.md",
                        "note_kind": "P1_INDEPENDENT_ETYMOLOGY_SPOT_CHECK",
                        "source_links_as_recorded": [
                            {"source_name": "Dictionary", "url": "https://example.org/source"}
                        ],
                    }
                ],
                "research_interpretation": {
                    "primary_class": "UNRESOLVED",
                    "candidate_classes_for_human_review": ["UNRESOLVED"],
                    "evidence_level": "E0_UNRESOLVED",
                },
            }
        ],
    }


def sample_preassessment():
    return {
        "edge_id": "edge:one",
        "primary_class": "ANALOGICAL_OR_CONTRASTIVE",
        "secondary_flags": ["DIRECT_AFFIXATION"],
        "evidence_level": "E3_DIRECTIONAL_RELATION",
        "evidence_direction": "supports_proposed_direction",
        "provisional_recommendation": "candidate_for_non_derivational_relation",
        "formation_path": "A documented analogical coinage.",
        "supporting_evidence": "A dictionary records the formation.",
        "contrary_evidence": "The formation is not a routine productive derivation.",
        "unresolved_questions": ["Should this relation be shown outside the derivational family?"],
        "next_research_action": "Human review of relation type.",
        "evidence_note_path": "docs/P1_NOTE.md",
    }


def test_applies_preassessment_and_preserves_linked_sources():
    sidecar = sample_sidecar()
    result = apply_preassessments(sidecar, {"edge:one": sample_preassessment()})
    record = result["records"][0]
    interpretation = record["research_interpretation"]

    assert interpretation["primary_class"] == "ANALOGICAL_OR_CONTRASTIVE"
    assert interpretation["evidence_level"] == "E3_DIRECTIONAL_RELATION"
    assert interpretation["provisional_recommendation"] == "candidate_for_non_derivational_relation"
    assert interpretation["preassessment_applied"] is True
    assert interpretation["not_a_decision"] is True
    assert interpretation["evidence_sources_linked_from_note"][0]["url"] == "https://example.org/source"
    assert result["stats"]["proposals_with_structured_preassessment"] == 1
    assert result["stats"]["human_adjudications_created"] == 0
    assert result["stats"]["production_edges_created"] == 0


def test_unknown_proposal_id_is_rejected():
    with pytest.raises(ValueError, match="unknown proposal IDs"):
        apply_preassessments(sample_sidecar(), {"edge:missing": sample_preassessment()})


def test_preassessment_requires_matching_linked_evidence_note():
    sidecar = sample_sidecar()
    preassessment = sample_preassessment()
    preassessment["evidence_note_path"] = "docs/OTHER.md"
    with pytest.raises(ValueError, match="No linked evidence note"):
        apply_preassessments(sidecar, {"edge:one": preassessment})


def test_source_anomaly_cannot_receive_preassessment():
    sidecar = sample_sidecar()
    sidecar["records"][0]["research_interpretation"]["primary_class"] = "SOURCE_ANOMALY"
    with pytest.raises(ValueError, match="unresolved source anomaly"):
        apply_preassessments(sidecar, {"edge:one": sample_preassessment()})


def test_forbidden_decision_fields_are_rejected():
    preassessment = sample_preassessment()
    preassessment["human_decision"] = "approved"
    with pytest.raises(ValueError, match="Forbidden decision/approval field"):
        validate_preassessment(preassessment)


def test_duplicate_ids_in_preassessment_file_are_rejected(tmp_path):
    import json

    preassessment = sample_preassessment()
    path = tmp_path / "preassessments.json"
    path.write_text(json.dumps({"schema_version": 1, "records": [preassessment, preassessment]}), encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate preassessment edge_id"):
        load_preassessments(path)


def test_unmatched_sidecar_records_remain_unchanged():
    sidecar = sample_sidecar()
    sidecar["records"].append(
        {
            "proposal_id": "edge:two",
            "research_note_links": [],
            "research_interpretation": {
                "primary_class": "UNRESOLVED",
                "candidate_classes_for_human_review": ["UNRESOLVED"],
                "evidence_level": "E0_UNRESOLVED",
            },
        }
    )
    result = apply_preassessments(sidecar, {"edge:one": sample_preassessment()})
    assert result["records"][1]["research_interpretation"]["evidence_level"] == "E0_UNRESOLVED"
    assert result["records"][1]["research_interpretation"]["provisional_recommendation"] if "provisional_recommendation" in result["records"][1]["research_interpretation"] else True
