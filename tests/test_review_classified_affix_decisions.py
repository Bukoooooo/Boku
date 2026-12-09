import unittest

from scripts.review_classified_affix_decisions import validate_and_compile


def make_queue():
    return {"stats": {"selected_edge_records": 1}, "edges": [{
        "edge_id": "edge1", "affix_id": "suffix:ness",
        "source": {"lemma": "kind", "pos": "adjective"},
        "target": {"lemma": "kindness", "pos": "noun"},
        "source_rows": [44],
    }]}


class ClassifiedAffixDecisionTests(unittest.TestCase):
    def test_missing_ledger_entry_defaults_to_pending(self):
        result = validate_and_compile(make_queue(), {"entries": []})
        self.assertEqual(result["stats"]["edge_records"], 1)
        self.assertEqual(result["stats"]["preliminary_assessments"], {"pending": 1})
        self.assertEqual(result["stats"]["human_decisions"], {"pending": 1})
        self.assertEqual(result["stats"]["edge_approved_count"], 0)
        self.assertFalse(result["production_approved"])

    def test_stale_ids_and_identity_mismatches_fail(self):
        with self.assertRaisesRegex(ValueError, "stale edge IDs"):
            validate_and_compile(make_queue(), {"entries": [{"edge_id": "stale"}]})
        with self.assertRaisesRegex(ValueError, "Identity/provenance mismatch"):
            validate_and_compile(make_queue(), {"entries": [{
                "edge_id": "edge1", "source": "wrong"
            }]})

    def test_approval_requires_explicit_human_decision(self):
        with self.assertRaisesRegex(ValueError, "explicit approve decision"):
            validate_and_compile(make_queue(), {"entries": [{
                "edge_id": "edge1", "edge_approved": True,
                "human_decision": "pending",
            }]})
        approved = validate_and_compile(make_queue(), {"entries": [{
            "edge_id": "edge1", "preliminary_assessment": "likely_valid_derivational_formation",
            "human_decision": "approve_as_direct_derivation",
            "human_review_status": "completed", "human_reviewer": "reviewer",
            "human_review_date": "2026-12-09", "human_notes": "Reviewed.",
            "edge_approved": True, "production_approved": False,
        }]})
        self.assertEqual(approved["stats"]["edge_approved_count"], 1)
        self.assertFalse(approved["production_approved"])

    def test_invalid_preliminary_and_production_approval_fail(self):
        with self.assertRaisesRegex(ValueError, "Invalid preliminary"):
            validate_and_compile(make_queue(), {"entries": [{
                "edge_id": "edge1", "preliminary_assessment": "approve",
            }]})
        with self.assertRaisesRegex(ValueError, "never approve production"):
            validate_and_compile(make_queue(), {"entries": [{
                "edge_id": "edge1", "production_approved": True,
            }]})


if __name__ == "__main__":
    unittest.main()
