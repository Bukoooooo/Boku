import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_word_family_graph.py"


class GraphPartitionAuditTest(unittest.TestCase):
    def test_quarantines_suspicious_prefix_edge_but_preserves_relationship(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            words = ("sex", "unisex", "prefix", "petrodollar")
            candidates = {"groups": [{
                "base_candidates": ["sex", "prefix"],
                "members": [{"word": word, "status": "source_attested_not_in_boku", "pos": ["noun"]}
                            for word in words],
                "relationships": [
                    {"source": "sex", "target": "unisex", "source_pos": "noun", "target_pos": "noun",
                     "morpheme": "uni", "type": "prefix", "source_rows": [1]},
                    {"source": "prefix", "target": "petrodollar", "source_pos": "noun", "target_pos": "noun",
                     "morpheme": "petro", "type": "prefix", "source_rows": [2]},
                ],
            }]}
            validation = {"groups": [{
                "members": [{"word": word, "validation_status": "supported_by_one_source"}
                            for word in words],
                "relationships": [
                    {"source": "sex", "target": "unisex", "source_pos": "noun", "target_pos": "noun",
                     "morpheme": "uni", "type": "prefix", "source_rows": [1],
                     "validation_status": "lexically_supported_candidate", "review_reasons": []},
                    {"source": "prefix", "target": "petrodollar", "source_pos": "noun", "target_pos": "noun",
                     "morpheme": "petro", "type": "prefix", "source_rows": [2],
                     "validation_status": "review_required",
                     "review_reasons": ["prefix_relation_base_not_found_at_target_end"]},
                ],
            }]}
            (root / "candidates.json").write_text(json.dumps(candidates), encoding="utf-8")
            (root / "validation.json").write_text(json.dumps(validation), encoding="utf-8")
            subprocess.run([
                sys.executable, str(SCRIPT), "--candidates", str(root / "candidates.json"),
                "--validation", str(root / "validation.json"), "--out", str(root / "out.json"),
                "--report", str(root / "report.md")
            ], check=True, capture_output=True, text=True)
            result = json.loads((root / "out.json").read_text(encoding="utf-8"))
            group = result["groups"][0]
            self.assertEqual(group["partitioned_cluster_count"], 3)
            cut = group["quarantined_cross_cluster_edges"][0]
            self.assertEqual(cut["target"], "petrodollar")
            self.assertTrue(cut["connectivity_excluded"])
            self.assertFalse(group["family_approved"])
            self.assertTrue(result["policy"]["cut_edges_preserved_as_reviewable_cross_cluster_links"])
            self.assertTrue((root / "report.md").exists())


if __name__ == "__main__":
    unittest.main()
