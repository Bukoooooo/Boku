import csv
import json
import tempfile
import unittest
from pathlib import Path

from crosscheck_source_only_review_with_oewn import crosscheck


class SourceOnlyOEWNTests(unittest.TestCase):
    def test_headword_pos_and_derivation_evidence_are_separated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oewn = root / "oewn"
            oewn.mkdir()
            entries = {
                "active": {"a": {"sense": [{"derivation": ["act%1:00:00::"]}]}},
                "act": {"n": {"sense": [{"derivation": ["active%3:00:00::"]}]}},
                "teacher": {"n": {"sense": [{"derivation": ["teach%2:00:00::"]}]}},
                "teach": {"v": {"sense": [{"derivation": ["teacher%1:00:00::"]}]}},
                "acting": {"a": {"sense": []}, "n": {"sense": []}},
            }
            (oewn / "entries-a.json").write_text(json.dumps(entries), encoding="utf-8")

            template = root / "template.csv"
            fields = [
                "source_kind", "candidate_words", "known_anchors",
                "curated_family_bases", "candidate_pos_values",
            ]
            with template.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows([
                    {"source_kind": "etymology_db", "candidate_words": "active", "known_anchors": "act", "curated_family_bases": "act", "candidate_pos_values": ""},
                    {"source_kind": "morphynet", "candidate_words": "teacher", "known_anchors": "teach", "curated_family_bases": "teach", "candidate_pos_values": "N"},
                    {"source_kind": "morphynet", "candidate_words": "unhelp", "known_anchors": "help", "curated_family_bases": "help", "candidate_pos_values": "V"},
                    {"source_kind": "morphynet", "candidate_words": "acting", "known_anchors": "act", "curated_family_bases": "act", "candidate_pos_values": "J"},
                ])

            output, summary = root / "crosscheck.csv", root / "summary.json"
            result = crosscheck(template, oewn, output, summary)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(result["template_rows_checked"], 4)
            self.assertEqual(result["oewn_headword_match_rows"], 3)
            self.assertEqual(result["oewn_direct_pair_match_rows"], 2)
            self.assertEqual(result["oewn_curated_family_base_match_rows"], 2)
            self.assertEqual(result["evidence_counts_by_source"]["etymology_db"]["headword_match_rows"], 1)
            self.assertEqual(result["evidence_counts_by_source"]["morphynet"]["direct_pair_match_rows"], 1)

            by_source = {row["candidate_words"]: row for row in rows}
            self.assertEqual(by_source["active"]["oewn_pos_status"], "not_comparable")
            self.assertEqual(by_source["active"]["oewn_derivation_pair_match"], "yes")
            self.assertEqual(by_source["teacher"]["oewn_pos_status"], "match")
            self.assertEqual(by_source["acting"]["oewn_pos_status"], "match")
            self.assertEqual(by_source["unhelp"]["oewn_pos_status"], "no_oewn_headword")
            self.assertEqual(by_source["unhelp"]["oewn_derivation_pair_match"], "no")
            self.assertFalse(result["automatic_import"])


if __name__ == "__main__":
    unittest.main()
