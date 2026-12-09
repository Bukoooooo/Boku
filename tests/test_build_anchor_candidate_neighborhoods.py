import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_anchor_candidate_neighborhoods import build


class AnchorCandidateNeighborhoodTests(unittest.TestCase):
    def graph(self):
        nodes = [
            {"node_id": "base#noun", "lemma": "base", "pos": "noun", "boku_status": "in_boku_vocabulary", "placeholder": False},
            {"node_id": "base#verb", "lemma": "base", "pos": "verb", "boku_status": "in_boku_vocabulary", "placeholder": False},
            {"node_id": "derived#noun", "lemma": "derived", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "shared#noun", "lemma": "shared", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "placeholder#unknown", "lemma": None, "pos": "unknown", "boku_status": "not_a_lexical_item", "placeholder": True},
        ]
        def edge(eid, source, target, source_cluster=0, target_cluster=0, status="within_cluster", reasons=None):
            return {"edge_id": eid, "source_node_id": source, "target_node_id": target,
                    "source_component_index": 1, "source_cluster_index": source_cluster,
                    "target_cluster_index": target_cluster, "partition_status": status,
                    "validation": {"review_reasons": reasons or []}}
        return {
            "nodes": nodes,
            "exploratory_clusters": [{
                "cluster_id": "cluster:1:0", "source_component_index": 1,
                "member_count": 4, "member_node_ids": [n["node_id"] for n in nodes if n["node_id"] != "placeholder#unknown"],
            }],
            "edges": [
                edge("e1", "base#noun", "derived#noun"),
                edge("e2", "base#verb", "shared#noun", reasons=["possible_inflection_or_comparative_suffix"]),
                edge("e3", "derived#noun", "shared#noun"),
                edge("cross", "base#noun", "placeholder#unknown", status="cross_cluster_review", target_cluster=1),
            ],
        }

    def test_directed_neighborhoods_preserve_overlap_and_warnings(self):
        out = build(self.graph())
        self.assertEqual(out["stats"]["boku_anchor_nodes_with_cluster_membership"], 2)
        by_anchor = {x["anchor_node_id"]: x for x in out["anchor_neighborhoods"]}
        self.assertIn("derived#noun", by_anchor["base#noun"]["candidate_member_node_ids"])
        self.assertIn("shared#noun", by_anchor["base#verb"]["candidate_member_node_ids"])
        self.assertEqual(by_anchor["base#verb"]["review_reason_counts"]["possible_inflection_or_comparative_suffix"], 1)
        self.assertEqual(len(out["shared_candidate_members"]), 1)
        self.assertFalse(by_anchor["base#noun"]["approved"])
        self.assertEqual(out["stats"]["approved_neighborhoods"], 0)

    def test_cross_cluster_edges_and_placeholder_endpoints_are_excluded(self):
        out = build(self.graph())
        all_edges = {edge for item in out["anchor_neighborhoods"] for edge in item["candidate_edge_ids"]}
        all_nodes = {node for item in out["anchor_neighborhoods"] for node in item["reachable_node_ids"]}
        self.assertNotIn("cross", all_edges)
        self.assertNotIn("placeholder#unknown", all_nodes)


if __name__ == "__main__":
    unittest.main()
