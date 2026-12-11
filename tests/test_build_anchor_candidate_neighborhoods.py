import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_anchor_candidate_neighborhoods import build, main


class AnchorCandidateNeighborhoodTests(unittest.TestCase):
    def graph(self):
        nodes = [
            {"node_id": "base#noun", "lemma": "base", "pos": "noun", "boku_status": "in_boku_vocabulary", "placeholder": False},
            {"node_id": "base#verb", "lemma": "base", "pos": "verb", "boku_status": "in_boku_vocabulary", "placeholder": False},
            {"node_id": "derived#noun", "lemma": "derived", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "shared#noun", "lemma": "shared", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "placeholder#unknown", "lemma": None, "pos": "unknown", "boku_status": "not_a_lexical_item", "placeholder": True},
            {"node_id": "newroot#noun", "lemma": "newroot", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "newchild#noun", "lemma": "newchild", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "cyclea#noun", "lemma": "cyclea", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
            {"node_id": "cycleb#noun", "lemma": "cycleb", "pos": "noun", "boku_status": "source_attested_not_in_boku", "placeholder": False},
        ]
        def edge(eid, source, target, source_cluster=0, target_cluster=0, status="within_cluster", reasons=None):
            return {"edge_id": eid, "source_node_id": source, "target_node_id": target,
                    "source_component_index": 1, "source_cluster_index": source_cluster,
                    "target_cluster_index": target_cluster, "partition_status": status,
                    "validation": {"review_reasons": reasons or []}}
        return {
            "nodes": nodes,
            "exploratory_clusters": [
                {
                    "cluster_id": "cluster:1:0", "source_component_index": 1,
                    "member_count": 4, "member_node_ids": [n["node_id"] for n in nodes if n["node_id"] not in {"placeholder#unknown", "newroot#noun", "newchild#noun", "cyclea#noun", "cycleb#noun"}],
                },
                {
                    "cluster_id": "cluster:2:0", "source_component_index": 2,
                    "member_count": 2, "member_node_ids": ["newroot#noun", "newchild#noun"],
                },
                {
                    "cluster_id": "cluster:3:0", "source_component_index": 3,
                    "member_count": 2, "member_node_ids": ["cyclea#noun", "cycleb#noun"],
                },
            ],
            "cycle_edge_ids": ["cycle-a-b", "cycle-b-a"],
            "edges": [
                edge("e1", "base#noun", "derived#noun"),
                edge("e2", "base#verb", "shared#noun", reasons=["possible_inflection_or_comparative_suffix"]),
                edge("e3", "derived#noun", "shared#noun"),
                edge("cross", "base#noun", "placeholder#unknown", status="cross_cluster_review", target_cluster=1),
                {"edge_id": "new-root-edge", "source_node_id": "newroot#noun", "target_node_id": "newchild#noun",
                 "source_component_index": 2, "source_cluster_index": 0, "target_cluster_index": 0,
                 "partition_status": "within_cluster", "validation": {"review_reasons": []}},
                {"edge_id": "cycle-a-b", "source_node_id": "cyclea#noun", "target_node_id": "cycleb#noun",
                 "source_component_index": 3, "source_cluster_index": 0, "target_cluster_index": 0,
                 "partition_status": "within_cluster", "validation": {"review_reasons": []}},
                {"edge_id": "cycle-b-a", "source_node_id": "cycleb#noun", "target_node_id": "cyclea#noun",
                 "source_component_index": 3, "source_cluster_index": 0, "target_cluster_index": 0,
                 "partition_status": "within_cluster", "validation": {"review_reasons": []}},
            ],
        }

    def test_directed_neighborhoods_preserve_overlap_and_warnings(self):
        out = build(self.graph())
        self.assertEqual(out["stats"]["boku_anchor_neighborhoods"], 2)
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

    def test_non_boku_source_roots_cover_clusters_without_boku_anchors(self):
        out = build(self.graph())
        roots = {item["source_root_candidate_node_id"]: item for item in out["source_root_neighborhoods"]}
        self.assertIn("newroot#noun", roots)
        self.assertEqual(roots["newroot#noun"]["candidate_member_node_ids"], ["newchild#noun"])
        self.assertEqual(out["stats"]["clusters_without_boku_anchors"], 2)
        self.assertEqual(out["stats"]["source_root_candidates_in_clusters_without_boku_anchors"], 1)
        self.assertEqual(roots["newroot#noun"]["selection_basis"], "zero_incoming_within_cluster_edges_in_this_source_snapshot")
        self.assertFalse(roots["newroot#noun"]["approved"])
        self.assertEqual(out["source_root_validation_status_counts"]["unknown"], 1)

    def test_main_renders_all_uncovered_source_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            graph_path = root / "graph.json"
            output_path = root / "out.json"
            report_path = root / "report.md"
            graph_path.write_text(json.dumps(self.graph()), encoding="utf-8")
            with patch("sys.argv", [
                "build_anchor_candidate_neighborhoods",
                "--graph", str(graph_path),
                "--out-json", str(output_path),
                "--report", str(report_path),
            ]):
                main()
            report = report_path.read_text(encoding="utf-8")
            self.assertIn(
                "| cyclea | noun | cluster:3:0 | 1 | 1 | 2 | none | unknown |",
                report,
            )

    def test_cycle_only_source_nodes_are_reported_as_uncovered(self):
        out = build(self.graph())
        uncovered = {item["node_id"]: item for item in out["uncovered_source_nodes"]}
        self.assertEqual(set(uncovered), {"cyclea#noun", "cycleb#noun"})
        self.assertEqual(uncovered["cyclea#noun"]["incoming_within_cluster_edge_ids"], ["cycle-b-a"])
        self.assertEqual(uncovered["cyclea#noun"]["outgoing_within_cluster_edge_ids"], ["cycle-a-b"])
        self.assertEqual(uncovered["cyclea#noun"]["cycle_edge_ids"], ["cycle-a-b", "cycle-b-a"])
        self.assertTrue(uncovered["cyclea#noun"]["cycle_candidate"])
        self.assertEqual(out["stats"]["source_nodes_not_covered_by_anchor_or_root_neighborhoods"], 2)
        self.assertEqual(out["stats"]["source_nodes_covered_by_anchor_or_root_neighborhoods"], 4)


if __name__ == "__main__":
    unittest.main()
