import unittest
from pathlib import Path

from research.datasets.candidate_form_metrics import candidate_endpoint_signature


class CandidateFormMetricsTests(unittest.TestCase):
    def test_returns_normalized_form_and_canonical_pos(self):
        result = candidate_endpoint_signature({
            "assertion_kind": "derivation",
            "object": {
                "form": "BeautiFul",
                "normalized_form": "  beautiful  ",
                "boku_pos": ["Adjective", "adjective", "unmapped-tag"],
            },
        })
        self.assertEqual(result, {
            "normalized_form": "beautiful",
            "boku_pos": ["adjective", "unknown"],
            "is_multiword": False,
        })

    def test_multiword_expression_is_separately_flagged(self):
        result = candidate_endpoint_signature({
            "assertion_kind": "family_candidate",
            "object": {"normalized_form": "ice cream", "boku_pos": ["noun"]},
        })
        self.assertTrue(result["is_multiword"])

    def test_missing_pos_is_unknown_not_silently_omitted(self):
        result = candidate_endpoint_signature({
            "assertion_kind": "inflection",
            "object": {"normalized_form": "went"},
        })
        self.assertEqual(result["boku_pos"], ["unknown"])

    def test_non_candidate_assertion_kind_is_ignored(self):
        self.assertIsNone(candidate_endpoint_signature({
            "assertion_kind": "segmentation",
            "object": {"normalized_form": "unhappy"},
        }))

    def test_normalization_preview_reports_pos_counts_without_uploading_hash_files(self):
        root = Path(__file__).resolve().parents[2]
        normalizer = (root / 'research/datasets/normalize_dataset_assertions.py').read_text(encoding='utf-8')
        workflow = (root / '.github/workflows/dataset-normalization-preview.yml').read_text(encoding='utf-8')
        self.assertIn('candidate_endpoint_signature', normalizer)
        self.assertIn('unique_non_target_forms_by_source_kind_and_pos', normalizer)
        self.assertIn('pos_counting_policy', normalizer)
        upload_section = workflow.split('name: Upload aggregate normalization preview', 1)[1]
        self.assertIn('normalization-preview.json', upload_section)
        self.assertIn('normalization-preview.md', upload_section)
        self.assertNotIn('candidate-form-hashes.json', upload_section)
    def test_missing_or_empty_endpoint_is_ignored(self):
        self.assertIsNone(candidate_endpoint_signature({"assertion_kind": "derivation"}))
        self.assertIsNone(candidate_endpoint_signature({
            "assertion_kind": "derivation", "object": {"normalized_form": "  "},
        }))


if __name__ == "__main__":
    unittest.main()
