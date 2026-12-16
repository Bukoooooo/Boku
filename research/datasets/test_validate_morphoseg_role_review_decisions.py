import json
import tempfile
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

from research.datasets.validate_morphoseg_role_review_decisions import validate

PAIR = "a" * 64


class MorphoSegRoleDecisionValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.packet = self.root / "packet.json"
        self.packet.write_text(json.dumps({
            "items": [{
                "pair_id": PAIR,
                "morphoseg": {"segments": ["un", "kind", "ness"]},
            }]
        }), encoding="utf-8")
        self.decisions = self.root / "decisions.jsonl"

    def tearDown(self):
        self.tmp.cleanup()

    def write_decision(self, row):
        self.decisions.write_text(json.dumps(row) + "\n", encoding="utf-8")

    def valid_row(self):
        return {
            "pair_id": PAIR,
            "review_decision": "accept_fixie",
            "decision_evidence": "Dictionary and morphological evidence checked.",
            "reviewed_by": "reviewer-01",
            "reviewed_at_utc": "2026-12-14T12:00:00Z",
        }

    def test_review_schema_accepts_utc_z_and_rejects_offset(self):
        schema_path = Path(__file__).with_name("morphoseg_role_review_decision_schema.json")
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        valid = self.valid_row()
        self.assertEqual(list(validator.iter_errors(valid)), [])
        offset = dict(valid)
        offset["reviewed_at_utc"] = "2026-12-14T12:00:00+03:00"
        self.assertTrue(any(error.validator == "pattern" for error in validator.iter_errors(offset)))

    def test_valid_decision_passes_and_summary_is_aggregate_only(self):
        self.write_decision(self.valid_row())
        result = validate(self.decisions, self.packet)
        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["decided_pairs"], 1)
        self.assertEqual(result["undecided_pairs"], 0)
        self.assertFalse(result["automatic_role_resolution"])
        self.assertNotIn(PAIR, json.dumps(result))

    def test_invalid_decision_is_not_counted_as_valid_or_decided(self):
        row = self.valid_row()
        row["review_decision"] = "unsupported_choice"
        self.write_decision(row)
        result = validate(self.decisions, self.packet)
        self.assertEqual(result["decision_rows"], 1)
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decided_pairs"], 0)
        self.assertEqual(result["undecided_pairs"], 1)
        self.assertEqual(result["decision_counts"], {})

    def test_valid_decision_counts_exclude_invalid_json_lines(self):
        row = self.valid_row()
        self.decisions.write_text(json.dumps(row) + "\n{invalid json}\n", encoding="utf-8")
        result = validate(self.decisions, self.packet)
        self.assertEqual(result["decision_rows"], 2)
        self.assertEqual(result["valid_rows"], 1)
        self.assertEqual(result["decided_pairs"], 1)
        self.assertEqual(result["undecided_pairs"], 0)
        self.assertEqual(result["decision_counts"], {"accept_fixie": 1})

    def test_unknown_pair_is_rejected(self):
        row = self.valid_row()
        row["pair_id"] = "b" * 64
        self.write_decision(row)
        result = validate(self.decisions, self.packet)
        self.assertIn("pair_id_not_in_current_private_packet", {e["error"] for e in result["errors"]})

    def test_duplicate_pair_decisions_are_rejected(self):
        row = self.valid_row()
        self.decisions.write_text(json.dumps(row) + "\n" + json.dumps(row) + "\n", encoding="utf-8")
        result = validate(self.decisions, self.packet)
        self.assertIn("duplicate_pair_decision", {e["error"] for e in result["errors"]})
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decided_pairs"], 0)
        self.assertEqual(result["undecided_pairs"], 1)
        self.assertEqual(result["decision_counts"], {})

    def test_conflicting_duplicate_decisions_invalidate_both_choices(self):
        first = self.valid_row()
        second = self.valid_row()
        second["review_decision"] = "accept_morphoseg"
        second["decision_evidence"] = "Alternative source evidence checked."
        self.decisions.write_text(
            json.dumps(first) + "\n" + json.dumps(second) + "\n", encoding="utf-8"
        )
        result = validate(self.decisions, self.packet)
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decided_pairs"], 0)
        self.assertEqual(result["undecided_pairs"], 1)
        self.assertEqual(result["decision_counts"], {})

    def test_invalid_duplicate_still_invalidates_first_valid_decision(self):
        first = self.valid_row()
        second = self.valid_row()
        second["review_decision"] = "not_a_real_decision"
        self.decisions.write_text(
            json.dumps(first) + "\n" + json.dumps(second) + "\n", encoding="utf-8"
        )
        result = validate(self.decisions, self.packet)
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decided_pairs"], 0)
        self.assertEqual(result["undecided_pairs"], 1)
        self.assertEqual(result["decision_counts"], {})

    def test_utc_offset_timestamp_is_rejected(self):
        row = self.valid_row()
        row["reviewed_at_utc"] = "2026-12-14T12:00:00+03:00"
        self.write_decision(row)
        result = validate(self.decisions, self.packet)
        self.assertIn("timestamp_must_be_utc_z", {e["error"] for e in result["errors"]})

    def test_custom_role_sequence_must_match_segment_count(self):
        row = self.valid_row()
        row["review_decision"] = "accept_custom_analysis"
        row["custom_role_sequence"] = ["prefix", "root"]
        self.write_decision(row)
        result = validate(self.decisions, self.packet)
        self.assertIn("custom_role_sequence_length_mismatch", {e["error"] for e in result["errors"]})

    def test_ambiguous_requires_notes(self):
        row = self.valid_row()
        row["review_decision"] = "ambiguous"
        row.pop("decision_evidence")
        self.write_decision(row)
        result = validate(self.decisions, self.packet)
        self.assertIn("reviewer_notes_required", {e["error"] for e in result["errors"]})

    def test_unexpected_fields_are_rejected(self):
        row = self.valid_row()
        row["word"] = "secret"
        self.write_decision(row)
        result = validate(self.decisions, self.packet)
        self.assertIn("unexpected_fields", {e["error"] for e in result["errors"]})

    def test_duplicate_json_keys_are_rejected(self):
        self.decisions.write_text(
            '{"pair_id":"' + PAIR + '","pair_id":"' + PAIR + '"}\n', encoding="utf-8"
        )
        result = validate(self.decisions, self.packet)
        self.assertIn("invalid_json_or_duplicate_key", {e["error"] for e in result["errors"]})

    def test_non_string_pair_and_decision_values_fail_closed(self):
        self.decisions.write_text(
            '{"pair_id":[],"review_decision":[],"reviewed_by":"r","reviewed_at_utc":"2026-12-14T12:00:00Z"}\n',
            encoding="utf-8",
        )
        result = validate(self.decisions, self.packet)
        errors = {e["error"] for e in result["errors"]}
        self.assertIn("pair_id_invalid", errors)
        self.assertIn("unsupported_decision", errors)


if __name__ == "__main__":
    unittest.main()
