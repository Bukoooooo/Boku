import tempfile
import unittest
from pathlib import Path
from scripts.verify_family_boundary_morphynet_source_rows import build, read_source


class MorphyNetSourceRowVerificationTests(unittest.TestCase):
    def edge(self, row=2):
        return {
            "edge_id": "edge:1",
            "source": {"lemma": "accelerate"},
            "target": {"lemma": "decelerate"},
            "relationship": {
                "source_pos": "verb", "target_pos": "verb",
                "morpheme": "de", "morpheme_type": "prefix",
            },
            "provenance": {"source_rows": [row]},
            "partition": {"source_component_index": 34},
            "component_review_priority": "P1_both_endpoints_exact_pos_attested",
            "human_decision": "pending", "approved": False,
        }

    def source(self):
        return {
            2: {
                "source_lemma": "accelerate", "target_lemma": "decelerate",
                "source_pos": "verb", "target_pos": "verb",
                "morpheme": "de", "morpheme_type": "prefix",
                "raw_tsv_line": "accelerate\tdecelerate\tV\tV\tde\tprefix",
            }
        }

    def test_reader_parses_real_tsv_tabs_and_preserves_first_line(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "source.tsv"
            path.write_text("sense\tnonsense\tN\tN\tnon\tprefix\n", encoding="utf-8")
            _, rows = read_source(path)
            self.assertIn(1, rows)
            self.assertEqual(rows[1]["source_lemma"], "sense")
            self.assertEqual(rows[1]["morpheme_type"], "prefix")

    def test_exact_match(self):
        result = build({"edge_records": [self.edge()]}, self.source(), "abc", "abc")
        self.assertEqual(result["stats"]["exact_source_row_matches"], 1)
        self.assertEqual(result["stats"]["new_approvals_created"], 0)

    def test_mismatch_is_reported(self):
        edge = self.edge()
        edge["target"]["lemma"] = "other"
        result = build({"edge_records": [edge]}, self.source(), "abc", "abc")
        self.assertEqual(result["stats"]["field_mismatches"], 1)
        self.assertIn("target_lemma", result["records"][0]["source_rows"][0]["mismatches"])

    def test_missing_row_is_unverified(self):
        result = build({"edge_records": [self.edge(99)]}, self.source(), "abc", "abc")
        self.assertEqual(result["stats"]["unverified_proposals"], 1)

    def test_hash_mismatch_fails_closed(self):
        with self.assertRaises(ValueError):
            build({"edge_records": [self.edge()]}, self.source(), "bad", "expected")

    def test_decision_preserved(self):
        edge = self.edge()
        edge["human_decision"] = "reviewer_hold"
        result = build({"edge_records": [edge]}, self.source(), "abc")
        self.assertEqual(result["records"][0]["human_decision"], "reviewer_hold")


    def test_case_only_lemma_differences_are_normalized(self):
        edge = self.edge()
        edge["source"]["lemma"] = "Accelerate"
        result = build({"edge_records": [edge]}, self.source(), "abc", "abc")
        self.assertEqual(result["stats"]["normalized_matches"], 1)
        self.assertEqual(result["stats"]["field_mismatches"], 0)
        self.assertEqual(result["records"][0]["source_rows"][0]["case_only_fields"], ["source_lemma"])

    def test_unknown_pos_is_normalized_but_known_pos_enrichment_is_flagged(self):
        edge = self.edge()
        edge["target"]["lemma"] = "example"
        edge["relationship"]["target_pos"] = "noun"
        source = {2: dict(self.source()[2], target_lemma="example", target_pos="unknown",
                          target_pos_code="U")}
        result = build({"edge_records": [edge]}, source, "abc", "abc")
        self.assertEqual(result["stats"]["pos_enrichment_review"], 1)
        self.assertEqual(result["records"][0]["source_rows"][0]["pos_enrichment_fields"], ["target_pos"])

    def test_unresolved_placeholder_source_is_not_misreported_as_bad_row(self):
        edge = self.edge()
        edge["source"] = {"lemma": None, "placeholder": True}
        source = {2: dict(self.source()[2], source_lemma="prefix")}
        result = build({"edge_records": [edge]}, source, "abc", "abc")
        self.assertEqual(result["stats"]["placeholder_endpoint_unresolved"], 1)
        self.assertEqual(result["stats"]["field_mismatches"], 0)
        self.assertTrue(result["records"][0]["source_rows"][0]["source_endpoint_placeholder"])


if __name__ == "__main__":
    unittest.main()
