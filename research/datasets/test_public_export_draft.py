"""Synthetic-only tests for sanitized public export draft construction."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

from research.datasets.build_public_export_draft import build_public_draft, public_record, strict_json_loads
from research.datasets.inspect_private_candidate_package import inspect_package
from research.datasets.scan_public_package_privacy import scan_tree
from research.datasets.build_private_candidate_package import load_schema
from research.datasets.test_private_candidate_package_inspector import candidate
from research.datasets.test_private_candidate_package import (
    LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER,
)

ROOT = Path(__file__).resolve().parents[2]
ASSERTION_SCHEMA = load_schema(ROOT / "schemas/dataset-assertion.schema.json")
PUBLIC_SCHEMA = load_schema(ROOT / "schemas/public-export-draft.schema.json")
PUBLIC_VALIDATOR = Draft202012Validator(PUBLIC_SCHEMA)


class PublicExportDraftTests(unittest.TestCase):
    def test_duplicate_json_keys_in_public_export_inputs_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"production_authorized":false,"production_authorized":true}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"source_notices":[{"rights_cleared":false,"rights_cleared":true}]}')

    def test_valid_private_candidate_creates_sanitized_draft(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as public_tmp:
            result = build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            output = Path(public_tmp) / "public-draft.json"
            draft = json.loads(output.read_text(encoding="utf-8"))
            self.assertTrue(result["privacy_scan_passed"])
            self.assertTrue(draft["privacy_scan_passed"])
            self.assertFalse(draft["independent_privacy_review_complete"])
            self.assertFalse(draft["source_notices_reviewed"])
            self.assertFalse(draft["release_ready"])
            self.assertFalse(draft["production_authorized"])
            self.assertTrue(scan_tree(public_tmp)["public_package_privacy_pass"])
            self.assertEqual(list(PUBLIC_VALIDATOR.iter_errors(draft)), [])

    def test_private_provenance_and_decision_ids_are_stripped(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as public_tmp:
            build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            text = (Path(public_tmp) / "public-draft.json").read_text(encoding="utf-8")
            for forbidden in (
                "source_record_locator", "source_record_hash", "source_snapshot_sha256", "dataset_version", "transformation_id", "assertion_id",
                "assertion_content_sha256", "owner_approval_id", "rights_decision_id",
                "linguistic_decision_sha256", "audience_decision_sha256", "reviewer_ref",
            ):
                self.assertNotIn(forbidden, text)
            self.assertNotIn("row:1", text)
            self.assertNotIn("a" * 64, text)
            self.assertNotIn("a" * 40, text)

    def test_notice_attribution_conditions_and_references_are_preserved(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        notice = package["source_notices"][0]
        notice["licence_conditions"] = ["Preserve attribution.", "Share adaptations alike."]
        notice["source_references"] = [{"label": "repository", "value": "https://example.org/source"}]
        with tempfile.TemporaryDirectory() as public_tmp:
            build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            draft = json.loads((Path(public_tmp) / "public-draft.json").read_text())
            public_notice = draft["source_notices"][0]
            self.assertEqual(public_notice["attribution"], notice["attribution"])
            self.assertEqual(public_notice["licence_url"], "https://creativecommons.org/licenses/by-sa/3.0/")
            self.assertIsNone(public_notice["source_notice_url"])
            self.assertEqual(public_notice["upstream_dependency_references"], [])
            self.assertEqual(public_notice["licence_conditions"], notice["licence_conditions"])
            self.assertEqual(public_notice["source_references"], notice["source_references"])
            self.assertEqual(public_notice["source_release"], "synthetic-release-1.0")
            self.assertEqual(public_notice["source_revision"], "b" * 40)
            self.assertNotIn("dataset_version", public_notice)
            self.assertFalse(public_notice["private_dataset_snapshot_version_exported"])
            self.assertFalse(public_notice["private_source_snapshot_digest_exported"])

    def test_tampered_private_candidate_is_rejected(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        package["records"][0]["assertion"]["subject"]["form"] = "tampered"
        with tempfile.TemporaryDirectory() as public_tmp:
            with self.assertRaisesRegex(ValueError, "structural inspection"):
                build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            self.assertFalse((Path(public_tmp) / "public-draft.json").exists())

    def test_existing_output_is_never_overwritten(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as public_tmp:
            target = Path(public_tmp) / "public-draft.json"
            target.write_text("preserve", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "new file"):
                build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            self.assertEqual(target.read_text(), "preserve")

    def test_path_traversal_is_rejected(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as public_tmp:
            with self.assertRaisesRegex(ValueError, "inside the configured root"):
                build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "../escape.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)

    def test_repository_cannot_be_used_as_public_draft_root(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with self.assertRaisesRegex(ValueError, "outside the repository"):
            build_public_draft(package, ASSERTION_SCHEMA, ROOT / "public-draft-test", "draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)

    def test_private_repository_reference_causes_fail_closed_scan(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        package["source_notices"][0]["source_cautions"] = ["Private source Gwizdo/Boku-Datasets."]
        with tempfile.TemporaryDirectory() as public_tmp:
            with self.assertRaisesRegex(ValueError, "privacy scanning"):
                build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            self.assertFalse((Path(public_tmp) / "public-draft.json").exists())


    def test_forged_review_condition_reference_blocks_public_draft(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        package["source_notices"][0]["review_condition_ids"] = ["cond:morphynet:forged"]
        with tempfile.TemporaryDirectory() as public_tmp:
            with self.assertRaisesRegex(ValueError, "structural inspection"):
                build_public_draft(package, ASSERTION_SCHEMA, public_tmp, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            self.assertFalse((Path(public_tmp) / "public-draft.json").exists())

    def test_public_draft_uses_independent_identity_not_private_package_id(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        private_id = package['package_id']
        private_version = package['package_version']
        with tempfile.TemporaryDirectory() as public_tmp:
            build_public_draft(package, ASSERTION_SCHEMA, public_tmp, 'public-draft.json', LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            draft_text = (Path(public_tmp) / 'public-draft.json').read_text(encoding='utf-8')
            draft = json.loads(draft_text)
            self.assertNotEqual(draft['package_id'], private_id)
            self.assertEqual(draft['package_version'], 'draft-1')
            self.assertNotIn(private_id, draft_text)
            self.assertNotIn(private_version, draft_text)
            self.assertNotIn('package_id', draft['package_scope'])
            self.assertNotIn('package_version', draft['package_scope'])
            self.assertNotEqual(draft['package_version'], private_version)
    def test_public_schema_rejects_private_snapshot_metadata(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as public_tmp:
            build_public_draft(package, ASSERTION_SCHEMA, public_tmp, 'public-draft.json', LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            draft = json.loads((Path(public_tmp) / 'public-draft.json').read_text(encoding='utf-8'))
            draft['source_notices'][0]['dataset_version'] = 'private-snapshot-revision'
            self.assertTrue(list(PUBLIC_VALIDATOR.iter_errors(draft)))

    def test_public_schema_rejects_private_or_undecided_distribution_scope(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as public_tmp:
            build_public_draft(package, ASSERTION_SCHEMA, public_tmp, 'public-draft.json', LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            draft = json.loads((Path(public_tmp) / 'public-draft.json').read_text(encoding='utf-8'))
            for field, value in (('output_channel', 'private_research'), ('distribution_model', 'undecided'), ('commercial_use', 'unknown')):
                with self.subTest(field=field):
                    changed = copy.deepcopy(draft)
                    changed['package_scope'][field] = value
                    self.assertTrue(list(PUBLIC_VALIDATOR.iter_errors(changed)))
    def test_public_record_preserves_semantic_labels_and_etymology(self):
        source_assertion = {
            'assertion_kind': 'etymology',
            'subject': {'form': 'night', 'normalized_form': 'night', 'language': 'en'},
            'relation': {'relation_type': 'etymology', 'semantic_label': 'historical origin'},
            'etymology': {
                'language_code': 'ang',
                'historical_form': 'neaht',
                'attested_period': 'Old English',
                'path': ['Old English', 'Proto-Germanic'],
                'etymology_note': 'Synthetic test note.',
                'private_lineage_locator': 'must-not-export',
            },
        }
        record = public_record(source_assertion, 'notice-0001')
        self.assertEqual(record['relation']['semantic_label'], 'historical origin')
        self.assertEqual(record['etymology']['path'], ['Old English', 'Proto-Germanic'])
        self.assertNotIn('private_lineage_locator', json.dumps(record))
    def test_nested_segmentation_source_roles_are_not_exported(self):
        source_assertion = {
            'assertion_kind': 'segmentation',
            'subject': {'form': 'unhappy', 'normalized_form': 'unhappy', 'language': 'en'},
            'segmentation': {'surface_segments': [
                {'form': 'un', 'normalized_form': 'un', 'role': 'prefix', 'source_role': 'private-source-label'}
            ]},
        }
        record = public_record(source_assertion, 'notice-0001')
        self.assertEqual(record['segmentation']['surface_segments'][0], {
            'form': 'un', 'normalized_form': 'un', 'role': 'prefix'
        })
        self.assertNotIn('source_role', json.dumps(record))
    def test_public_draft_is_byte_deterministic(self):
        private_tmp, package = candidate()
        self.addCleanup(private_tmp.cleanup)
        with tempfile.TemporaryDirectory() as left, tempfile.TemporaryDirectory() as right:
            build_public_draft(package, ASSERTION_SCHEMA, left, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            build_public_draft(package, ASSERTION_SCHEMA, right, "public-draft.json", LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
            self.assertEqual(
                (Path(left) / "public-draft.json").read_bytes(),
                (Path(right) / "public-draft.json").read_bytes(),
            )


if __name__ == "__main__":
    unittest.main()
