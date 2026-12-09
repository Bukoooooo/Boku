import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_quarantined_edge_alternate_paths import find_paths


def edge(edge_id, source, target, status="connected"):
    return {"edge_id": edge_id, "source_node_id": source, "target_node_id": target,
            "source_lemma": source, "target_lemma": target,
            "source_pos": "noun", "target_pos": "noun", "partition_status": status,
            "source_evidence": {"source_rows": [edge_id]}}


class QuarantinedEdgeAlternatePathTests(unittest.TestCase):
    def test_finds_directed_two_step_alternative_and_preserves_edge_rows(self):
        first = edge("row-1", "a", "b")
        second = edge("row-2", "b", "c")
        paths = find_paths("a", "c", {"a": [first], "b": [second]}, "quarantined", 3, 5)
        self.assertEqual(len(paths), 1)
        self.assertEqual([item["edge_id"] for item in paths[0]], ["row-1", "row-2"])
        self.assertEqual(paths[0][0]["source_evidence"]["source_rows"], ["row-1"])

    def test_does_not_traverse_edges_in_reverse(self):
        reverse = edge("row-1", "b", "a")
        self.assertEqual(find_paths("a", "b", {"b": [reverse]}, "quarantined", 3, 5), [])

    def test_excludes_the_quarantined_edge_being_audited(self):
        excluded = edge("row-1", "a", "b", "intra_cluster_quarantined_review")
        self.assertEqual(find_paths("a", "b", {"a": [excluded]}, "row-1", 3, 5), [])

    def test_prevents_cycles_and_respects_hop_limit(self):
        edges = {"a": [edge("row-1", "a", "b")],
                 "b": [edge("row-2", "b", "a"), edge("row-3", "b", "c")],
                 "c": [edge("row-4", "c", "d")]}
        self.assertEqual(find_paths("a", "d", edges, "quarantined", 2, 5), [])
        self.assertEqual(len(find_paths("a", "d", edges, "quarantined", 3, 5)), 1)


if __name__ == "__main__":
    unittest.main()
