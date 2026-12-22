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

    def test_integrated_reconciliation_uploads_only_aggregate_previews(self):
        root = Path(__file__).resolve().parents[2]
        workflow = (root / '.github/workflows/relation-pair-artifact-reconciliation.yml').read_text(encoding='utf-8')
        self.assertIn('cancel-in-progress: false', workflow)
        upload_section = workflow.split('name: Upload aggregate-only reconciliation result', 1)[1]
        for safe_path in (
            'dataset-audit/normalization-preview.json',
            'dataset-audit/normalization-preview.md',
            'etymology-db-normalization/normalization-preview.json',
            'linguabase-semantic-normalization-preview/semantic-preview.json',
            'candidate-graph-aggregate.json',
            'relation-pair-reconciliation.json',
        ):
            self.assertIn(safe_path, upload_section)
        for private_path in (
            'normalization-review-queue.json',
            'candidate-form-hashes.json',
            'relation-pair-hashes.json',
            'normalized-assertions.jsonl',
            'semantic-review-queue.json',
        ):
            self.assertNotIn(private_path, upload_section)
        cleanup = workflow.split('name: Remove private review queues, fingerprints and row-level staging', 1)[1].split('name: Upload aggregate-only reconciliation result', 1)[0]
        self.assertIn('rm -rf "$HOME/.cache/huggingface"', cleanup)
        for private_path in (
            'normalization-review-queue.json',
            'candidate-form-hashes.json',
            'relation-pair-hashes.json',
            'semantic-review-queue.json',
            'private-repeated-payload-row-audit',
        ):
            self.assertIn(private_path, cleanup)
    def test_normalization_preview_reports_pos_counts_without_uploading_hash_files(self):
        root = Path(__file__).resolve().parents[2]
        normalizer = (root / 'research/datasets/normalize_dataset_assertions.py').read_text(encoding='utf-8')
        workflow = (root / '.github/workflows/dataset-normalization-preview.yml').read_text(encoding='utf-8')
        self.assertIn('candidate_endpoint_signature', normalizer)
        self.assertIn('unique_non_target_forms_by_source_kind_and_pos', normalizer)
        self.assertIn('pos_counting_policy', normalizer)
        for approval_flag in ('candidate_forms_approved', 'rights_clearance_confirmed', 'human_linguistic_review_complete', 'audience_review_complete', 'owner_release_approval_complete', 'production_authorized'):
            self.assertIn('"' + approval_flag + '":False', normalizer)
        upload_section = workflow.split('name: Upload aggregate normalization preview', 1)[1]
        self.assertIn('normalization-preview.json', upload_section)
        self.assertIn('normalization-preview.md', upload_section)
        self.assertNotIn('candidate-form-hashes.json', upload_section)
        self.assertIn('retention-days: 30', upload_section)
        cleanup = workflow.split('name: Remove private normalization staging and cache', 1)[1]
        self.assertIn('rm -rf dataset-audit', cleanup)
        self.assertNotIn('retention-days:', cleanup)
        self.assertIn('Processing and export-policy issue counters', normalizer)
        self.assertIn('processing and export-policy issue counters.', normalizer)
        self.assertIn('rm -rf "$HOME/.cache/huggingface"', cleanup)
    def test_assertion_kind_filter_restricts_jsonl_rows_without_changing_aggregate_counts(self):
        root = Path(__file__).resolve().parents[2]
        normalizer = (root / 'research/datasets/normalize_dataset_assertions.py').read_text(encoding='utf-8')
        self.assertIn('ASSERTION_KIND_FILTER', normalizer)
        self.assertIn('issubset(GRAPH_ASSERTION_KINDS)', normalizer)
        self.assertIn('assertion_kind in ASSERTION_KIND_FILTER', normalizer)
        self.assertIn('counts[dataset_id + \":\" + assertion_kind] += 1', normalizer)
        self.assertIn('not ASSERTION_KIND_FILTER or assertion_kind in ASSERTION_KIND_FILTER', normalizer)

    def test_unimorph_review_workflow_is_private_and_kind_filtered(self):
        root = Path(__file__).resolve().parents[2]
        workflow = (root / '.github/workflows/unimorph-inflection-private-review.yml').read_text(encoding='utf-8')
        self.assertIn('ASSERTION_KIND_FILTER: inflection', workflow)
        self.assertIn('assertion_kind") != "inflection"', workflow)
        self.assertIn('dataset_id") != "unimorph"', workflow)
        self.assertIn('unimorph-english-inflection', workflow)
        self.assertIn('if: ${{ inputs.publish_private_batch }}', workflow)
        self.assertIn('default: false', workflow)
        self.assertIn('api.create_branch', workflow)
        self.assertIn('Remote byte verification failed', workflow)
        self.assertNotIn('actions/upload-artifact', workflow)
        self.assertIn('"production_authorized": False', workflow)

    def test_missing_or_empty_endpoint_is_ignored(self):
        self.assertIsNone(candidate_endpoint_signature({"assertion_kind": "derivation"}))
        self.assertIsNone(candidate_endpoint_signature({
            "assertion_kind": "derivation", "object": {"normalized_form": "  "},
        }))


if __name__ == "__main__":
    unittest.main()
