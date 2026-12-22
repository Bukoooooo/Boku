import unittest

from research.datasets.publish_morphoseg_fixie_review_progress import aggregate_only_summary


class AggregateOnlyIntakeTests(unittest.TestCase):
    def test_summary_contains_counts_only_and_preserves_pending(self):
        validation = {
            "valid": True,
            "review_queue_items": 1786,
            "decisions_submitted": 3,
            "valid_decisions": 3,
            "pending": 1783,
            "priorities": {
                "P1": {"packet_items": 82, "decisions_submitted": 1, "valid_decisions": 1,
                       "pending": 81, "decision_counts": {"defer": 1},
                       "errors": []},
                "P2": {"packet_items": 19, "decisions_submitted": 0, "valid_decisions": 0,
                       "pending": 19, "decision_counts": {}, "errors": []},
                "P3": {"packet_items": 684, "decisions_submitted": 1, "valid_decisions": 1,
                       "pending": 683, "decision_counts": {"retain_multiple_alternatives": 1},
                       "errors": []},
                "P4": {"packet_items": 1001, "decisions_submitted": 1, "valid_decisions": 1,
                       "pending": 1000, "decision_counts": {"accept_both_as_alternatives": 1},
                       "errors": []},
            },
        }
        result = aggregate_only_summary(validation, "a" * 64, ["P1-decisions.jsonl"])
        self.assertEqual(result["pending"], 1783)
        self.assertEqual(result["priorities"]["P1"]["decision_counts"], {"defer": 1})
        serialized = str(result)
        for forbidden in ("reviewer_notes", "decision_evidence", "review_item_id",
                          "private-word", "reviewer-01", "errors"):
            self.assertNotIn(forbidden, serialized)
        self.assertFalse(result["automatic_approval"])
        self.assertFalse(result["production_import_authorized"])

    def test_invalid_intake_cannot_be_published(self):
        with self.assertRaises(ValueError):
            aggregate_only_summary({"valid": False}, "b" * 64, [])


if __name__ == "__main__":
    unittest.main()
