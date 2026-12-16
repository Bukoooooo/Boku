"""Synthetic-only tests for explicit production release authorization."""
import copy
import json
import unittest
from pathlib import Path

from research.datasets.validate_production_release_authorization import validate, REQUIRED_ROLES, strict_json_loads

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "schemas/production-release-authorization.schema.json").read_text())


def authorization():
    return {
        "authorization_id": "a" * 32,
        "package_id": "synthetic-package",
        "package_version": "v1",
        "package_sha256": "b" * 64,
        "inspection_report_sha256": "c" * 64,
        "target_environment": "production_web_application",
        "output_channel": "web_application",
        "distribution_model": "noncommercial",
        "commercial_use": "no",
        "jurisdiction": "US",
        "status": "authorized_for_production",
        "gate_results": {
            "assertion_review_complete": True,
            "rights_clearance_complete": True,
            "dependency_closure_complete": True,
            "owner_allowlist_complete": True,
            "source_notices_reviewed": True,
            "independent_privacy_review_complete": True,
            "candidate_inspection_passed": True,
            "release_branch_review_passed": True,
            "rollback_plan_approved": True,
        },
        "approvals": [
            {"reviewer_role": role, "status": "approved", "reviewer_ref": f"reviewer-{i}",
             "evidence_refs": [f"fixture:evidence-{i}"]}
            for i, role in enumerate(sorted(REQUIRED_ROLES), 1)
        ],
        "rollback_plan_ref": "fixture:rollback",
        "evidence_refs": ["fixture:release-evidence"],
        "decided_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-release-policy-v1",
    }


class ProductionReleaseAuthorizationTests(unittest.TestCase):
    def test_duplicate_json_keys_in_authorization_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"status":"not_authorized","status":"authorized_for_production"}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"approvals":[{"reviewer_role":"project_owner","reviewer_role":"qualified_rights_reviewer"}]}')

    def test_complete_authorization_record_validates(self):
        result = validate(authorization(), SCHEMA)
        self.assertEqual(result["valid_authorizations"], 1)
        self.assertTrue(result["production_authorized"])
        self.assertFalse(result["deployment_executed"])

    def test_missing_privacy_approval_fails(self):
        row = authorization()
        row["approvals"] = [item for item in row["approvals"]
                            if item["reviewer_role"] != "independent_privacy_reviewer"]
        result = validate(row, SCHEMA)
        self.assertEqual(result["error_categories"]["schema_validation"], 1)
        self.assertEqual(result["error_categories"]["required_independent_approvals_missing_or_rejected"], 1)

    def test_duplicate_approval_role_fails(self):
        row = authorization()
        row["approvals"].append(copy.deepcopy(row["approvals"][0]))
        row["approvals"][-1]["reviewer_ref"] = "another-reviewer"
        result = validate(row, SCHEMA)
        self.assertEqual(result["error_categories"]["duplicate_approval_role"], 1)

    def test_failed_gate_prevents_authorization(self):
        row = authorization()
        row["gate_results"]["independent_privacy_review_complete"] = False
        result = validate(row, SCHEMA)
        self.assertEqual(result["error_categories"]["schema_validation"], 1)
        self.assertFalse(result["production_authorized"])

    def test_target_environment_channel_mismatch_fails(self):
        row = authorization()
        row["target_environment"] = "production_mobile_application"
        result = validate(row, SCHEMA)
        self.assertEqual(result["error_categories"]["target_environment_channel_mismatch"], 1)

    def test_distribution_and_commercial_use_must_agree(self):
        row = authorization()
        row["commercial_use"] = "yes"
        result = validate(row, SCHEMA)
        self.assertEqual(result["error_categories"]["distribution_commercial_use_mismatch"], 1)


    def test_production_approval_roles_require_distinct_people(self):
        row = authorization()
        row["approvals"][1]["reviewer_ref"] = row["approvals"][0]["reviewer_ref"]
        result = validate(row, SCHEMA)
        self.assertEqual(result["error_categories"]["production_approval_reviewers_not_independent"], 1)

    def test_not_authorized_decision_never_authorizes(self):
        row = authorization()
        row["status"] = "not_authorized"
        row["gate_results"]["rights_clearance_complete"] = False
        row["approvals"][0]["status"] = "rejected"
        result = validate(row, SCHEMA)
        self.assertEqual(result["valid_authorizations"], 1)
        self.assertFalse(result["production_authorized"])


if __name__ == "__main__":
    unittest.main()
