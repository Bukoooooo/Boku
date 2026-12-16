import csv
import tempfile
import unittest
from pathlib import Path

from validate_family_review_decisions import validate_decisions


FIELDS = [
    "family_base", "candidate_word", "review_decision", "accepted_family_base",
    "decision_evidence", "reviewer_notes", "override_inflection_flag",
    "morphology_review_flags", "oewn_pos_status", "reviewed_by", "reviewed_at",
]


class FamilyDecisionValidationTests(unittest.TestCase):
    def write_csv(self, path, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    def test_valid_derivational_acceptance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            self.write_csv(group, [{"family_base": "act", "candidate_word": "action", "review_decision": "", "accepted_family_base": "", "decision_evidence": "", "reviewer_notes": "", "override_inflection_flag": "false", "morphology_review_flags": "", "oewn_pos_status": "match", "reviewed_by": "tester", "reviewed_at": "2026-12-14T02:00:00Z"}])
            decisions = root / "decisions.csv"
            self.write_csv(decisions, [{"family_base": "act", "candidate_word": "action", "review_decision": "accept_derivational", "accepted_family_base": "act", "decision_evidence": "Noun derived from verb with documented suffix", "reviewer_notes": "", "override_inflection_flag": "false", "morphology_review_flags": "", "oewn_pos_status": "match", "reviewed_by": "tester", "reviewed_at": "2026-12-14T02:00:00Z"}])
            summary = validate_decisions(decisions, group)
            self.assertEqual(summary["error_count"], 0)

    def test_inflection_flag_requires_explicit_override_and_explanation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            row = {"family_base": "act", "candidate_word": "acted", "review_decision": "", "accepted_family_base": "", "decision_evidence": "", "reviewer_notes": "", "override_inflection_flag": "false", "morphology_review_flags": "possible_inflection", "oewn_pos_status": "match", "reviewed_by": "tester", "reviewed_at": "2026-12-14T02:00:00Z"}
            self.write_csv(group, [row])
            decisions = root / "decisions.csv"
            row.update({"review_decision": "accept_derivational", "accepted_family_base": "act", "decision_evidence": "Participle lexicalized as adjective"})
            self.write_csv(decisions, [row])
            summary = validate_decisions(decisions, group)
            self.assertGreater(summary["error_count"], 0)
            row["override_inflection_flag"] = "true"
            row["reviewer_notes"] = "Reviewed as lexicalized adjective, not tense inflection."
            self.write_csv(decisions, [row])
            summary = validate_decisions(decisions, group)
            self.assertEqual(summary["error_count"], 0)

    def test_pos_mismatch_requires_explanation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            row = {"family_base": "act", "candidate_word": "active", "review_decision": "", "accepted_family_base": "", "decision_evidence": "", "reviewer_notes": "", "override_inflection_flag": "false", "morphology_review_flags": "", "oewn_pos_status": "mismatch", "reviewed_by": "tester", "reviewed_at": "2026-12-14T02:00:00Z"}
            self.write_csv(group, [row])
            decisions = root / "decisions.csv"
            row.update({"review_decision": "accept_derivational", "accepted_family_base": "act", "decision_evidence": "Adjective formed from verb"})
            self.write_csv(decisions, [row])
            summary = validate_decisions(decisions, group)
            self.assertGreater(summary["error_count"], 0)

    def test_candidate_must_belong_to_the_selected_family(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            self.write_csv(group, [{"family_base": "act", "candidate_word": "action"}])
            decisions = root / "decisions.csv"
            self.write_csv(decisions, [{
                "family_base": "act", "candidate_word": "react",
                "review_decision": "accept_derivational", "accepted_family_base": "act",
                "decision_evidence": "Derivative relation", "reviewer_notes": "",
                "override_inflection_flag": "false", "morphology_review_flags": "",
                "oewn_pos_status": "match", "reviewed_by": "tester",
                "reviewed_at": "2026-12-14T02:00:00Z",
            }])
            summary = validate_decisions(decisions, group)
            self.assertGreater(summary["error_count"], 0)

    def test_multiword_candidate_cannot_be_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            self.write_csv(group, [{"family_base": "act", "candidate_word": "act of"}])
            decisions = root / "decisions.csv"
            self.write_csv(decisions, [{
                "family_base": "act", "candidate_word": "act of",
                "review_decision": "accept_derivational", "accepted_family_base": "act",
                "decision_evidence": "Claimed derivation", "reviewer_notes": "",
                "override_inflection_flag": "false", "morphology_review_flags": "",
                "oewn_pos_status": "match", "reviewed_by": "tester",
                "reviewed_at": "2026-12-14T02:00:00Z",
            }])
            summary = validate_decisions(decisions, group)
            self.assertGreater(summary["error_count"], 0)
            self.assertEqual(summary["decision_counts"], {})

    def test_duplicate_family_candidate_decisions_invalidate_every_occurrence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            group_row = {
                "family_base": "act", "candidate_word": "action",
                "review_decision": "", "accepted_family_base": "",
                "decision_evidence": "", "reviewer_notes": "",
                "override_inflection_flag": "false", "morphology_review_flags": "",
                "oewn_pos_status": "match", "reviewed_by": "tester",
                "reviewed_at": "2026-12-14T02:00:00Z",
            }
            self.write_csv(group, [group_row])
            decisions = root / "decisions.csv"
            decision_row = dict(
                group_row,
                review_decision="accept_derivational",
                accepted_family_base="act",
                decision_evidence="Documented derivation from the family base.",
            )
            self.write_csv(decisions, [decision_row, dict(decision_row)])
            summary = validate_decisions(decisions, group)
            self.assertEqual(summary["valid_rows"], 0)
            self.assertEqual(summary["decision_counts"], {})
            self.assertEqual(
                sum(e["error"] == "duplicate family/candidate row" for e in summary["errors"]),
                2,
            )

    def test_unknown_family_and_missing_decision_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "groups.csv"
            self.write_csv(group, [{"family_base": "act"}])
            decisions = root / "decisions.csv"
            self.write_csv(decisions, [{"family_base": "science", "candidate_word": "scientific", "review_decision": "", "accepted_family_base": "", "decision_evidence": "", "reviewer_notes": "", "override_inflection_flag": "false", "morphology_review_flags": "", "oewn_pos_status": ""}])
            summary = validate_decisions(decisions, group)
            self.assertGreater(summary["error_count"], 0)


if __name__ == "__main__":
    unittest.main()
