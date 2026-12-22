import unittest

from research.datasets.validate_word_relationship_index import validate_index


SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "additionalProperties": False,
    "required": ["schema_version", "artifact_status", "production_authorized", "relationships"],
    "properties": {
        "schema_version": {"const": "1.0.0"},
        "artifact_status": {"const": "staging_only"},
        "production_authorized": {"const": False},
        "relationships": {"type": "array", "items": {"type": "object"}}
    }
}


class WordRelationshipIndexTests(unittest.TestCase):
    def test_empty_staging_index_is_valid(self):
        index = {
            "schema_version": "1.0.0",
            "artifact_status": "staging_only",
            "production_authorized": False,
            "relationships": []
        }
        self.assertEqual(validate_index(index, SCHEMA), [])

    def test_production_authorization_cannot_be_enabled_in_staging_index(self):
        index = {
            "schema_version": "1.0.0",
            "artifact_status": "staging_only",
            "production_authorized": True,
            "relationships": []
        }
        self.assertTrue(validate_index(index, SCHEMA))

    def test_wrong_artifact_status_is_rejected(self):
        index = {
            "schema_version": "1.0.0",
            "artifact_status": "production",
            "production_authorized": False,
            "relationships": []
        }
        self.assertTrue(validate_index(index, SCHEMA))


if __name__ == "__main__":
    unittest.main()
