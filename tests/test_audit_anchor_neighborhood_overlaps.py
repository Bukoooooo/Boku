import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_anchor_neighborhood_overlaps import build


class AnchorNeighborhoodOverlapTests(unittest.TestCase):
    def test_shared_descendants_and_directional_reachability_are_reported(self):
        graph = {
            "nodes": [
                {"node_id": "a#noun", "lemma": "a", "pos": "noun"},
                {"node_id": "b#noun", "lemma": "b", "pos": "noun"},
                {"node_id": "shared#noun", "lemma": "shared", "pos": "noun",
                 "lexical_evidence": {"validation_status": "supported_by_both_sources", "scowl_attested": True,
                                      "wordnet_pos": ["noun"], "review_reasons": ["pos_review"]}},
            ]
        }
        atlas = {
            "anchor_neighborhoods": [
                {"anchor_node_id": "a#noun", "anchor_lemma": "a", "anchor_pos": "noun",
                 "cluster_id": "cluster:1:0", "source_component_index": 1,
                 "reachable_other_boku_anchor_node_ids": ["b#noun"]},
                {"anchor_node_id": "b#noun", "anchor_lemma": "b", "anchor_pos": "noun",
                 "cluster_id": "cluster:1:0", "source_component_index": 1,
                 "reachable_other_boku_anchor_node_ids": []},
            ],
            "shared_candidate_members": [
                {"node_id": "shared#noun", "reachable_from_anchor_node_ids": ["a#noun", "b#noun"]}
            ],
        }
        out = build(graph, atlas)
        pair = out["anchor_pair_overlaps"][0]
        self.assertEqual(pair["shared_candidate_member_count"], 1)
        self.assertEqual(pair["shared_member_validation_status_counts"]["supported_by_both_sources"], 1)
        self.assertEqual(pair["shared_member_review_reason_counts"]["pos_review"], 1)
        self.assertEqual(pair["shared_member_scowl_attested_count"], 1)
        self.assertEqual(pair["shared_member_wordnet_supported_count"], 1)
        self.assertTrue(pair["left_reaches_right_anchor"])
        self.assertFalse(pair["right_reaches_left_anchor"])
        self.assertFalse(pair["mutually_reachable_anchors"])
        self.assertEqual(out["stats"]["pairs_with_one_way_anchor_reachability"], 1)
        self.assertEqual(out["stats"]["approved_pairs"], 0)

    def test_pairs_are_not_combined_across_clusters(self):
        graph = {"nodes": [{"node_id": "x#noun", "lemma": "x", "pos": "noun"}]}
        atlas = {
            "anchor_neighborhoods": [
                {"anchor_node_id": "a#noun", "anchor_lemma": "a", "anchor_pos": "noun", "cluster_id": "cluster:1:0"},
                {"anchor_node_id": "b#noun", "anchor_lemma": "b", "anchor_pos": "noun", "cluster_id": "cluster:2:0"},
            ],
            "shared_candidate_members": [
                {"node_id": "x#noun", "reachable_from_anchor_node_ids": ["a#noun", "b#noun"]}
            ],
        }
        out = build(graph, atlas)
        self.assertEqual(out["anchor_pair_overlaps"], [])


if __name__ == "__main__":
    unittest.main()
