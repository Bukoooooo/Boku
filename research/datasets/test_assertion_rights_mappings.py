"""Synthetic-only tests for private assertion-to-human-and-rights decision mapping."""
import copy
import json
import unittest
from pathlib import Path

from research.datasets.validate_dataset_assertions import sample as assertion_sample
from research.datasets.source_snapshot_identity import TRANSFORMATION_ID
from research.datasets.validate_assertion_rights_mappings import record_digest, validate
from research.datasets.validate_rights_decisions import SCOPE_FIELDS

ROOT = Path(__file__).resolve().parents[2]
MAPPING_SCHEMA = json.loads((ROOT / "schemas/assertion-rights-mapping.schema.json").read_text())
ASSERTION_SCHEMA = json.loads((ROOT / "schemas/dataset-assertion.schema.json").read_text())
RIGHTS_SCHEMA = json.loads((ROOT / "schemas/rights-decision.schema.json").read_text())
HUMAN_SCHEMA = json.loads((ROOT / "schemas/human-review-decision.schema.json").read_text())

SCOPE = {
    "dataset_id": "example-source",
    "dataset_version": "test-revision",
    "source_snapshot_sha256": "c" * 64,
    "source_partition": "fixture.tsv",
    "transformation_id": TRANSFORMATION_ID,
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
    row["source"]["source_snapshot_sha256"] = SCOPE["source_snapshot_sha256"]
    row["source"]["transformation_id"] = TRANSFORMATION_ID
    return row


def decision(status="cleared_for_scope"):
    return {
        "decision_id": "d" * 32,
        "scope": dict(SCOPE),
        "status": status,
        "reviewer_role": "qualified_rights_reviewer",
        "reviewer_ref": "synthetic-rights-reviewer",
        "rationale": "Synthetic fixture only; not a real clearance.",
        "evidence_refs": ["fixture:rights-evidence"],
        "conditions": [],
        "reviewed_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-rights-v1",
    }


def human_decision(row=None, role="linguistic_reviewer", status="accepted"):
    row = row or assertion()
    source = row["source"]
    return {
        "dataset_id": source["dataset_id"],
        "dataset_version": source["dataset_version"],
        "source_file": source["source_file"],
        "source_record_locator": source["source_record_locator"],
        "source_record_hash": source["source_record_hash"],
        "source_snapshot_sha256": source["source_snapshot_sha256"],
        "transformation_id": source["transformation_id"],
        "status": status,
        "reason_code": "SYNTHETIC_OK",
        "reviewer_role": role,
        "reviewer_ref": f"synthetic-{role}",
        "rationale": "Synthetic fixture only; not a real linguistic or audience approval.",
        "evidence_ref": "fixture:human-evidence",
        "reviewed_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-human-review-v1",
    }


def mapping(row=None, rights=None, linguistic=None, audience=None):
    row = row or assertion()
    rights = rights or decision()
    linguistic = linguistic or human_decision(row, role="linguistic_reviewer")
    audience = audience or human_decision(row, role="audience_reviewer")
    source = row["source"]
    return {
        "mapping_id": "e" * 32,
        "assertion_id": row["assertion_id"],
        "rights_decision_id": rights["decision_id"],
        "linguistic_decision_sha256": record_digest(linguistic),
        "audience_decision_sha256": record_digest(audience),
        "assertion_source_identity": {
            key: source[key] for key in (
                "dataset_id", "dataset_version", "source_file",
                "source_record_locator", "source_record_hash", "source_snapshot_sha256", "transformation_id"
            )
        },
        "scope": dict(rights["scope"]),
    }


def run(rows=None, decisions=None, mappings=None, human_decisions=None, snapshot_digest_index=None, dataset_version_index=None):
    row = assertion()
    rights = decision()
    linguistic = human_decision(row, role="linguistic_reviewer")
    audience = human_decision(row, role="audience_reviewer")
    return validate(
        rows if rows is not None else [row],
        decisions if decisions is not None else [rights],
        mappings if mappings is not None else [mapping(row, rights, linguistic, audience)],
        human_decisions if human_decisions is not None else [linguistic, audience],
        MAPPING_SCHEMA, ASSERTION_SCHEMA, RIGHTS_SCHEMA, HUMAN_SCHEMA, snapshot_digest_index, dataset_version_index,
    )


class AssertionRightsMappingTests(unittest.TestCase):
    def test_valid_exact_mapping_requires_both_human_reviews(self):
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


    def test_rights_partition_must_match_assertion_source_file(self):
        row = assertion()
        rights = decision()
        rights["scope"]["source_partition"] = "different-partition.tsv"
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(
            rows=[row],
            decisions=[rights],
            mappings=[mapping(row, rights, ling, aud)],
            human_decisions=[ling, aud],
        )
        self.assertEqual(summary["error_categories"]["assertion_source_partition_scope_mismatch"], 1)




    def test_dataset_version_must_match_pinned_source_manifest(self):
        matching = run(dataset_version_index={"example-source": SCOPE["dataset_version"]})
        self.assertEqual(matching["valid_mappings"], 1)
        mismatched = run(dataset_version_index={"example-source": "other-version"})
        self.assertEqual(mismatched["error_categories"]["assertion_dataset_version_not_manifest_pinned"], 1)

    def test_snapshot_digest_must_match_pinned_source_manifest(self):
        matching = run(snapshot_digest_index={"example-source": "c" * 64})
        self.assertEqual(matching["valid_mappings"], 1)
        mismatched = run(snapshot_digest_index={"example-source": "d" * 64})
        self.assertEqual(mismatched["error_categories"]["assertion_source_snapshot_not_manifest_pinned"], 1)


    def test_rights_transformation_must_match_assertion_transform(self):
        row = assertion()
        rights = decision()
        rights["scope"]["transformation_id"] = "other-transform"
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(
            rows=[row],
            decisions=[rights],
            mappings=[mapping(row, rights, ling, aud)],
            human_decisions=[ling, aud],
        )
        self.assertEqual(summary["error_categories"]["rights_decision_invalid"], 1)

    def test_rights_snapshot_must_match_assertion_snapshot_descriptor(self):
        row = assertion()
        rights = decision()
        rights["scope"]["source_snapshot_sha256"] = "f" * 64
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(
            rows=[row],
            decisions=[rights],
            mappings=[mapping(row, rights, ling, aud)],
            human_decisions=[ling, aud],
        )
        self.assertEqual(summary["error_categories"]["assertion_source_snapshot_scope_mismatch"], 1)

    def test_noncleared_rights_decision_fails(self):
        rights = decision(status="needs_review")
        row = assertion()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(decisions=[rights], mappings=[mapping(row, rights, ling, aud)],
                      human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["rights_decision_not_cleared"], 1)

    def test_missing_assertion_fails(self):
        item = mapping()
        item["assertion_id"] = "assertion:missing:0001"
        summary = run(mappings=[item])
        self.assertEqual(summary["error_categories"]["assertion_not_found"], 1)

    def test_dataset_version_scope_mismatch_fails(self):
        row = assertion()
        row["source"]["dataset_version"] = "other-version"
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(rows=[row], mappings=[mapping(row, decision(), ling, aud)],
                      human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["assertion_dataset_scope_mismatch"], 1)

    def test_duplicate_assertion_mapping_fails(self):
        first = mapping()
        second = copy.deepcopy(first)
        second["mapping_id"] = "f" * 32
        summary = run(mappings=[first, second])
        self.assertEqual(summary["error_categories"]["assertion_has_multiple_rights_mappings"], 2)

    def test_duplicate_assertion_ids_invalidate_every_record(self):
        row = assertion()
        duplicate = copy.deepcopy(row)
        summary = run(rows=[row, duplicate])
        self.assertEqual(summary["valid_assertions_indexed"], 0)
        self.assertEqual(summary["error_categories"]["duplicate_assertion_id"], 2)
        self.assertEqual(summary["valid_mappings"], 0)

    def test_duplicate_rights_decision_ids_invalidate_every_record(self):
        first = decision()
        second = copy.deepcopy(first)
        second["rationale"] = "Conflicting second synthetic rights decision."
        summary = run(decisions=[first, second])
        self.assertEqual(summary["valid_rights_decisions_indexed"], 0)
        self.assertEqual(summary["error_categories"]["duplicate_rights_decision_id"], 2)
        self.assertEqual(summary["valid_mappings"], 0)

    def test_duplicate_mapping_ids_invalidate_every_mapping(self):
        first = mapping()
        second = copy.deepcopy(first)
        summary = run(mappings=[first, second])
        self.assertEqual(summary["valid_mappings"], 0)
        self.assertEqual(summary["error_categories"]["duplicate_mapping_id"], 2)

    def test_unqualified_rights_reviewer_fails(self):
        rights = decision()
        rights["reviewer_role"] = "project_owner"
        row = assertion()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(decisions=[rights], mappings=[mapping(row, rights, ling, aud)],
                      human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["rights_decision_reviewer_not_qualified"], 1)

    def test_missing_linguistic_decision_fails(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        item = mapping(row, rights, ling, aud)
        summary = run(mappings=[item], human_decisions=[aud])
        self.assertEqual(summary["error_categories"]["linguistic_decision_not_found"], 1)

    def test_linguistic_decision_must_be_accepted(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer", status="needs_more_evidence")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["linguistic_decision_not_accepted"], 1)

    def test_linguistic_decision_requires_linguistic_or_editorial_role(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="source_maintainer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["linguistic_reviewer_role_invalid"], 1)

    def test_missing_audience_decision_fails(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling])
        self.assertEqual(summary["error_categories"]["audience_decision_not_found"], 1)

    def test_audience_decision_must_be_accepted(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer", status="rejected")
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["audience_decision_not_accepted"], 1)

    def test_audience_decision_requires_audience_reviewer_role(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="editorial_reviewer")
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["audience_reviewer_role_invalid"], 1)


    def test_linguistic_and_audience_reviews_require_distinct_reviewers(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        aud["reviewer_ref"] = ling["reviewer_ref"]
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["linguistic_and_audience_reviewers_not_independent"], 1)


    def test_conflicting_same_role_human_decisions_are_rejected(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        conflicting = copy.deepcopy(ling)
        conflicting["rationale"] = "Conflicting second decision for the same row and role."
        aud = human_decision(row, role="audience_reviewer")
        summary = run(
            mappings=[mapping(row, rights, ling, aud)],
            human_decisions=[ling, conflicting, aud],
        )
        self.assertEqual(summary["error_categories"]["human_ledger_duplicate_decision_identity"], 2)

    def test_human_decision_must_match_exact_source_row(self):
        row = assertion()
        rights = decision()
        ling = human_decision(row, role="linguistic_reviewer")
        aud = human_decision(row, role="audience_reviewer")
        aud["source_record_hash"] = "f" * 64
        summary = run(mappings=[mapping(row, rights, ling, aud)], human_decisions=[ling, aud])
        self.assertEqual(summary["error_categories"]["audience_decision_source_mismatch"], 1)


if __name__ == "__main__":
    unittest.main()
