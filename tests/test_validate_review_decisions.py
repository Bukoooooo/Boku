import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_review_decision_schemas import edge_record, membership_record

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_review_decisions.py"


class ArtifactAwareReviewValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.manifest = {
            "branch": "research/word-family-expansion-2026-12-09",
            "commit_sha": "a" * 40,
            "workflow_run_id": 123456,
            "artifact_id": 654321,
            "artifact_filename": "research-artifact.zip",
            "artifact_sha256": "b" * 64,
            "datasets": {
                "MorphyNet": {
                    "version": "pinned-test-fixture",
                    "sha256": "c" * 64,
                    "license": "CC BY-SA 3.0",
                }
            },
        }
        self.edge = edge_record()
        self.membership = membership_record()
        self.graph = {
            "generated_by": "scripts/export_directed_word_family_graph.py",
            "policy": {"review_only": True, "automatic_family_approval": False},
            "nodes": [
                {"node_id": "node:walk", "lemma": "walk", "pos": "verb"},
                {"node_id": "node:stroll", "lemma": "stroll", "pos": "verb"},
                {"node_id": "node:walker", "lemma": "walker", "pos": "noun"},
            ],
            "edges": [{
                "edge_id": self.edge["edge_id"],
                "source_node_id": self.edge["source_node_id"],
                "target_node_id": self.edge["target_node_id"],
                "source_lemma": self.edge["source_lemma"],
                "target_lemma": self.edge["target_lemma"],
                "source_pos": self.edge["source_pos"],
                "target_pos": self.edge["target_pos"],
                "source_evidence": {
                    "source_rows": [44, 45],
                    "source_sha256": "c" * 64,
                    "license": "CC BY-SA 3.0",
                },
            }],
        }

    def tearDown(self):
        self.temp.cleanup()

    def run_validator(self, edge=None, membership=None, manifest=None, graph=None):
        paths = {
            "graph": self.root / "graph.json",
            "manifest": self.root / "manifest.json",
            "edge": self.root / "edge-decisions.json",
            "membership": self.root / "membership-decisions.json",
            "out": self.root / "report.json",
        }
        values = {
            "graph": self.graph if graph is None else graph,
            "manifest": self.manifest if manifest is None else manifest,
            "edge": ([self.edge] if edge is None else (edge if isinstance(edge, list) else [edge])),
            "membership": [self.membership if membership is None else membership],
        }
        for key, value in values.items():
            paths[key].write_text(json.dumps(value), encoding="utf-8")
        result = subprocess.run([
            sys.executable, str(SCRIPT),
            "--graph", str(paths["graph"]),
            "--manifest", str(paths["manifest"]),
            "--edge-decisions", str(paths["edge"]),
            "--membership-decisions", str(paths["membership"]),
            "--out", str(paths["out"]),
        ], cwd=ROOT, capture_output=True, text=True)
        report = json.loads(paths["out"].read_text(encoding="utf-8"))
        return result, report

    def test_matching_artifact_edge_and_membership_pass(self):
        result, report = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(report["valid"])
        self.assertEqual(report["counts"]["errors"], 0)
        self.assertFalse(report["production_approved"])

    def test_source_rows_require_exact_set_match(self):
        edge = dict(self.edge)
        edge["source_rows"] = [44]
        result, report = self.run_validator(edge=edge)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("source_rows are not an exact match" in item for item in report["errors"]))

    def test_stale_edge_id_fails_closed(self):
        edge = dict(self.edge)
        edge["edge_id"] = "edge:" + "e" * 20
        result, report = self.run_validator(edge=edge)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("stale edge_id" in item for item in report["errors"]))

    def test_artifact_hash_mismatch_fails_closed(self):
        manifest = dict(self.manifest)
        manifest["artifact_sha256"] = "f" * 64
        result, report = self.run_validator(manifest=manifest)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("provenance mismatch for artifact_sha256" in item for item in report["errors"]))

    def test_membership_cannot_reuse_pending_edge(self):
        edge = dict(self.edge)
        edge["decision"] = "pending"
        result, report = self.run_validator(edge=edge)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("lacks an independently accepted edge decision" in item for item in report["errors"]))


    def test_missing_graph_edge_endpoint_fails_closed(self):
        graph = dict(self.graph)
        graph["nodes"] = [self.graph["nodes"][0]]
        result, report = self.run_validator(graph=graph)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("graph edge endpoint target_node_id is absent" in item for item in report["errors"]))

    def test_non_object_decision_record_fails_closed(self):
        paths = {
            "graph": self.root / "graph.json",
            "manifest": self.root / "manifest.json",
            "edge": self.root / "edge-decisions.json",
            "membership": self.root / "membership-decisions.json",
            "out": self.root / "report.json",
        }
        for key, value in {
            "graph": self.graph,
            "manifest": self.manifest,
            "edge": ["not-an-object"],
            "membership": [self.membership],
        }.items():
            paths[key].write_text(json.dumps(value), encoding="utf-8")
        result = subprocess.run([
            sys.executable, str(SCRIPT),
            "--graph", str(paths["graph"]),
            "--manifest", str(paths["manifest"]),
            "--edge-decisions", str(paths["edge"]),
            "--membership-decisions", str(paths["membership"]),
            "--out", str(paths["out"]),
        ], cwd=ROOT, capture_output=True, text=True)
        report = json.loads(paths["out"].read_text(encoding="utf-8"))
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("record is not an object" in item for item in report["errors"]))

    def test_membership_rejects_unrelated_accepted_edge(self):
        unrelated = dict(self.edge)
        unrelated.update({
            "decision_id": "decision-edge-unrelated",
            "edge_id": "edge:" + "e" * 20,
            "source_node_id": "node:stroll",
            "source_lemma": "stroll",
        })
        graph = dict(self.graph)
        graph["edges"] = list(self.graph["edges"]) + [{
            "edge_id": unrelated["edge_id"],
            "source_node_id": "node:stroll",
            "target_node_id": "node:walker",
            "source_lemma": "stroll",
            "target_lemma": "walker",
            "source_pos": "verb",
            "target_pos": "noun",
            "source_evidence": {
                "source_rows": [46],
                "source_sha256": "c" * 64,
                "license": "CC BY-SA 3.0",
            },
        }]
        unrelated["source_rows"] = [46]
        membership = dict(self.membership)
        membership["membership_basis"] = "derivational_network"
        membership["accepted_edge_ids"] = [unrelated["edge_id"]]
        result, report = self.run_validator(edge=[self.edge, unrelated], membership=membership, graph=graph)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("do not form a directed path" in item for item in report["errors"]))

    def test_multi_parent_membership_accepts_path_from_either_anchor(self):
        second_edge = dict(self.edge)
        second_edge.update({
            "decision_id": "decision-edge-2",
            "edge_id": "edge:" + "e" * 20,
            "source_node_id": "node:stroll",
            "source_lemma": "stroll",
        })
        graph = dict(self.graph)
        graph["edges"] = list(self.graph["edges"]) + [{
            "edge_id": second_edge["edge_id"],
            "source_node_id": "node:stroll",
            "target_node_id": "node:walker",
            "source_lemma": "stroll",
            "target_lemma": "walker",
            "source_pos": "verb",
            "target_pos": "noun",
            "source_evidence": {
                "source_rows": [46],
                "source_sha256": "c" * 64,
                "license": "CC BY-SA 3.0",
            },
        }]
        second_edge["source_rows"] = [46]
        membership = dict(self.membership)
        membership["membership_basis"] = "derivational_network"
        membership["anchor_node_ids"] = ["node:walk", "node:stroll"]
        membership["accepted_edge_ids"] = [self.edge["edge_id"], second_edge["edge_id"]]
        result, report = self.run_validator(edge=[self.edge, second_edge], membership=membership, graph=graph)
        self.assertEqual(result.returncode, 0, report["errors"])
        self.assertTrue(report["valid"])

    def test_stale_anchor_fails_closed(self):
        membership = dict(self.membership)
        membership["anchor_node_ids"] = ["missing#noun"]
        result, report = self.run_validator(membership=membership)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("stale anchor_node_id" in item for item in report["errors"]))


if __name__ == "__main__":
    unittest.main()
