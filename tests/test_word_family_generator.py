import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_word_families.py"


class GeneratorSmokeTest(unittest.TestCase):
    def test_builds_candidates_without_mutating_inputs_and_keeps_provenance(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "source.tsv").write_text(
                "necessity\tnecessary\tN\tJ\tary\tsuffix\n"
                "necessity\tnecessary\tN\tJ\tary\tsuffix\n"
                "necessary\tnecessarily\tJ\tR\tly\tsuffix\n",
                encoding="utf-8",
            )
            (root / "vocabulary.json").write_text(
                json.dumps([["necessity", 1, "need", "necessity"]]), encoding="utf-8")
            (root / "families.json").write_text(
                json.dumps({"version": 3, "groups": [
                    {"base": "necessity", "words": ["necessity", "necessary"]}
                ]}), encoding="utf-8")
            (root / "metadata.json").write_text(
                json.dumps({"necessity": {"pos": ["noun"]}}), encoding="utf-8")
            before = {
                name: (root / name).read_text(encoding="utf-8")
                for name in ("vocabulary.json", "families.json", "metadata.json")
            }
            subprocess.run([
                sys.executable, str(SCRIPT), "--source", str(root / "source.tsv"),
                "--vocabulary", str(root / "vocabulary.json"),
                "--families", str(root / "families.json"),
                "--metadata", str(root / "metadata.json"),
                "--out", str(root / "out.json"),
                "--report", str(root / "report.md"),
            ], check=True, capture_output=True, text=True)
            result = json.loads((root / "out.json").read_text(encoding="utf-8"))
            for name, original in before.items():
                self.assertEqual((root / name).read_text(encoding="utf-8"), original)

            self.assertEqual(result["stats"]["input_unique_derivational_edges"], 2)
            self.assertEqual(result["source"]["license"], "CC BY-SA 3.0")
            self.assertFalse(result["policy"]["inflectional_data_imported"])
            self.assertFalse(result["policy"]["spelling_similarity_used_as_relationship_evidence"])

            edges = [
                edge for group in result["groups"]
                for edge in group["relationships"]
                if edge["type"] != "curated_seed"
            ]
            necessity_edge = next(
                edge for edge in edges
                if edge["source"] == "necessity" and edge["target"] == "necessary"
            )
            self.assertEqual(necessity_edge["source_rows"], [1, 2])

            words = {member["word"] for group in result["groups"] for member in group["members"]}
            self.assertIn("necessarily", words)
            self.assertIn("necessary", words)
            self.assertNotIn("walked", words)
            self.assertTrue((root / "report.md").exists())

    def test_inflectional_source_row_is_not_treated_as_derivation_by_fixture_policy(self):
        # The generator accepts only a derivational source file. This test deliberately
        # keeps inflectional paradigms out of that input instead of treating -ed/-s/-ing
        # forms as family edges.
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "source.tsv").write_text(
                "walk\twalker\tV\tN\ter\tsuffix\n",
                encoding="utf-8",
            )
            (root / "vocabulary.json").write_text('[["walk", 1, "", "walk"]]', encoding="utf-8")
            (root / "families.json").write_text('{"groups":[]}', encoding="utf-8")
            subprocess.run([
                sys.executable, str(SCRIPT), "--source", str(root / "source.tsv"),
                "--vocabulary", str(root / "vocabulary.json"),
                "--families", str(root / "families.json"),
                "--out", str(root / "out.json"),
                "--report", str(root / "report.md"),
            ], check=True, capture_output=True, text=True)
            result = json.loads((root / "out.json").read_text(encoding="utf-8"))
            words = {member["word"] for group in result["groups"] for member in group["members"]}
            self.assertEqual(words, {"walk", "walker"})


if __name__ == "__main__":
    unittest.main()
