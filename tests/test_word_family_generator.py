import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_word_families.py"


class GeneratorSmokeTest(unittest.TestCase):
    def test_builds_candidates_without_mutating_inputs(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "source.tsv").write_text(
                "eng\tnecessity\tnecessary\tN\tJ\tary\tsuffix\n"
                "eng\tnecessary\tnecessarily\tJ\tR\tly\tsuffix\n"
                "eng\twalk\twalked\tV\tV\ted\tsuffix\n"
                "fra\tbonjour\tbonjours\tN\tN\ts\tsuffix\n",
                encoding="utf-8",
            )
            (root / "vocabulary.json").write_text(
                json.dumps([["necessity", 1, "need", "necessity"]]), encoding="utf-8")
            (root / "families.json").write_text(
                json.dumps({"version": 3, "groups": [{"base": "necessity", "words": ["necessity", "necessary"]}]}),
                encoding="utf-8")
            (root / "metadata.json").write_text(
                json.dumps({"necessity": {"pos": ["noun"]}}), encoding="utf-8")
            before = (root / "vocabulary.json").read_text(encoding="utf-8")
            subprocess.run([
                sys.executable, str(SCRIPT), "--source", str(root / "source.tsv"),
                "--vocabulary", str(root / "vocabulary.json"), "--families", str(root / "families.json"),
                "--metadata", str(root / "metadata.json"), "--out", str(root / "out.json"),
                "--report", str(root / "report.md"),
            ], check=True, capture_output=True, text=True)
            result = json.loads((root / "out.json").read_text(encoding="utf-8"))
            self.assertEqual((root / "vocabulary.json").read_text(encoding="utf-8"), before)
            self.assertEqual(result["stats"]["input_derivational_edges"], 3)
            words = {m["word"] for g in result["groups"] for m in g["members"]}
            self.assertIn("necessarily", words)
            self.assertEqual(result["source"]["license"], "CC BY-SA 3.0")


if __name__ == "__main__":
    unittest.main()
