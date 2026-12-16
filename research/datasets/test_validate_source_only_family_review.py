import csv
import tempfile
import unittest
from pathlib import Path

from validate_source_only_family_review import validate_decisions


FIELDS = [
    "source_kind", "left_word", "right_word", "candidate_words", "known_anchors",
    "curated_family_bases", "relation_types", "source_pos_values", "target_pos_values",
    "candidate_pos_values", "affix_types", "morphemes", "relation_directions",
    "morphology_review_flags", "candidate_shapes", "review_statuses",
    "review_decision", "accepted_family_base", "decision_evidence", "reviewer_notes",
    "override_inflection_flag", "reviewed_by", "reviewed_at",
]


class SourceOnlyFamilyDecisionValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.etymology = self.root / "etymology.csv"
        self.morphynet = self.root / "morphynet.csv"
        self.decisions = self.root / "decisions.csv"
        with self.etymology.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["left_word", "right_word", "anchor_statuses", "candidate_shapes", "review_statuses"])
            writer.writeheader()
            writer.writerow({
                "left_word": "example",
                "right_word": "exampled",
                "anchor_statuses": "curated_family_anchor",
                "candidate_shapes": "single_token",
                "review_statuses": "",
            })
        with self.morphynet.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["left_word", "right_word", "anchor_statuses", "candidate_shapes", "review_statuses"])
            writer.writeheader()
        self.base = {
            "source_kind": "etymology_db",
            "left_word": "example",
            "right_word": "exampled",
            "candidate_words": "exampled",
            "known_anchors": "example",
            "curated_family_bases": "example",
            "relation_types": "derived_from",
            "candidate_shapes": "single_token",
            "review_statuses": "",
            "review_decision": "defer",
            "accepted_family_base": "",
            "decision_evidence": "",
            "reviewer_notes": "Needs a closer sense and usage check.",
            "override_inflection_flag": "false",
            "reviewed_by": "reviewer-01",
            "reviewed_at": "2026-12-16T12:00:00Z",
        }

    def tearDown(self):
        self.temp.cleanup()

    def write_decisions(self, rows):
        with self.decisions.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    def validate(self):
        return validate_decisions(self.decisions, self.etymology, self.morphynet)

    def test_valid_defer_is_counted(self):
        self.write_decisions([self.base.copy()])
        result = self.validate()
        self.assertEqual(result["valid_rows"], 1)
        self.assertEqual(result["decision_counts"], {"defer": 1})
        self.assertEqual(result["error_count"], 0)

    def test_invalid_acceptance_is_not_counted(self):
        row = self.base.copy()
        row.update({
            "review_decision": "accept_derivational",
            "accepted_family_base": "example",
            "decision_evidence": "",
            "reviewer_notes": "",
        })
        self.write_decisions([row])
        result = self.validate()
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decision_counts"], {})
        self.assertGreater(result["error_count"], 0)

    def test_duplicate_pair_invalidates_every_occurrence(self):
        first = self.base.copy()
        second = self.base.copy()
        second["review_decision"] = "ambiguous"
        self.write_decisions([first, second])
        result = self.validate()
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decision_counts"], {})
        self.assertEqual(result["error_count"], 2)

    def test_pair_outside_curated_shortlist_is_not_counted(self):
        row = self.base.copy()
        row["right_word"] = "unlisted"
        self.write_decisions([row])
        result = self.validate()
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["decision_counts"], {})


if __name__ == "__main__":
    unittest.main()
