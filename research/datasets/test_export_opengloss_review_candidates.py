import unittest

from research.datasets.export_opengloss_review_candidates import classify_overlap, priority


class CandidateExportTests(unittest.TestCase):
    def test_overlap_bands(self):
        self.assertEqual(classify_overlap(0.25), "higher_token_overlap_triage")
        self.assertEqual(classify_overlap(0.10), "moderate_token_overlap_triage")
        self.assertEqual(classify_overlap(0.09), "weak_or_no_token_overlap")

    def test_exact_family_evidence_has_highest_priority(self):
        record = {
            "relationship_evidence": [{
                "relationship": "curated_family_derivation_candidate",
                "evidence": "exact_direction_and_endpoint_pos",
            }],
            "oewn_exact_pos": True,
            "best_definition_gloss_overlap": 0.8,
            "word": "testword",
        }
        self.assertEqual(priority(record)[0], 0)

    def test_reverse_direction_is_separate(self):
        record = {
            "relationship_evidence": [{
                "relationship": "derivation_candidate",
                "evidence": "reverse_direction_and_endpoint_pos",
            }],
            "oewn_exact_pos": True,
            "best_definition_gloss_overlap": 0.8,
            "word": "testword",
        }
        self.assertEqual(priority(record)[0], 3)


if __name__ == "__main__":
    unittest.main()
