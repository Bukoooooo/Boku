import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_family_boundary_proposals import build


class FamilyBoundaryProposalTests(unittest.TestCase):
    def graph(self):
        return {
            "nodes": [
                {"node_id": "base#verb", "lemma": "base", "pos": "verb", "boku_status": "in_boku_vocabulary",
                 "lexical_evidence": {"scowl_attested": True, "wordnet_pos": ["verb"], "morphynet_pos": ["verb"], "validation_status": "supported"},
                 "exploratory_cluster_ids": ["cluster:1:0"], "source_component_indices": [1]},
                {"node_id": "atbase#verb", "lemma": "atbase", "pos": "verb", "boku_status": "source_attested_not_in_boku",
                 "lexical_evidence": {"scowl_attested": True, "wordnet_pos": ["verb"], "morphynet_pos": ["verb"], "validation_status": "supported"},
                 "exploratory_cluster_ids": ["cluster:1:1"], "source_component_indices": [1]},
            ],
            "edges": [{"edge_id": "edge-1", "source_node_id": "base#verb", "target_node_id": "atbase#verb",
                       "source_lemma": "base", "target_lemma": "atbase", "source_pos": "verb", "target_pos": "verb",
                       "source_pos_original": "verb", "target_pos_original": "verb", "source_pos_resolution": "source_annotation",
                       "target_pos_resolution": "source_annotation", "relation_kind": "derivation", "morpheme_type": "prefix", "morpheme": "at",
                       "source_evidence": {"dataset": "MorphyNet", "source_url": "https://example.test", "license": "CC BY-SA 3.0", "source_rows": [7]},
                       "validation": {"status": "review_required", "review_reasons": []},
                       "partition_status": "cross_cluster_review", "partition_reason": "shape", "connectivity_excluded": True,
                       "source_component_index": 1, "source_cluster_index": 0, "target_cluster_index": 1,
                       "surface_form_triage": {"category": "prefix_plus_exact_base", "edit_distance_from_source_base": 0}}],
            "source_components": [{"source_component_index": 1, "cluster_ids": ["cluster:1:0", "cluster:1:1"]}],
            "exploratory_clusters": [],
        }

    def test_proposal_preserves_evidence_and_never_approves(self):
        out = build(self.graph(), {"split_source_components": [{"source_component_index": 1}], "cross_cluster_edges": [{"edge_id": "edge-1"}]})
        proposal = out["proposals"][0]
        self.assertEqual(proposal["provenance"]["source_rows"], [7])
        self.assertEqual(proposal["provenance"]["license"], "CC BY-SA 3.0")
        self.assertEqual(proposal["source"]["lexical_evidence"]["wordnet_pos"], ["verb"])
        self.assertEqual(proposal["partition"]["target_cluster_id"], "cluster:1:1")
        self.assertEqual(proposal["triage"]["label"], "surface_aligned_bridge_candidate")
        self.assertFalse(proposal["approved"])
        self.assertEqual(proposal["human_decision"], "pending")
        self.assertEqual(out["stats"]["approved_proposals"], 0)
        self.assertEqual(out["stats"]["split_components_covered"], 1)
        self.assertEqual(out["stats"]["split_components_without_proposals"], 0)
        self.assertEqual(out["stats"]["proposals_with_complete_provenance"], 1)
        self.assertEqual(len(out["component_dossiers"]), 1)
        self.assertEqual(out["component_dossiers"][0]["proposal_ids"], ["edge-1"])
        self.assertFalse(out["component_dossiers"][0]["approved"])

    def test_inflection_warning_is_not_mislabeled_as_derivation(self):
        graph = self.graph()
        graph["edges"][0]["validation"]["review_reasons"] = ["possible_inflection_or_comparative_suffix"]
        out = build(graph, {"cross_cluster_edges": [{"edge_id": "edge-1"}]})
        self.assertEqual(out["proposals"][0]["triage"]["label"], "possible_inflectional_noise")
        self.assertTrue(out["policy"]["derivation_kept_separate_from_inflection"])

    def test_placeholder_endpoint_is_unresolved_not_a_lexical_node(self):
        graph = self.graph()
        graph["nodes"][0]["placeholder"] = True
        graph["nodes"][0]["boku_status"] = "not_a_lexical_item"
        out = build(graph, {"cross_cluster_edges": [{"edge_id": "edge-1"}]})
        proposal = out["proposals"][0]
        self.assertFalse(proposal["source"]["present"])
        self.assertTrue(proposal["source"]["placeholder"])
        self.assertEqual(proposal["triage"]["label"], "unresolved_endpoint_review")

    def test_spelling_distance_never_proves_false_friend(self):
        graph = self.graph()
        graph["edges"][0]["surface_form_triage"] = {
            "category": "prefix_present_but_stem_far", "edit_distance_from_source_base": 5
        }
        out = build(graph, {"cross_cluster_edges": [{"edge_id": "edge-1"}]})
        self.assertEqual(out["proposals"][0]["triage"]["label"], "surface_remainder_mismatch_review")
        self.assertTrue(out["policy"]["no_false_friend_conclusions_from_spelling_distance"])


if __name__ == "__main__":
    unittest.main()
