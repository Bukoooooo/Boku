import copy
import unittest
from datetime import datetime, timezone

from research.datasets.validate_private_review_decisions import validate_decisions


SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "additionalProperties": False,
    "required": [
        "dataset_id", "dataset_version", "source_file", "source_record_locator",
        "source_record_hash", "status", "reason_code", "reviewer_role",
        "rationale", "evidence_ref", "reviewed_at_utc", "policy_version"
    ],
    "properties": {
        "dataset_id": {"type": "string", "minLength": 1},
        "dataset_version": {"type": "string", "minLength": 1},
        "source_file": {"type": "string", "minLength": 1},
        "source_record_locator": {"type": "string", "minLength": 1},
        "source_record_hash": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
        "status": {"enum": ["accepted", "rejected", "needs_more_evidence", "not_applicable"]},
        "reason_code": {"type": "string", "pattern": "^[A-Z0-9][A-Z0-9_.-]{1,63}$"},
        "reviewer_role": {"enum": ["project_owner", "linguistic_reviewer", "editorial_reviewer", "rights_reviewer", "audience_reviewer", "technical_reviewer", "source_maintainer", "other"]},
        "rationale": {"type": "string", "minLength": 1},
        "evidence_ref": {"type": "string", "minLength": 1},
        "reviewed_at_utc": {"type": "string", "format": "date-time"},
        "policy_version": {"type": "string", "minLength": 1},
        "batch_id": {"type": "string"}
    }
}


def valid_record():
    return {
        "dataset_id": "linguabase",
        "dataset_version": "pinned-revision",
        "source_file": "semantic/associations.parquet",
        "source_record_locator": "row:123",
        "source_record_hash": "a" * 64,
        "status": "needs_more_evidence",
        "reason_code": "DUPLICATE_KEY",
        "reviewer_role": "linguistic_reviewer",
        "rationale": "Source inventory conflict prevents a reliable decision.",
        "evidence_ref": "private-review-notes:batch-01:item-01",
        "reviewed_at_utc": datetime.now(timezone.utc).isoformat(),
        "policy_version": "1.0"
    }


class PrivateReviewDecisionTests(unittest.TestCase):
    def test_valid_record_emits_aggregate_counts_only(self):
        record = valid_record()
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(summary["valid_unique_decisions"], 1)
        self.assertEqual(summary["status_counts"], {"needs_more_evidence": 1})
        serialized = repr(summary)
        self.assertNotIn(record["source_record_locator"], serialized)
        self.assertNotIn(record["source_record_hash"], serialized)
        self.assertNotIn(record["rationale"], serialized)
        self.assertFalse(summary["source_record_locators_exported"])
        self.assertFalse(summary["source_record_hashes_exported"])

    def test_extra_raw_payload_field_is_rejected(self):
        record = valid_record()
        record["word"] = "private lexical form"
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(any(e["category"] == "schema_validation" for e in errors))
        self.assertNotIn("private lexical form", repr(errors))

    def test_invalid_hash_is_rejected(self):
        record = valid_record()
        record["source_record_hash"] = "not-a-sha256"
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(errors)

    def test_duplicate_decision_identity_is_rejected(self):
        first = valid_record()
        second = copy.deepcopy(first)
        summary, errors = validate_decisions([first, second], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 1)
        self.assertEqual(summary["duplicate_decision_identities"], 1)
        self.assertEqual(errors[-1]["category"], "duplicate_decision_identity")

    def test_all_supported_dispositions_are_counted(self):
        records = []
        for index, status in enumerate(["accepted", "rejected", "needs_more_evidence", "not_applicable"]):
            record = valid_record()
            record["source_record_locator"] = f"row:{index}"
            record["status"] = status
            records.append(record)
        summary, errors = validate_decisions(records, SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(sum(summary["status_counts"].values()), 4)
        self.assertEqual(set(summary["status_counts"]), {"accepted", "rejected", "needs_more_evidence", "not_applicable"})


if __name__ == "__main__":
    unittest.main()
