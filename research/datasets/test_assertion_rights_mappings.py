"""Synthetic-only tests for private assertion-to-rights-decision mapping."""
import copy
import unittest
from pathlib import Path

from research.datasets.validate_dataset_assertions import sample as assertion_sample
from research.datasets.validate_assertion_rights_mappings import validate
from research.datasets.validate_rights_decisions import SCOPE_FIELDS

ROOT = Path(__file__).resolve().parents[2]
MAPPING_SCHEMA = __import__("json").loads((ROOT / "schemas/assertion-rights-mapping.schema.json").read_text())
ASSERTION_SCHEMA = __import__("json").loads((ROOT / "schemas/dataset-assertion.schema.json").read_text())
RIGHTS_SCHEMA = __import__("json").loads((ROOT / "schemas/rights-decision.schema.json").read_text())

SCOPE = {
    "dataset_id": "example-source",
    "dataset_version": "test-revision",
    "source_snapshot_sha256": "c" * 64,
    "source_partition": "synthetic-partition",
    "transformation_id": "synthetic-normalizer-v1",
    "output_channel": "web_application",
    "distribution_model": "noncommercial",
    "commercial_use": "no",
    "jurisdiction": "US",
}


def assertion():
    row = assertion_sample()
    row["assertion_id"] = "assertion:synthetic:0001"
    row["source"]["dataset_id"] = SCOPE["dataset_id"]
    row["source"]["dataset_version"] = SCOPE["dataset_version"]
    row["source"]["source_file"] = "fixture.tsv"
    row["source"]["source_record_locator"] = "row:1"
    row["source"]["source_record_hash"] = "a" * 64
    return row


def decision(status="cleared_for_scope"):
    return {
        "decision_id": "d" * 32,
        "scope": dict(SCOPE),
        "status": status,
        "reviewer_role": "qualified_rights_reviewer",
        "reviewer_ref": "synthetic-reviewer",
        "rationale": "Synthetic fixture only; not a real clearance.",
        "evidence_refs": ["fixture:evidence"],
        "conditions": [],
        "reviewed_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-rights-v1",
    }


def mapping(row=None, rights=None):
    row = row or assertion()
    rights = rights or decision()
    source = row["source"]
    return {
        "mapping_id": "e" * 32,
        "assertion_id": row["assertion_id"],
        "rights_decision_id": rights["decision_id"],
        "assertion_source_identity": {
            key: source[key] for key in (
                "dataset_id", "dataset_version", "source_file",
                "source_record_locator", "source_record_hash"
            )
        },
        "scope": dict(rights["scope"]),
    }


def run(rows=None, decisions=None, mappings=None):
    return validate(
        rows if rows is not None else [assertion()],
        decisions if decisions is not None else [decision()],
        mappings if mappings is not None else [mapping()],
        MAPPING_SCHEMA, ASSERTION_SCHEMA, RIGHTS_SCHEMA,
    )


class AssertionRightsMappingTests(unittest.TestCase):
    def test_valid_exact_mapping(self):
        summary = run()
        self.assertEqual(summary["valid_mappings"], 1)
        self.assertEqual(summary["error_count"], 0)

    def test_source_locator_or_hash_mismatch_fails(self):
        item = mapping()
        item["assertion_source_identity"]["source_record_hash"] = "f" * 64
        summary = run(mappings=[item])
        self.assertEqual(summary["error_categories"]["assertion_source_identity_mismatch"], 1)

    def test_scope_mismatch_fails(self):
        item = mapping()
        item["scope"]["source_partition"] = "different-partition"
        summary = run(mappings=[item])
        self.assertEqual(summary["error_categories"]["rights_scope_mismatch"], 1)

    def test_noncleared_decision_fails(self):
        rights = decision(status="needs_review")
        summary = run(decisions=[rights], mappings=[mapping(rights=rights)])
        self.assertEqual(summary["error_categories"]["rights_decision_not_cleared"], 1)

    def test_missing_assertion_fails(self):
        item = mapping()
        item["assertion_id"] = "assertion:missing:0001"
        summary = run(mappings=[item])
        self.assertEqual(summary["error_categories"]["assertion_not_found"], 1)

    def test_dataset_version_scope_mismatch_fails(self):
        item = assertion()
        item["source"]["dataset_version"] = "other-version"
        summary = run(rows=[item], mappings=[mapping(row=item)])
        self.assertEqual(summary["error_categories"]["assertion_dataset_scope_mismatch"], 1)

    def test_duplicate_assertion_mapping_fails(self):
        first = mapping()
        second = copy.deepcopy(first)
        second["mapping_id"] = "f" * 32
        summary = run(mappings=[first, second])
        self.assertEqual(summary["error_categories"]["assertion_has_multiple_rights_mappings"], 1)

    def test_unqualified_reviewer_fails(self):
        rights = decision()
        rights["reviewer_role"] = "project_owner"
        summary = run(decisions=[rights], mappings=[mapping(rights=rights)])
        self.assertEqual(summary["error_categories"]["rights_decision_reviewer_not_qualified"], 1)


if __name__ == "__main__":
    unittest.main()
