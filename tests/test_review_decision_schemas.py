import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
PROVENANCE = {
    "branch": "research/word-family-expansion-2026-12-09",
    "commit_sha": "a" * 40,
    "workflow_run_id": 123456,
    "artifact_id": 654321,
    "artifact_filename": "research-artifact.zip",
    "artifact_sha256": "b" * 64,
    "dataset_name": "MorphyNet",
    "dataset_version": "pinned-test-fixture",
    "dataset_sha256": "c" * 64,
    "license": "CC BY-SA 3.0",
}
EVIDENCE = [{
    "source": "Test lexical source",
    "version": "fixture-1",
    "entry_or_sense_id": "lemma.n.01",
    "url": "https://example.org/lemma",
    "evidence_note": "Fixture evidence only.",
}]


def load_schema(filename):
    return json.loads((ROOT / "schemas" / filename).read_text(encoding="utf-8"))


def edge_record():
    return {
        "schema_version": "1.0.0",
        "decision_id": "decision-edge-1",
        "candidate_type": "directed_edge",
        "edge_id": "edge:" + "d" * 20,
        "provenance": dict(PROVENANCE),
        "source_node_id": "node:walk",
        "target_node_id": "node:walker",
        "source_lemma": "walk",
        "target_lemma": "walker",
        "source_pos": "verb",
        "target_pos": "noun",
        "source_rows": [44, 45],
        "immediate_base_status": "direct",
        "morphology_status": "derivation",
        "semantic_status": "meaning_preserved_or_predictable",
        "lexical_evidence_refs": list(EVIDENCE),
        "decision": "accept",
        "display_default": False,
        "learner_facing_review_status": "pending",
        "production_approved": False,
        "rationale": "Fixture only: direct derivational relationship.",
        "reviewer": "test-reviewer",
        "reviewed_at": "2026-12-11T12:00:00Z",
    }


def membership_record():
    return {
        "schema_version": "1.0.0",
        "decision_id": "decision-membership-1",
        "candidate_type": "family_membership",
        "family_id": "family:walk",
        "anchor_node_ids": ["node:walk"],
        "node_id": "node:walker",
        "lemma": "walker",
        "pos": "noun",
        "membership_basis": "shared_etymological_base",
        "accepted_edge_ids": ["edge:" + "d" * 20],
        "etymological_evidence_refs": list(EVIDENCE),
        "boundary_rationale": "Fixture only: lexical family membership.",
        "exclusions_considered": ["walked as inflection-only"],
        "provenance": dict(PROVENANCE),
        "decision": "accept",
        "display_default": False,
        "learner_facing_review_status": "pending",
        "production_approved": False,
        "reviewer": "test-reviewer",
        "reviewed_at": "2026-12-11T12:00:00Z",
    }


class ReviewDecisionSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.edge_schema = load_schema("edge-review-decision.schema.json")
        cls.membership_schema = load_schema("family-membership-review-decision.schema.json")
        for schema in (cls.edge_schema, cls.membership_schema):
            Draft202012Validator.check_schema(schema)

    def errors(self, schema, record):
        return list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(record))

    def test_valid_research_accept_records_pass(self):
        self.assertEqual(self.errors(self.edge_schema, edge_record()), [])
        self.assertEqual(self.errors(self.membership_schema, membership_record()), [])

    def test_edge_acceptance_rejects_inflection_and_missing_evidence(self):
        record = edge_record()
        record["morphology_status"] = "inflection"
        self.assertTrue(self.errors(self.edge_schema, record))
        record = edge_record()
        record["lexical_evidence_refs"] = []
        self.assertTrue(self.errors(self.edge_schema, record))

    def test_edge_cannot_be_displayed_without_separate_learner_approval(self):
        record = edge_record()
        record["display_default"] = True
        self.assertTrue(self.errors(self.edge_schema, record))
        record["learner_facing_review_status"] = "approved"
        self.assertTrue(self.errors(self.edge_schema, record))
        record["learner_facing_reviewer"] = "independent-reviewer"
        record["learner_facing_reviewed_at"] = "2026-12-11T13:00:00Z"
        self.assertEqual(self.errors(self.edge_schema, record), [])

    def test_shared_root_membership_requires_etymological_evidence(self):
        record = membership_record()
        record["etymological_evidence_refs"] = []
        self.assertTrue(self.errors(self.membership_schema, record))

    def test_membership_cannot_be_displayed_without_separate_learner_approval(self):
        record = membership_record()
        record["display_default"] = True
        self.assertTrue(self.errors(self.membership_schema, record))
        record["learner_facing_review_status"] = "approved"
        self.assertTrue(self.errors(self.membership_schema, record))
        record["learner_facing_reviewer"] = "independent-reviewer"
        record["learner_facing_reviewed_at"] = "2026-12-11T13:00:00Z"
        self.assertEqual(self.errors(self.membership_schema, record), [])


    def test_derivational_membership_requires_an_accepted_edge_reference(self):
        record = membership_record()
        record["membership_basis"] = "derivational_network"
        record["accepted_edge_ids"] = []
        record["etymological_evidence_refs"] = []
        self.assertTrue(self.errors(self.membership_schema, record))
        record["accepted_edge_ids"] = ["edge:" + "d" * 20]
        self.assertEqual(self.errors(self.membership_schema, record), [])


    def test_mixed_membership_requires_both_edge_and_etymological_evidence(self):
        record = membership_record()
        record["membership_basis"] = "mixed"
        record["accepted_edge_ids"] = []
        self.assertTrue(self.errors(self.membership_schema, record))
        record["accepted_edge_ids"] = ["edge:" + "d" * 20]
        record["etymological_evidence_refs"] = []
        self.assertTrue(self.errors(self.membership_schema, record))
        record["etymological_evidence_refs"] = list(EVIDENCE)
        self.assertEqual(self.errors(self.membership_schema, record), [])

    def test_shared_root_only_cannot_be_accepted_as_directed_edge(self):
        record = edge_record()
        record["immediate_base_status"] = "shared_root_only"
        self.assertTrue(self.errors(self.edge_schema, record))

    def test_learner_facing_rejection_requires_its_own_review_record(self):
        record = edge_record()
        record["decision"] = "reject"
        record["learner_facing_review_status"] = "rejected"
        self.assertTrue(self.errors(self.edge_schema, record))
        record["learner_facing_reviewer"] = "independent-reviewer"
        record["learner_facing_reviewed_at"] = "2026-12-11T13:00:00Z"
        self.assertEqual(self.errors(self.edge_schema, record), [])

    def test_research_schemas_never_allow_production_approval(self):
        for schema, record in (
            (self.edge_schema, edge_record()),
            (self.membership_schema, membership_record()),
        ):
            record["production_approved"] = True
            self.assertTrue(self.errors(schema, record))


if __name__ == "__main__":
    unittest.main()
