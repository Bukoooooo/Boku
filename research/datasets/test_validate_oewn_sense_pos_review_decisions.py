import csv
import tempfile
import unittest
from pathlib import Path

from validate_oewn_sense_pos_review_decisions import validate


FIELDS = [
    "morphynet_queue_row", "review_reason", "source_word", "target_word",
    "candidate_word", "candidate_pos", "oewn_candidate_sense_pos_values",
    "review_decision", "reviewer_id", "reviewed_at_utc", "evidence_or_rationale",
]


class OEWNSensePosDecisionValidatorTests(unittest.TestCase):
    def write_csv(self, path, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.queue = self.root / "queue.csv"
        self.decisions = self.root / "decisions.csv"
        self.base = {
            "morphynet_queue_row": "10",
            "review_reason": "candidate_sense_pos_conflict",
            "source_word": "example-source",
            "target_word": "example-target",
            "candidate_word": "example-target",
            "candidate_pos": "N",
            "oewn_candidate_sense_pos_values": "v",
            "review_decision": "",
            "reviewer_id": "",
            "reviewed_at_utc": "",
            "evidence_or_rationale": "",
        }
        self.write_csv(self.queue, [self.base.copy()])

    def tearDown(self):
        self.temp.cleanup()

    def test_blank_queue_is_valid_and_pending(self):
        self.write_csv(self.decisions, [self.base.copy()])
        result = validate(self.queue, self.decisions)
        self.assertEqual(result["queue_rows"], 1)
        self.assertEqual(result["pending_rows"], 1)
        self.assertEqual(result["completed_decisions"], 0)
        self.assertFalse(result["automatic_import"])

    def test_valid_decision_is_counted_without_lexical_export(self):
        row = self.base.copy()
        row.update({
            "review_decision": "accept_morphynet_pos",
            "reviewer_id": "reviewer-01",
            "reviewed_at_utc": "2026-12-14T12:00:00Z",
            "evidence_or_rationale": "Candidate-side source record supports the POS choice.",
        })
        self.write_csv(self.decisions, [row])
        result = validate(self.queue, self.decisions)
        self.assertEqual(result["completed_decisions"], 1)
        self.assertEqual(result["decision_counts"]["accept_morphynet_pos"], 1)
        self.assertFalse(result["lexical_forms_or_sense_locators_exported"])

    def test_duplicate_decisions_are_rejected(self):
        self.write_csv(self.decisions, [self.base.copy(), self.base.copy()])
        with self.assertRaisesRegex(ValueError, "More than one decision"):
            validate(self.queue, self.decisions)

    def test_unknown_queue_locator_is_rejected(self):
        row = self.base.copy()
        row["morphynet_queue_row"] = "999"
        self.write_csv(self.decisions, [row])
        with self.assertRaisesRegex(ValueError, "outside the private review queue"):
            validate(self.queue, self.decisions)

    def test_non_utc_timestamp_is_rejected(self):
        row = self.base.copy()
        row.update({
            "review_decision": "defer",
            "reviewer_id": "reviewer-01",
            "reviewed_at_utc": "2026-12-14T15:00:00+03:00",
            "evidence_or_rationale": "Need further review.",
        })
        self.write_csv(self.decisions, [row])
        with self.assertRaisesRegex(ValueError, "strict UTC timestamp"):
            validate(self.queue, self.decisions)

    def test_impossible_utc_date_is_rejected(self):
        row = self.base.copy()
        row.update({
            "review_decision": "defer",
            "reviewer_id": "reviewer-01",
            "reviewed_at_utc": "2026-99-99T12:00:00Z",
            "evidence_or_rationale": "Need further review.",
        })
        self.write_csv(self.decisions, [row])
        with self.assertRaisesRegex(ValueError, "not a valid UTC date-time"):
            validate(self.queue, self.decisions)

    def test_decision_without_rationale_is_rejected(self):
        row = self.base.copy()
        row.update({
            "review_decision": "reject_morphynet_relation",
            "reviewer_id": "reviewer-01",
            "reviewed_at_utc": "2026-12-14T12:00:00Z",
        })
        self.write_csv(self.decisions, [row])
        with self.assertRaisesRegex(ValueError, "missing evidence_or_rationale"):
            validate(self.queue, self.decisions)

    def test_partial_pending_metadata_is_rejected(self):
        row = self.base.copy()
        row["reviewer_id"] = "reviewer-01"
        self.write_csv(self.decisions, [row])
        with self.assertRaisesRegex(ValueError, "partial reviewer metadata"):
            validate(self.queue, self.decisions)


if __name__ == "__main__":
    unittest.main()
