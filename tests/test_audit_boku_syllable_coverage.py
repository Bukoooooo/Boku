import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.audit_boku_syllable_coverage import build_audit


class BokuSyllableCoverageAuditTests(unittest.TestCase):
    def test_classifies_candidates_variants_manual_words_and_existing_exceptions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            vocabulary = [
                ["exact", 1, "definition", "exact"],
                ["our", 1, "definition", "our"],
                ["estimated", 1, "definition", "estimated"],
                ["candidate", 1, "definition", "candidate"],
                ["forte", 1, "definition", "forte"],
                ["unknown", 1, "definition", "unknown"],
                ["estimated-no-source", 1, "definition", "estimated-no-source"],
            ]
            metadata = {
                "exact": {"syllables": 2},
                "our": {"syllables": 1},
                "estimated": {"syllables": 1, "syllablesEstimated": True},
                "estimated-no-source": {"syllables": 2, "syllablesEstimated": True},
            }
            (root / "vocabulary.json").write_text(json.dumps(vocabulary), encoding="utf-8")
            (root / "word-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
            (root / "pysyllables.txt").write_text(
                "exact 2\nour 2\nestimated 4\ncandidate 3\nforte 2\n",
                encoding="utf-8",
            )
            (root / "cmudict-0.7b").write_text(
                "EXACT EH0 G Z AE1 K T\n"
                "OUR AW1 ER0\n"
                "OUR(1) AW1 R\n"
                "ESTIMATED EH1 S T AH0 M EY2 T IH0 D\n"
                "CANDIDATE K AE1 N D AH0 D EY2 T\n"
                "FORTE F AO1 R T EY2\n"
                "FORTE(1) F AO1 R T\n",
                encoding="latin-1",
            )
            args = SimpleNamespace(
                vocabulary=root / "vocabulary.json",
                metadata=root / "word-metadata.json",
                pysyllables=root / "pysyllables.txt",
                cmudict=root / "cmudict-0.7b",
                pysyllables_revision="fixture-revision",
                pysyllables_blob_sha="fixture-blob",
                cmudict_revision="fixture-cmudict-revision",
                cmudict_blob_sha="fixture-cmudict-blob",
                out_json=root / "audit.json",
                report=root / "audit.md",
            )
            result = build_audit(args)
            records = {record["word"]: record for record in result["records"]}
            self.assertEqual(records["candidate"]["status"], "unambiguous_source_candidate")
            self.assertEqual(records["candidate"]["proposed_syllables"], 3)
            self.assertEqual(records["forte"]["status"], "pronunciation_variant_review")
            self.assertEqual(records["forte"]["cmudict_syllable_counts"], [1, 2])
            self.assertEqual(records["unknown"]["status"], "manual_pronunciation_review")
            self.assertEqual(records["our"]["status"], "existing_alternative_pronunciation")
            self.assertEqual(records["estimated"]["status"], "existing_estimated_override")
            self.assertEqual(records["estimated-no-source"]["status"], "existing_estimated_no_source")
            self.assertEqual(result["stats"]["vocabulary_words"], 7)
            self.assertEqual(result["stats"]["unambiguous_source_candidates"], 1)
            self.assertEqual(result["stats"]["pronunciation_variant_reviews"], 1)
            self.assertEqual(result["stats"]["manual_pronunciation_reviews"], 1)
            self.assertEqual(result["policy"]["production_changes_created"], 0)
            self.assertTrue(all(record["approved"] is False for record in result["records"]))
            self.assertTrue(args.out_json.exists())
            self.assertTrue(args.report.exists())


if __name__ == "__main__":
    unittest.main()
