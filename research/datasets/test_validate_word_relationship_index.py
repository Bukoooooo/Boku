import json
import unittest
from pathlib import Path

from research.datasets.validate_word_relationship_index import validate_index


ROOT = Path(__file__).resolve().parents[2]
SCHEMA = json.loads((ROOT / "schemas/word-relationship-index.schema.json").read_text(encoding="utf-8"))


def valid_relationship():
    return {
        "relationship_id": "a" * 64,
        "kind": "derivation",
        "subject": {"form": "create", "language": "en", "part_of_speech": ["verb"]},
        "object": {"form": "creation", "language": "en", "part_of_speech": ["noun"]},
        "relation": {"label": "derived_form", "direction": "subject_to_object", "morphological_process": "suffixation", "affix": "ion"},
        "editorial_review": {
            "status": "accepted", "decision_id": "f" * 32, "reviewer_ref": "reviewer-1",
            "reviewed_at": "2026-12-22T00:00:00Z",
            "rationale": "Fixture only.", "evidence_ref": ["fixture:evidence"]
        },
        "rights_review": {"decisions": [{"status": "cleared_for_this_distribution", "decision_id": "c" * 32, "dataset_id": "fixture", "dataset_version": "v1", "source_snapshot_sha256": "e" * 64, "source_partition": "fixture-partition", "transformation_id": "boku-dataset-assertion-normalization-v1", "output_channel": "web_application", "distribution_model": "noncommercial", "commercial_use": "no", "jurisdiction": "test"}]},
        "provenance": [{
            "dataset_id": "fixture", "dataset_version": "v1",
            "source_file": "fixture.tsv", "source_record_locator": "row:1", "source_partition": "fixture-partition",
            "source_record_hash": "d" * 64, "source_snapshot_sha256": "e" * 64,
            "transformation_id": "boku-dataset-assertion-normalization-v1",
            "licence_id": "CC0-1.0", "attribution_id": "Fixture source",
            "lineage_group": "fixture-lineage"
        }]
    }


def index_with(*relationships):
    return {
        "schema_version": "1.0.0",
        "artifact_status": "staging_only",
        "production_authorized": False,
        "relationships": list(relationships)
    }


class WordRelationshipIndexTests(unittest.TestCase):
    def test_empty_staging_index_is_valid(self):
        self.assertEqual(validate_index(index_with(), SCHEMA), [])

    def test_fully_reviewed_relationship_is_valid(self):
        self.assertEqual(validate_index(index_with(valid_relationship()), SCHEMA), [])

    def test_production_authorization_cannot_be_enabled_in_staging_index(self):
        index = index_with()
        index["production_authorized"] = True
        self.assertTrue(validate_index(index, SCHEMA))

    def test_wrong_artifact_status_is_rejected(self):
        index = index_with()
        index["artifact_status"] = "production"
        self.assertTrue(validate_index(index, SCHEMA))

    def test_unreviewed_relationship_is_rejected(self):
        row = valid_relationship()
        row["editorial_review"]["status"] = "candidate"
        self.assertTrue(validate_index(index_with(row), SCHEMA))

    def test_unresolved_rights_are_rejected(self):
        row = valid_relationship()
        row["rights_review"]["status"] = "pending"
        self.assertTrue(validate_index(index_with(row), SCHEMA))


    def test_rights_decision_must_match_exact_source_scope(self):
        row = valid_relationship()
        row["rights_review"]["decisions"][0]["source_partition"] = "different-partition"
        self.assertTrue(validate_index(index_with(row), SCHEMA))

    def test_every_contributing_source_requires_its_own_scope_clearance(self):
        row = valid_relationship()
        extra = dict(row["provenance"][0])
        extra["dataset_id"] = "second-source"
        row["provenance"].append(extra)
        self.assertTrue(validate_index(index_with(row), SCHEMA))

    def test_nonsemantic_self_relationship_is_rejected(self):
        row = valid_relationship()
        row["object"]["form"] = "create"
        self.assertTrue(validate_index(index_with(row), SCHEMA))

    def test_duplicate_typed_relationship_is_rejected(self):
        first = valid_relationship()
        second = valid_relationship()
        second["relationship_id"] = "b" * 64
        self.assertTrue(validate_index(index_with(first, second), SCHEMA))


if __name__ == "__main__":
    unittest.main()
