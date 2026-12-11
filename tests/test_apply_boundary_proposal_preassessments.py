import json
import tempfile
import unittest
from pathlib import Path

from scripts.apply_boundary_proposal_preassessments import (
    ALLOWED_CLASSES,
    apply_preassessments,
    load_preassessments,
    preassessment_identity,
    validate_preassessment,
)


def sample_sidecar():
    return {
        "schema_version": 1,
        "stats": {"proposal_count": 1},
        "records": [
            {
                "proposal_id": "edge:one",
                "endpoints": {"source_lemma": "sample", "source_pos_as_proposed": "noun", "target_lemma": "sampled", "target_pos_as_proposed": "verb"},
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


class BoundaryProposalPreassessmentTests(unittest.TestCase):
    def test_primary_class_vocabulary_matches_the_review_framework(self):
        expected = {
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
        self.assertEqual(ALLOWED_CLASSES, expected)
        for primary_class in expected:
            preassessment = sample_preassessment()
            preassessment["primary_class"] = primary_class
            validate_preassessment(preassessment)

    def test_applies_preassessment_and_preserves_linked_sources(self):
        result = apply_preassessments(sample_sidecar(), {"edge:one": sample_preassessment()})
        record = result["records"][0]
        interpretation = record["research_interpretation"]

        self.assertEqual(interpretation["primary_class"], "ANALOGICAL_OR_CONTRASTIVE")
        self.assertEqual(interpretation["evidence_level"], "E3_DIRECTIONAL_RELATION")
        self.assertEqual(interpretation["provisional_recommendation"], "candidate_for_non_derivational_relation")
        self.assertTrue(interpretation["preassessment_applied"])
        self.assertTrue(interpretation["not_a_decision"])
        self.assertEqual(
            interpretation["evidence_sources_linked_from_note"][0]["url"],
            "https://example.org/source",
        )
        self.assertEqual(result["stats"]["proposals_with_structured_preassessment"], 1)
        self.assertEqual(result["stats"]["human_adjudications_created"], 0)
        self.assertEqual(result["stats"]["production_edges_created"], 0)

    def test_unresolved_questions_must_be_a_list_of_strings(self):
        preassessment = sample_preassessment()
        preassessment["unresolved_questions"] = "This is a question, not a list."
        with self.assertRaisesRegex(ValueError, "unresolved_questions must be a list of strings"):
            validate_preassessment(preassessment)

    def test_exact_endpoint_pair_preserves_raw_unknown_pos_label(self):
        sidecar = sample_sidecar()
        sidecar["records"][0]["endpoints"] = {
            "source_lemma": "could",
            "source_pos_as_proposed": "verb",
            "target_lemma": "chud",
            "target_pos_as_proposed": "U",
        }
        preassessment = sample_preassessment()
        del preassessment["edge_id"]
        preassessment.update({
            "source_lemma": "could",
            "source_pos": "verb",
            "target_lemma": "chud",
            "target_pos": "U",
        })
        result = apply_preassessments(sidecar, {preassessment_identity(preassessment): preassessment})
        self.assertTrue(result["records"][0]["research_interpretation"]["preassessment_applied"])

    def test_unknown_proposal_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown proposal ID"):
            apply_preassessments(sample_sidecar(), {"edge:missing": {**sample_preassessment(), "edge_id": "edge:missing"}})

    def test_preassessment_requires_matching_linked_evidence_note(self):
        preassessment = sample_preassessment()
        preassessment["evidence_note_path"] = "docs/OTHER.md"
        with self.assertRaisesRegex(ValueError, "No linked evidence note"):
            apply_preassessments(sample_sidecar(), {"edge:one": preassessment})

    def test_source_anomaly_cannot_receive_preassessment(self):
        sidecar = sample_sidecar()
        sidecar["records"][0]["research_interpretation"]["primary_class"] = "SOURCE_ANOMALY"
        with self.assertRaisesRegex(ValueError, "unresolved source anomaly"):
            apply_preassessments(sidecar, {"edge:one": sample_preassessment()})

    def test_forbidden_decision_fields_are_rejected(self):
        preassessment = sample_preassessment()
        preassessment["human_decision"] = "approved"
        with self.assertRaisesRegex(ValueError, "Forbidden decision/approval field"):
            validate_preassessment(preassessment)

    def test_duplicate_ids_in_preassessment_file_are_rejected(self):
        preassessment = sample_preassessment()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "preassessments.json"
            path.write_text(
                json.dumps({"schema_version": 1, "records": [preassessment, preassessment]}),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Duplicate preassessment identity"):
                load_preassessments(path)

    def test_edge_id_is_authoritative_when_overlay_pos_differs_from_raw_pos(self):
        sidecar = sample_sidecar()
        sidecar["records"][0]["proposal_id"] = "edge:could-chud"
        sidecar["records"][0]["endpoints"] = {
            "source_lemma": "could",
            "source_pos_as_proposed": "verb",
            "target_lemma": "chud",
            "target_pos_as_proposed": "verb",
        }
        preassessment = sample_preassessment()
        preassessment["edge_id"] = "edge:could-chud"
        preassessment.update({
            "source_lemma": "could",
            "source_pos": "verb",
            "target_lemma": "chud",
            "target_pos": "U",
        })
        result = apply_preassessments(sidecar, {"edge:could-chud": preassessment})
        self.assertTrue(result["records"][0]["research_interpretation"]["preassessment_applied"])
        self.assertEqual(result["records"][0]["research_interpretation"]["evidence_level"], "E3_DIRECTIONAL_RELATION")

    def test_exact_endpoint_pair_resolves_unique_proposal(self):
        sidecar = sample_sidecar()
        preassessment = sample_preassessment()
        del preassessment["edge_id"]
        preassessment.update({
            "source_lemma": "sample",
            "source_pos": "noun",
            "target_lemma": "sampled",
            "target_pos": "verb",
        })
        identity = preassessment_identity(preassessment)
        result = apply_preassessments(sidecar, {identity: preassessment})
        self.assertTrue(result["records"][0]["research_interpretation"]["preassessment_applied"])
        self.assertEqual(result["stats"]["preassessment_identity_type_counts"], {"exact_endpoint_tuple": 1})

    def test_ambiguous_endpoint_pair_is_rejected(self):
        sidecar = sample_sidecar()
        duplicate = dict(sidecar["records"][0])
        duplicate["proposal_id"] = "edge:duplicate"
        sidecar["records"].append(duplicate)
        preassessment = sample_preassessment()
        del preassessment["edge_id"]
        preassessment.update({
            "source_lemma": "sample",
            "source_pos": "noun",
            "target_lemma": "sampled",
            "target_pos": "verb",
        })
        identity = preassessment_identity(preassessment)
        with self.assertRaisesRegex(ValueError, "matched 2 proposals"):
            apply_preassessments(sidecar, {identity: preassessment})

    def test_pair_identity_requires_all_endpoint_fields(self):
        preassessment = sample_preassessment()
        del preassessment["edge_id"]
        preassessment["source_lemma"] = "sample"
        with self.assertRaisesRegex(ValueError, "edge_id or all four"):
            preassessment_identity(preassessment)

    def test_unmatched_sidecar_records_remain_unchanged(self):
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
        self.assertEqual(result["records"][1]["research_interpretation"]["evidence_level"], "E0_UNRESOLVED")
        self.assertNotIn("provisional_recommendation", result["records"][1]["research_interpretation"])


if __name__ == "__main__":
    unittest.main()
