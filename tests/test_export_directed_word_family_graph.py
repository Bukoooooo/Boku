import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "export_directed_word_family_graph.py"


class DirectedGraphExportTest(unittest.TestCase):
    def test_preserves_pos_multiple_parents_cycles_and_provenance(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            members = [
                {"word": "alpha", "pos": ["noun", "adjective"], "status": "in_boku_vocabulary",
                 "lexical_validation": {"wordnet_pos": ["noun", "adjective"]}},
                {"word": "beta", "pos": ["noun"], "status": "source_attested_not_in_boku",
                 "lexical_validation": {"wordnet_pos": ["noun"],
                                        "wordnet_senses": [{"pos": "noun", "gloss": "a sample definition",
                                                            "lemmas": ["beta"]}]}},
                {"word": "gamma", "pos": ["noun"], "status": "source_attested_not_in_boku",
                 "lexical_validation": {"wordnet_pos": ["noun"]}},
                {"word": "delta", "pos": ["noun"], "status": "source_attested_not_in_boku",
                 "lexical_validation": {"wordnet_pos": ["noun"]}},
            ]
            edges = [
                {"source": "alpha", "target": "beta", "source_pos": "noun", "target_pos": "noun",
                 "morpheme": "a", "type": "suffix", "source_rows": [10],
                 "evidence": "MorphyNet English derivational morphology v1",
                 "validation": {"status": "candidate", "review_reasons": []}},
                {"source": "gamma", "target": "alpha", "source_pos": "noun", "target_pos": "noun",
                 "morpheme": "magneto", "type": "prefix", "source_rows": [11],
                 "evidence": "MorphyNet English derivational morphology v1",
                 "validation": {"status": "candidate", "review_reasons": []}},
                {"source": "beta", "target": "alpha", "source_pos": "noun", "target_pos": "noun",
                 "morpheme": "b", "type": "suffix", "source_rows": [12],
                 "evidence": "MorphyNet English derivational morphology v1",
                 "validation": {"status": "candidate", "review_reasons": []}},
                {"source": "alpha", "target": "delta", "source_pos": "adjective", "target_pos": "noun",
                 "morpheme": "ness", "type": "suffix", "source_rows": [13],
                 "evidence": "MorphyNet English derivational morphology v1",
                 "validation": {"status": "candidate", "review_reasons": []}},
                {"source": "delta", "target": "beta", "source_pos": "noun", "target_pos": "noun",
                 "morpheme": "er", "type": "suffix", "source_rows": [14],
                 "evidence": "MorphyNet English derivational morphology v1",
                 "validation": {"status": "candidate", "review_reasons": []}},
                {"source": "alpha", "target": "delta", "source_pos": "unknown", "target_pos": "noun",
                 "morpheme": "", "type": "curated_seed", "source_rows": [],
                 "evidence": "Boku curated family seed",
                 "validation": {"status": "review_required", "review_reasons": ["curated_seed_requires_manual_review"]}},
            ]
            cross_edge = {
                "source": "ghost", "target": "other", "source_pos": "verb", "target_pos": "noun",
                "morpheme": "re", "type": "prefix", "source_rows": [99],
                "evidence": "MorphyNet English derivational morphology v1",
                "validation": {"status": "review_required", "review_reasons": ["base_not_found"]},
                "connectivity_excluded": True, "partition_reason": "prefix_relation_base_not_found_in_target",
                "source_cluster": 0, "target_cluster": 1,
            }
            spelling_exception = {
                "source": "accelerate", "target": "decelerate", "source_pos": "verb", "target_pos": "verb",
                "morpheme": "de", "type": "prefix", "source_rows": [100],
                "evidence": "MorphyNet English derivational morphology v1",
                "validation": {"status": "review_required", "review_reasons": ["prefix_relation_base_not_found_in_target"]},
                "connectivity_excluded": True, "partition_reason": "prefix_relation_base_not_found_in_target",
                "source_cluster": 0, "target_cluster": 1,
            }
            generic_prefix_one = {
                "source": "prefix", "target": "petrodollar", "source_pos": "noun", "target_pos": "noun",
                "morpheme": "petro", "type": "prefix", "source_rows": [101],
                "evidence": "MorphyNet English derivational morphology v1",
                "validation": {"status": "review_required", "review_reasons": ["prefix_relation_base_not_found_in_target"]},
                "connectivity_excluded": True, "partition_reason": "prefix_relation_base_not_found_in_target",
                "source_cluster": 0, "target_cluster": 1,
            }
            generic_prefix_two = {
                "source": "prefix", "target": "unisex", "source_pos": "noun", "target_pos": "adjective",
                "morpheme": "uni", "type": "prefix", "source_rows": [102],
                "evidence": "MorphyNet English derivational morphology v1",
                "validation": {"status": "review_required", "review_reasons": ["prefix_relation_base_not_found_in_target"]},
                "connectivity_excluded": True, "partition_reason": "prefix_relation_base_not_found_in_target",
                "source_cluster": 0, "target_cluster": 1,
            }
            intra_edge = {
                "source": "gamma", "target": "beta", "source_pos": "noun", "target_pos": "noun",
                "morpheme": "x", "type": "prefix", "source_rows": [103],
                "evidence": "MorphyNet English derivational morphology v1",
                "validation": {"status": "review_required", "review_reasons": ["prefix_relation_base_not_found_in_target"]},
                "connectivity_excluded": True, "partition_reason": "prefix_relation_base_not_found_in_target",
                "source_cluster": 0, "target_cluster": 0,
            }
            audit = {"groups": [{
                "source_component_index": 4, "source_base_candidates": ["alpha"],
                "clusters": [{
                    "cluster_index": 0, "base_candidates": ["alpha", "gamma"], "member_count": 4,
                    "review_reasons": ["multiple_boku_base_candidates_need_review"],
                    "members": members, "relationships": edges,
                }, {
                    "cluster_index": 1, "base_candidates": [], "member_count": 4,
                    "review_reasons": [],
                    "members": [
                        {"word": "other", "pos": ["noun"], "status": "source_attested_not_in_boku", "lexical_validation": {"wordnet_pos": ["noun"]}},
                        {"word": "decelerate", "pos": ["verb"], "status": "source_attested_not_in_boku", "lexical_validation": {"wordnet_pos": ["verb"]}},
                        {"word": "petrodollar", "pos": ["noun"], "status": "source_attested_not_in_boku", "lexical_validation": {"wordnet_pos": ["noun"]}},
                        {"word": "unisex", "pos": ["adjective"], "status": "source_attested_not_in_boku", "lexical_validation": {"wordnet_pos": ["adjective"]}},
                    ], "relationships": [],
                }],
                "quarantined_cross_cluster_edges": [cross_edge, spelling_exception, generic_prefix_one, generic_prefix_two, intra_edge],
            }]}
            source = root / "audit.json"
            source.write_text(json.dumps(audit), encoding="utf-8")
            output = root / "graph.json"
            report = root / "report.md"
            review_report = root / "prefix-review.md"
            multiple_parent_report = root / "multiple-parent-review.md"
            cluster_review_report = root / "cluster-review.md"
            sense_review_report = root / "sense-review.md"
            prefix_sense_review_report = root / "prefix-sense-review.md"
            combining_form_report = root / "combining-form-review.md"
            reviewed_combining_form_report = root / "reviewed-combining-form-review.md"
            candidate_inventory = Path(__file__).resolve().parents[1] / "data" / "research" / "combining_forms_candidates.json"
            subprocess.run([
                sys.executable, str(SCRIPT), "--graph-audit", str(source),
                "--out", str(output), "--report", str(report),
                "--prefix-review-report", str(review_report),
                "--multiple-parent-report", str(multiple_parent_report),
                "--cluster-review-report", str(cluster_review_report),
                "--sense-review-report", str(sense_review_report),
                "--prefix-sense-review-report", str(prefix_sense_review_report),
                "--combining-form-candidates", str(candidate_inventory),
                "--combining-form-report", str(combining_form_report),
                "--reviewed-combining-form-report", str(reviewed_combining_form_report),
            ], check=True, capture_output=True, text=True)

            result = json.loads(output.read_text(encoding="utf-8"))
            nodes = {node["node_id"]: node for node in result["nodes"]}
            self.assertIn("alpha#noun", nodes)
            self.assertIn("alpha#adjective", nodes)
            self.assertNotEqual(nodes["alpha#noun"]["node_id"], nodes["alpha#adjective"]["node_id"])
            self.assertIn("ghost#verb", nodes)
            self.assertTrue(nodes["ghost#verb"]["placeholder"])
            self.assertIn("alpha#unknown", nodes)
            self.assertTrue(nodes["alpha#unknown"]["placeholder"])
            self.assertEqual(nodes["alpha#unknown"]["candidate_pos"], ["adjective", "noun"])
            self.assertEqual(nodes["alpha#unknown"]["placeholder_reason"], "ambiguous_pos")
            self.assertIn(
                "edge_endpoint_pos_unresolved",
                {warning["type"] for warning in result["integrity_warnings"]},
            )

            incoming = result["nodes_with_multiple_incoming_edges"]
            self.assertIn("beta#noun", incoming)
            self.assertGreaterEqual(result["stats"]["cycle_edges"], 1)
            details = {item["node_id"]: item for item in result["multiple_parent_details"]}
            self.assertEqual(details["beta#noun"]["incoming_edge_count"], 3)
            self.assertEqual(details["beta#noun"]["distinct_parent_count"], 3)
            self.assertEqual(result["stats"]["nodes_with_three_or_more_incoming_edges"], 1)

            exported = {
                row: edge
                for edge in result["edges"]
                for row in edge["source_evidence"]["source_rows"]
            }
            self.assertEqual(exported[10]["source_node_id"], "alpha#noun")
            self.assertEqual(exported[10]["target_node_id"], "beta#noun")
            self.assertEqual(exported[10]["source_evidence"]["dataset"],
                             "MorphyNet English derivational morphology v1")
            self.assertEqual(exported[11]["morpheme_type"], "prefix")
            self.assertEqual(exported[11]["morpheme"], "magneto")
            self.assertEqual(exported[11]["morpheme_classification_candidate"]["candidate_class"],
                             "initial_combining_form_candidate")
            self.assertFalse(exported[11]["morpheme_classification_candidate"]["approved"])
            self.assertTrue(exported[99]["connectivity_excluded"])
            self.assertEqual(exported[99]["partition_status"], "cross_cluster_review")
            self.assertEqual(exported[103]["partition_status"], "intra_cluster_quarantined_review")
            self.assertEqual(result["stats"]["cross_cluster_review_edges"], 4)
            self.assertEqual(result["stats"]["intra_cluster_quarantined_edges"], 1)
            self.assertEqual(result["stats"]["connectivity_excluded_edges"], 5)
            self.assertEqual(len(result["source_components"][0]["cross_cluster_edge_ids"]), 4)
            self.assertEqual(len(result["source_components"][0]["intra_cluster_quarantined_edge_ids"]), 1)
            self.assertEqual(len(result["source_components"][0]["quarantined_edge_ids"]), 5)
            self.assertNotIn("prefix#noun", nodes)
            self.assertNotEqual(exported[101]["source_node_id"], exported[102]["source_node_id"])
            self.assertTrue(nodes[exported[101]["source_node_id"]]["generic_placeholder"])
            self.assertTrue(nodes[exported[102]["source_node_id"]]["generic_placeholder"])
            self.assertEqual(result["stats"]["isolated_generic_source_placeholders"], 2)
            self.assertTrue(result["policy"]["generic_placeholder_sources_are_isolated"])
            self.assertEqual(exported[100]["surface_form_triage"]["category"],
                             "prefix_plus_near_base_edit_2")
            curated = next(edge for edge in result["edges"] if edge["morpheme_type"] == "curated_seed")
            self.assertEqual(curated["source_evidence"]["source_name"], "Boku curated family seed")
            self.assertIsNone(curated["source_evidence"]["source_sha256"])
            self.assertEqual(curated["source_pos_original"], "unknown")
            self.assertEqual(curated["source_pos_resolution"], "ambiguous_member_pos")
            self.assertFalse(result["policy"]["automatic_family_approval"])
            self.assertTrue(report.exists())
            self.assertTrue(review_report.exists())
            self.assertIn("accelerate#verb -> decelerate#verb", review_report.read_text(encoding="utf-8"))
            self.assertTrue(multiple_parent_report.exists())
            self.assertIn("beta#noun", multiple_parent_report.read_text(encoding="utf-8"))
            self.assertTrue(cluster_review_report.exists())
            self.assertIn("`alpha`, `gamma`", cluster_review_report.read_text(encoding="utf-8"))
            self.assertTrue(sense_review_report.exists())
            self.assertTrue(prefix_sense_review_report.exists())
            prefix_sense_text = prefix_sense_review_report.read_text(encoding="utf-8")
            self.assertIn("Quarantined prefix sense review", prefix_sense_text)
            self.assertIn("accelerate#verb -> decelerate#verb", prefix_sense_text)
            self.assertIn("WordNet glosses: none available.", prefix_sense_text)
            self.assertIn("Human decision:** pending", prefix_sense_text)
            self.assertIn("a sample definition", sense_review_report.read_text(encoding="utf-8"))
            self.assertEqual(result["stats"]["clusters_with_multiple_boku_anchors"], 1)
            self.assertTrue(combining_form_report.exists())
            self.assertTrue(reviewed_combining_form_report.exists())
            self.assertIn("Matched edge records:** 1", reviewed_combining_form_report.read_text(encoding="utf-8"))
            reviewed_text = reviewed_combining_form_report.read_text(encoding="utf-8")
            self.assertIn("\n", reviewed_text)
            self.assertNotIn("\\n", reviewed_text)
            self.assertIn("magneto", combining_form_report.read_text(encoding="utf-8"))
            cluster_details = result["cluster_review_details"][0]
            self.assertIn("beta#noun", {
                node["node_id"] for node in cluster_details["potential_bridge_nodes"]
            })
            beta_bridge = next(
                node for node in cluster_details["anchor_separating_bridge_nodes"]
                if node["node_id"] == "beta#noun"
            )
            self.assertEqual(beta_bridge["distinct_parent_count"], 3)
            self.assertIn("beta#noun", {
                node["node_id"] for node in cluster_details["multi_parent_anchor_bridge_nodes"]
            })



    def test_anchor_groups_preserve_same_spelling_across_pos(self):
        functions = runpy.run_path(str(SCRIPT))
        group_fn = functions["anchor_groups_after_removal"]
        adjacency = {
            "same#adjective": {"bridge#noun"},
            "same#noun": {"bridge#noun"},
            "other#noun": {"bridge#noun"},
            "bridge#noun": {"same#adjective", "same#noun", "other#noun"},
        }
        anchors = {"same#adjective", "same#noun", "other#noun"}
        nodes = {
            node_id: {"lemma": node_id.split("#")[0], "pos": node_id.split("#")[1]}
            for node_id in adjacency
        }
        groups = group_fn(adjacency, "bridge#noun", anchors, nodes)
        self.assertEqual(
            {tuple(group) for group in groups},
            {("same#adjective",), ("same#noun",), ("other#noun",)},
        )

if __name__ == "__main__":
    unittest.main()
