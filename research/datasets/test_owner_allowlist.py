"""Synthetic-only tests for the explicit owner allowlist resolver."""
import copy
import json
import unittest
from pathlib import Path

from research.datasets.resolve_owner_allowlist import assertion_digest, resolve
from research.datasets.test_assertion_rights_mappings import assertion, decision, mapping, human_decision
from research.datasets.test_rights_dependency_closure import attestation

ROOT = Path(__file__).resolve().parents[2]
ASSERTION_SCHEMA = json.loads((ROOT / "schemas/dataset-assertion.schema.json").read_text())
RIGHTS_SCHEMA = json.loads((ROOT / "schemas/rights-decision.schema.json").read_text())
MAPPING_SCHEMA = json.loads((ROOT / "schemas/assertion-rights-mapping.schema.json").read_text())
ATTESTATION_SCHEMA = json.loads((ROOT / "schemas/lineage-dependency-attestation.schema.json").read_text())
OWNER_SCHEMA = json.loads((ROOT / "schemas/owner-allowlist-decision.schema.json").read_text())
HUMAN_SCHEMA = json.loads((ROOT / "schemas/human-review-decision.schema.json").read_text())
LINEAGE_REQUIREMENTS = {
    "requirements": [],
    "sources": [{
        "dataset_id": "example-source",
        "requirement_ids": [],
        "no_dependencies_declared_in_registers": True,
        "human_no_dependency_confirmation_still_required": True,
    }],
    "requirements_are_clearance": False,
    "production_authorized": False,
}


def owner_decision(row, status="approved_for_candidate_package"):
    return {
        "approval_id": "f" * 32,
        "assertion_id": row["assertion_id"],
        "assertion_content_sha256": assertion_digest(row),
        "status": status,
        "package_scope": {
            "package_id": "boku-candidate-fixture",
            "package_version": "fixture-v1",
            "output_channel": "web_application",
            "distribution_model": "noncommercial",
            "commercial_use": "no",
            "jurisdiction": "US",
        },
        "reviewer_role": "project_owner",
        "reviewer_ref": "synthetic-owner",
        "rationale": "Synthetic fixture only; not a real owner approval.",
        "evidence_refs": ["fixture:owner-decision"],
        "decided_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-owner-policy-v1",
    }


def run(row=None, rights=None, mappings=None, attestations=None, owners=None, human_decisions=None):
    row = row or assertion()
    rights = rights or decision()
    linguistic = human_decision(row, role="linguistic_reviewer")
    audience = human_decision(row, role="audience_reviewer")
    return resolve(
        [row], [rights],
        mappings if mappings is not None else [mapping(row=row, rights=rights, linguistic=linguistic, audience=audience)],
        attestations if attestations is not None else [attestation(rights["scope"])],
        owners if owners is not None else [owner_decision(row)],
        human_decisions if human_decisions is not None else [linguistic, audience],
        LINEAGE_REQUIREMENTS,
        ASSERTION_SCHEMA, RIGHTS_SCHEMA, MAPPING_SCHEMA, ATTESTATION_SCHEMA, OWNER_SCHEMA, HUMAN_SCHEMA,
    )


class OwnerAllowlistTests(unittest.TestCase):
    def test_valid_owner_approval_passes_all_gates(self):
        summary = run()
        self.assertEqual(summary["eligible_owner_approvals"], 1)
        self.assertEqual(summary["global_gate_error_count"], 0)
        self.assertFalse(summary["production_authorized"])

    def test_rejected_owner_decision_is_not_allowlisted(self):
        row = assertion()
        summary = run(row=row, owners=[owner_decision(row, status="rejected")])
        self.assertEqual(summary["eligible_owner_approvals"], 0)
        self.assertEqual(summary["owner_decision_status_counts"]["rejected"], 1)

    def test_assertion_revision_change_invalidates_owner_decision(self):
        row = assertion()
        owner = owner_decision(row)
        row["evidence"]["source_fields"]["added_after_review"] = "changed"
        summary = run(row=row, owners=[owner])
        self.assertEqual(summary["error_categories"]["owner_decision_assertion_revision_mismatch"], 1)
        self.assertEqual(summary["eligible_owner_approvals"], 0)

    def test_package_distribution_mismatch_blocks_approval(self):
        row = assertion()
        owner = owner_decision(row)
        owner["package_scope"]["commercial_use"] = "yes"
        summary = run(row=row, owners=[owner])
        self.assertEqual(summary["error_categories"]["owner_package_scope_mismatch"], 1)

    def test_missing_rights_mapping_blocks_approval(self):
        row = assertion()
        summary = run(row=row, mappings=[])
        self.assertEqual(summary["eligible_owner_approvals"], 0)
        self.assertGreater(summary["global_gate_error_count"], 0)

    def test_missing_lineage_attestation_blocks_approval(self):
        row = assertion()
        rights = decision()
        summary = run(row=row, rights=rights, attestations=[])
        self.assertEqual(summary["eligible_owner_approvals"], 0)
        self.assertGreater(summary["global_gate_error_count"], 0)

    def test_non_owner_reviewer_is_invalid(self):
        row = assertion()
        owner = owner_decision(row)
        owner["reviewer_role"] = "technical_reviewer"
        summary = run(row=row, owners=[owner])
        self.assertEqual(summary["error_categories"]["owner_decision_invalid"], 1)

    def test_multiple_owner_decisions_for_one_assertion_fail(self):
        row = assertion()
        first = owner_decision(row)
        second = copy.deepcopy(first)
        second["approval_id"] = "e" * 32
        summary = run(row=row, owners=[first, second])
        self.assertEqual(summary["error_categories"]["multiple_owner_decisions_for_assertion"], 1)
        self.assertEqual(summary["eligible_owner_approvals"], 0)


if __name__ == "__main__":
    unittest.main()
