import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_family_boundary_component_review import build


class FamilyBoundaryComponentReviewTests(unittest.TestCase):
    def test_groups_all_components_and_prioritizes_evidence_without_decisions(self):
        proposals = {
            "proposals": [
                {"edge_id": "e1", "partition": {"source_component_index": 1},
                 "source": {"placeholder": False}, "target": {"placeholder": False}},
                {"edge_id": "e2", "partition": {"source_component_index": 1},
                 "source": {"placeholder": False}, "target": {"placeholder": False}},
                {"edge_id": "e3", "partition": {"source_component_index": 2},
                 "source": {"placeholder": True}, "target": {"placeholder": False}},
            ],
            "component_dossiers": [
                {"source_component_index": 1, "source_base_candidates": ["root"],
                 "cluster_ids": ["c1", "c2"], "proposal_ids": ["e1", "e2"]},
                {"source_component_index": 2, "source_base_candidates": ["other"],
                 "cluster_ids": ["c3", "c4"], "proposal_ids": ["e3"]},
            ],
        }
        evidence = [
            {"edge_id": "e1", "partition": {"source_component_index": 1},
             "cross_source_boundary_evidence": {
                 "review_tier": "T2_no_exact_oewn_pair_match",
                 "endpoint_attestation_profile": "both_endpoints_exact_pos_attested"},
             "triage": {"label": "near_base_variant_review"},
             "human_decision": "pending", "approved": False},
            {"edge_id": "e2", "partition": {"source_component_index": 1},
             "cross_source_boundary_evidence": {
                 "review_tier": "T2_no_exact_oewn_pair_match",
                 "endpoint_attestation_profile": "one_endpoint_exact_pos_attested"},
             "triage": {"label": "surface_remainder_mismatch_review"},
             "human_decision": "pending", "approved": False},
            {"edge_id": "e3", "partition": {"source_component_index": 2},
             "cross_source_boundary_evidence": {
                 "review_tier": "T3_unresolved_lemma_or_pos",
                 "endpoint_attestation_profile": "neither_endpoint_exact_pos_attested"},
             "triage": {"label": "unresolved_endpoint_review"},
             "human_decision": "reviewer_hold", "approved": False},
        ]
        result = build(evidence, proposals)
        self.assertEqual(result["stats"]["boundary_proposals"], 3)
        self.assertEqual(result["stats"]["source_components_with_split_boundary_dossiers"], 2)
        self.assertEqual(result["edge_priority_counts"]["P1_both_endpoints_exact_pos_attested"], 1)
        self.assertEqual(result["edge_priority_counts"]["P2_one_endpoint_exact_pos_attested"], 1)
        self.assertEqual(result["edge_priority_counts"]["P4_unresolved_endpoint_or_pos"], 1)
        self.assertEqual(result["component_review_queue"][0]["source_component_index"], 1)
        self.assertEqual(result["component_review_queue"][1]["source_component_index"], 2)
        self.assertEqual(result["edge_records"][2]["human_decision"], "reviewer_hold")
        self.assertEqual(result["stats"]["approved_proposals"], 0)
        self.assertEqual(result["stats"]["production_approvals"], 0)

    def test_rejects_evidence_record_without_proposal(self):
        with self.assertRaises(ValueError):
            build([{"edge_id": "orphan"}], {"proposals": [], "component_dossiers": []})

    def test_rejects_component_dossier_edge_mismatch(self):
        proposals = {
            "proposals": [{"edge_id": "e1", "partition": {"source_component_index": 1}}],
            "component_dossiers": [{"source_component_index": 1, "proposal_ids": ["wrong"]}],
        }
        evidence = [{"edge_id": "e1", "partition": {"source_component_index": 1},
                     "cross_source_boundary_evidence": {"review_tier": "T3_unresolved_lemma_or_pos",
                                                        "endpoint_attestation_profile": "neither_endpoint_exact_pos_attested"}}]
        with self.assertRaises(ValueError):
            build(evidence, proposals)


if __name__ == "__main__":
    unittest.main()
