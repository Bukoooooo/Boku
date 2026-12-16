from research.datasets.source_snapshot_identity import TRANSFORMATION_ID
"""Synthetic tests using the repository's actual rights-decision schema."""
import json
import unittest
from pathlib import Path

from research.datasets.validate_rights_decisions import SCOPE_FIELDS, load_json, validate

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = load_json(ROOT / "schemas" / "rights-decision.schema.json")
SCOPE = {
    "dataset_id": "synthetic-fixture",
    "dataset_version": "v1",
    "source_snapshot_sha256": "a" * 64,
    "source_partition": "synthetic-partition",
    "transformation_id": TRANSFORMATION_ID,
    "output_channel": "web_application",
    "distribution_model": "noncommercial",
    "commercial_use": "no",
    "jurisdiction": "US",
}


def decision(**changes):
    row = {
        "decision_id": "b" * 32,
        "scope": dict(SCOPE),
        "status": "cleared_for_scope",
        "reviewer_role": "qualified_rights_reviewer",
        "reviewer_ref": "synthetic-reviewer",
        "rationale": "Synthetic fixture only; not a real clearance.",
        "evidence_refs": ["fixture:evidence"],
        "conditions": [],
        "reviewed_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-rights-v1",
    }
    row.update(changes)
    return row


class RightsDecisionTests(unittest.TestCase):
    def test_actual_repository_schema_is_loaded(self):
        self.assertEqual(SCHEMA["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(set(SCHEMA["properties"]["scope"]["required"]), set(SCOPE_FIELDS))

    def test_valid_exact_scope_clearance(self):
        summary, errors = validate([decision()], SCHEMA, SCOPE)
        self.assertEqual(summary["valid_decisions"], 1)
        self.assertFalse(errors)

    def test_scope_mismatch_fails_closed(self):
        row = decision()
        row["scope"]["source_partition"] = "other"
        _, errors = validate([row], SCHEMA, SCOPE)
        self.assertEqual(errors[0]["category"], "exact_scope_mismatch")

    def test_clearance_requires_qualified_reviewer(self):
        row = decision(reviewer_role="project_owner")
        _, errors = validate([row], SCHEMA, SCOPE)
        self.assertEqual(errors[0]["category"], "clearance_requires_qualified_rights_reviewer")

    def test_undecided_distribution_cannot_be_cleared(self):
        scope = dict(SCOPE, distribution_model="undecided")
        _, errors = validate([decision(scope=scope)], SCHEMA, scope)
        self.assertEqual(errors[0]["category"], "cannot_clear_undecided_distribution_model")

    def test_unknown_commercial_use_cannot_be_cleared(self):
        scope = dict(SCOPE, commercial_use="unknown")
        _, errors = validate([decision(scope=scope)], SCHEMA, scope)
        self.assertEqual(errors[0]["category"], "cannot_clear_unknown_commercial_use")

    def test_conditional_requires_conditions(self):
        _, errors = validate([decision(status="conditional")], SCHEMA, SCOPE)
        self.assertEqual(errors[0]["category"], "conditional_decision_requires_conditions")

    def test_duplicate_decision_ids_fail(self):
        _, errors = validate([decision(), decision()], SCHEMA, SCOPE)
        self.assertEqual(errors[0]["category"], "duplicate_decision_id")

    def test_duplicate_decision_ids_invalidate_every_occurrence(self):
        first = decision()
        second = decision(status="conditional", conditions=["additional review required"])
        summary, errors = validate([first, second], SCHEMA, SCOPE)
        self.assertEqual(summary["valid_decisions"], 0)
        self.assertEqual(summary["status_counts"], {})
        self.assertEqual(sum(e["category"] == "duplicate_decision_id" for e in errors), 2)

    def test_invalid_duplicate_still_invalidates_first_valid_clearance(self):
        first = decision()
        second = decision(reviewer_role="unqualified_reviewer")
        summary, errors = validate([first, second], SCHEMA, SCOPE)
        self.assertEqual(summary["valid_decisions"], 0)
        self.assertEqual(summary["status_counts"], {})
        self.assertTrue(any(e["category"] == "duplicate_decision_id" for e in errors))
        self.assertTrue(any(e["category"] == "schema_validation" for e in errors))

    def test_scope_must_be_exactly_nine_fields(self):
        self.assertEqual(len(SCOPE_FIELDS), 9)
        extra_scope = dict(SCOPE, extra="not-allowed")
        _, errors = validate([decision(scope=extra_scope)], SCHEMA, None)
        self.assertTrue(any(e["category"] == "schema_validation" for e in errors))


if __name__ == "__main__":
    unittest.main()
