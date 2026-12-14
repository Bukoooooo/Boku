import csv
import json
import tempfile
import unittest
from pathlib import Path

from audit_family_shortlist_evidence_quality import audit


class EvidenceQualityAuditTests(unittest.TestCase):
    def write(self, path, fields, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_aggregate_evidence_coverage_without_row_level_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shortlist = root / "shortlist.csv"
            clean = root / "clean.csv"
            row = {
                "family_base": "base", "candidate_word": "candidate",
                "oewn_candidate_definitions": json.dumps([{"pos": "n", "definition": "test"}]),
                "oewn_candidate_definition_selection_status": "pos_fallback_no_exact_match",
                "oewn_matched_anchor_definitions": json.dumps([{"word": "anchor", "definitions": [{"pos": "v", "definition": "test"}]}]),
                "oewn_family_base_definitions": json.dumps([{"pos": "n", "definition": "test"}]),
                "oewn_matched_anchor_words": "anchor",
                "morphynet_relation_evidence": json.dumps([{"source_word": "anchor", "target_word": "candidate"}]),
                "affix_types": "suffix", "candidate_pos_values": "N",
                "source_pos_values": "V", "target_pos_values": "N",
                "relation_directions": "source_to_target",
                "morphology_review_flags": "no_common_inflection_pattern_flag",
            }
            self.write(shortlist, list(row), [row])
            self.write(clean, ["family_base", "candidate_word"], [{"family_base": "base", "candidate_word": "candidate"}])
            result = audit(shortlist, clean)
            self.assertEqual(result["strict_shortlist_rows"], 1)
            self.assertEqual(result["oewn_candidate_definition_rows"], 1)
            self.assertEqual(result["candidate_pos_fallback_rows"], 1)
            self.assertEqual(result["candidate_no_definition_rows"], 0)
            self.assertEqual(result["candidate_definition_pos_selection_status_counts"], {"pos_fallback_no_exact_match": 1})
            self.assertEqual(result["oewn_matched_anchor_definition_rows"], 1)
            self.assertEqual(result["rows_with_morphynet_relation_evidence"], 1)
            self.assertEqual(result["affix_type_occurrences"], {"suffix": 1})
            self.assertFalse(result["row_level_data_exported"])
            self.assertFalse(result["automatic_import"])

    def test_malformed_json_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shortlist = root / "shortlist.csv"
            clean = root / "clean.csv"
            self.write(shortlist, ["family_base", "candidate_word", "morphynet_relation_evidence"], [
                {"family_base": "base", "candidate_word": "candidate", "morphynet_relation_evidence": "bad"}
            ])
            self.write(clean, ["family_base", "candidate_word"], [])
            with self.assertRaisesRegex(ValueError, "malformed morphynet_relation_evidence"):
                audit(shortlist, clean)


if __name__ == "__main__":
    unittest.main()
