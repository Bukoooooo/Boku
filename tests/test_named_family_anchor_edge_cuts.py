import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_named_family_anchor_edge_cuts import edge_cut_for_pair


def edge(edge_id, source, target):
    return {
        "edge_id": edge_id,
        "source_node_id": source,
        "target_node_id": target,
        "source_lemma": source.split("#")[0],
        "target_lemma": target.split("#")[0],
        "source_pos": "noun",
        "target_pos": "noun",
        "relation_kind": "derivation",
        "morpheme": "x",
        "source_evidence": {"dataset": "fixture", "source_rows": [int(edge_id[-1])], "license": "CC0"},
    }


class NamedFamilyAnchorEdgeCutTests(unittest.TestCase):
    def test_single_bridge_preserves_original_directed_edge_and_provenance(self):
        edges = [edge("edge-1", "a#noun", "b#noun"), edge("edge-2", "b#noun", "c#noun")]
        result = edge_cut_for_pair({"a#noun", "b#noun", "c#noun"}, edges, "a#noun", "c#noun", 4)
        self.assertEqual(result["edge_connectivity"], 1)
        self.assertEqual([x["edge_id"] for x in result["cut_edges"]], ["edge-1"])
        self.assertEqual(result["cut_edges"][0]["source_evidence"]["source_rows"], [1])

    def test_two_parallel_relationships_form_a_two_edge_cut(self):
        edges = [edge("edge-1", "a#noun", "b#noun"), edge("edge-2", "b#noun", "a#noun")]
        result = edge_cut_for_pair({"a#noun", "b#noun"}, edges, "a#noun", "b#noun", 4)
        self.assertEqual(result["edge_connectivity"], 2)
        self.assertEqual({x["edge_id"] for x in result["cut_edges"]}, {"edge-1", "edge-2"})

    def test_two_independent_paths_have_two_edge_connectivity(self):
        edges = [edge("edge-1", "a#noun", "b#noun"), edge("edge-2", "b#noun", "d#noun"),
                 edge("edge-3", "a#noun", "c#noun"), edge("edge-4", "c#noun", "d#noun")]
        result = edge_cut_for_pair({"a#noun", "b#noun", "c#noun", "d#noun"}, edges, "a#noun", "d#noun", 4)
        self.assertEqual(result["edge_connectivity"], 2)
        self.assertEqual(len(result["cut_edges"]), 2)

    def test_disconnected_pair_is_not_misreported_as_a_cut(self):
        edges = [edge("edge-1", "a#noun", "b#noun")]
        result = edge_cut_for_pair({"a#noun", "b#noun", "c#noun"}, edges, "a#noun", "c#noun", 4)
        self.assertEqual(result["edge_connectivity"], 0)
        self.assertEqual(result["cut_edges"], [])

    def test_high_connectivity_is_capped_without_claiming_exact_value(self):
        edges = [edge("edge-1", "a#noun", "b#noun"), edge("edge-2", "a#noun", "b#noun"),
                 edge("edge-3", "a#noun", "b#noun"), edge("edge-4", "a#noun", "b#noun")]
        result = edge_cut_for_pair({"a#noun", "b#noun"}, edges, "a#noun", "b#noun", 4)
        self.assertEqual(result, {"edge_connectivity_at_least": 4, "cut_edges": [], "cut_complete": False})


if __name__ == "__main__":
    unittest.main()
