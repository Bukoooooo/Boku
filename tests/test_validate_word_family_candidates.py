import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_word_family_candidates.py"


class CrossSourceValidationTest(unittest.TestCase):
    def test_attestation_pos_and_edge_review_without_automatic_approval(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            candidates = {"groups": [{
                "base_candidates": ["walk"],
                "members": [
                    {"word": "walk", "status": "in_boku_vocabulary", "pos": ["noun", "verb"]},
                    {"word": "walker", "status": "source_attested_not_in_boku", "pos": ["noun"]},
                    {"word": "walked", "status": "source_attested_not_in_boku", "pos": ["verb"]},
                    {"word": "prefix", "status": "source_attested_not_in_boku", "pos": ["noun"]},
                    {"word": "petrodollar", "status": "source_attested_not_in_boku", "pos": ["noun"]},
                    {"word": "account", "status": "source_attested_not_in_boku", "pos": ["noun"]},
                    {"word": "unaccountable", "status": "source_attested_not_in_boku", "pos": ["adjective"]},
                    {"word": "accelerate", "status": "source_attested_not_in_boku", "pos": ["verb"]},
                    {"word": "decelerate", "status": "source_attested_not_in_boku", "pos": ["verb"]},
                    {"word": "great", "status": "source_attested_not_in_boku", "pos": ["adjective"]},
                    {"word": "greater", "status": "source_attested_not_in_boku", "pos": ["adjective"]},
                ],
                "relationships": [
                    {"source": "walk", "target": "walker", "source_pos": "verb",
                     "target_pos": "noun", "morpheme": "er", "type": "suffix"},
                    {"source": "walk", "target": "walked", "source_pos": "verb",
                     "target_pos": "verb", "morpheme": "ed", "type": "suffix"},
                    {"source": "prefix", "target": "petrodollar", "source_pos": "noun",
                     "target_pos": "noun", "morpheme": "petro", "type": "prefix"},
                    {"source": "account", "target": "unaccountable", "source_pos": "noun",
                     "target_pos": "adjective", "morpheme": "un", "type": "prefix"},
                    {"source": "accelerate", "target": "decelerate", "source_pos": "verb",
                     "target_pos": "verb", "morpheme": "de", "type": "prefix"},
                    {"source": "great", "target": "greater", "source_pos": "adjective",
                     "target_pos": "adjective", "morpheme": "er", "type": "suffix"},
                ],
            }]}
            (root / "candidates.json").write_text(json.dumps(candidates), encoding="utf-8")
            (root / "scowl.txt").write_text("walker\nWalker\nWALKER\n", encoding="utf-8")
            wn = root / "wordnet"
            wn.mkdir()
            for name in ("index.noun", "index.verb", "index.adj", "index.adv"):
                (wn / name).write_text("", encoding="utf-8")
            (wn / "index.noun").write_text("walker n 1 0 1 0 00000000\n", encoding="utf-8")
            (wn / "index.verb").write_text("walk v 1 0 1 0 00000000\n", encoding="utf-8")
            for name in ("data.noun", "data.verb", "data.adj", "data.adv"):
                (wn / name).write_text("", encoding="utf-8")
            (wn / "data.noun").write_text(
                "00000001 03 n 02 walker 0 pedestrian 0 001 @ 00000002 n 0000 | a person who walks\n",
                encoding="utf-8"
            )
            subprocess.run([
                sys.executable, str(SCRIPT), "--candidates", str(root / "candidates.json"),
                "--scowl", str(root / "scowl.txt"), "--wordnet-dir", str(wn),
                "--out", str(root / "out.json"), "--report", str(root / "report.md")
            ], check=True, capture_output=True, text=True)
            result = json.loads((root / "out.json").read_text(encoding="utf-8"))
            group = result["groups"][0]
            members = {item["word"]: item for item in group["members"]}
            self.assertEqual(members["walk"]["validation_status"], "existing_boku_entry")
            self.assertEqual(members["walker"]["validation_status"], "supported_by_both_sources")
            self.assertEqual(members["walked"]["validation_status"], "no_external_source_match")
            self.assertEqual(members["walker"]["wordnet_senses"][0]["gloss"], "a person who walks")
            self.assertEqual(members["walker"]["wordnet_senses"][0]["lemmas"], ["pedestrian", "walker"])
            self.assertTrue(result["policy"]["wordnet_glosses_are_sense_evidence_not_family_proof"])
            self.assertFalse(group["component_is_importable_family"])
            edges = {item["target"]: item for item in group["relationships"]}
            self.assertIn("endpoint_pos_evidence_needs_review",
                          edges["walker"]["review_reasons"])
            self.assertIn("possible_inflectional_or_comparative_suffix_needs_review",
                          edges["walked"]["review_reasons"])
            self.assertIn("possible_inflectional_or_comparative_suffix_needs_review",
                          edges["greater"]["review_reasons"])
            self.assertNotIn("possible_inflectional_or_comparative_suffix_needs_review",
                             edges["walker"]["review_reasons"])
            self.assertIn("prefix_relation_base_not_found_in_target",
                          edges["petrodollar"]["review_reasons"])
            self.assertNotIn("prefix_relation_base_not_found_in_target",
                             edges["unaccountable"]["review_reasons"])
            self.assertIn("prefix_relation_base_not_found_in_target",
                          edges["decelerate"]["review_reasons"])
            self.assertFalse(result["policy"]["automatic_import_approved"])
            self.assertTrue(result["policy"]["esdb_has_partially_overlapping_provenance_with_wordnet"])
            self.assertTrue((root / "report.md").exists())


if __name__ == "__main__":
    unittest.main()
