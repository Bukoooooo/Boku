"""Synthetic-only tests for public package privacy scanning."""
import json
import tempfile
import unittest
from pathlib import Path

from research.datasets.scan_public_package_privacy import scan_tree


class PublicPackagePrivacyTests(unittest.TestCase):
    def scan(self, payload, filename="package.json"):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        if isinstance(payload, bytes):
            (root / filename).write_bytes(payload)
        else:
            (root / filename).write_text(payload, encoding="utf-8")
        return scan_tree(root)

    def test_clean_public_package_passes(self):
        summary = self.scan(json.dumps({
            "package_id": "public-v1",
            "source_notices": [{"dataset": "Example", "attribution": "Example attribution"}],
            "records": [{"word": "create", "relation": "derivation"}],
        }))
        self.assertTrue(summary["public_package_privacy_pass"])
        self.assertEqual(summary["finding_count"], 0)

    def test_duplicate_json_keys_fail_privacy_scan(self):
        summary = self.scan('{"source_record_locator":"private-row","source_record_locator":"public"}')
        self.assertEqual(summary["finding_categories"]["invalid_json"], 1)
        self.assertFalse(summary["public_package_privacy_pass"])
        summary = self.scan('{"reviewer_ref":"private-reviewer","reviewer_ref":"public"}\\n', "records.jsonl")
        self.assertEqual(summary["finding_categories"]["invalid_jsonl_line"], 1)
        self.assertFalse(summary["public_package_privacy_pass"])

    def test_private_json_keys_are_rejected(self):
        summary = self.scan(json.dumps({
            "source_record_locator": "row:17",
            "source_record_hash": "a" * 64,
        }))
        self.assertEqual(summary["finding_categories"]["forbidden_private_field"], 2)
        self.assertFalse(summary["public_package_privacy_pass"])

    def test_private_snapshot_and_transformation_metadata_are_rejected(self):
        summary = self.scan(json.dumps({
            'dataset_version': 'private-snapshot-revision',
            'source_snapshot_sha256': 'a' * 64,
            'transformation_id': 'boku-dataset-assertion-normalization-v1',
            'linguistic_decision_sha256': 'c' * 64,
            'review_group_hash': 'd' * 64,
        }))
        self.assertEqual(summary['finding_categories']['forbidden_private_field'], 5)
        self.assertFalse(summary['public_package_privacy_pass'])

    def test_private_package_scope_identifiers_are_rejected(self):
        summary = self.scan(json.dumps({
            'package_type': 'sanitized_public_export_draft',
            'package_scope': {'output_channel': 'web_application', 'package_id': 'private-id', 'package_version': 'private-v1'},
        }))
        self.assertEqual(summary['finding_categories']['private_package_scope_identifiers'], 1)
        self.assertFalse(summary['public_package_privacy_pass'])
    def test_row_locator_in_text_is_rejected(self):
        summary = self.scan("Review source row: 17 before release.", "README.md")
        self.assertEqual(summary["finding_categories"]["row_locator"], 1)

    def test_bare_digest_is_rejected(self):
        summary = self.scan("private digest " + "b" * 64, "notes.txt")
        self.assertEqual(summary["finding_categories"]["bare_64_hex_digest"], 1)

    def test_private_repository_name_is_rejected(self):
        summary = self.scan("Source mirror: Gwizdo/Boku-Datasets", "README.md")
        self.assertEqual(summary["finding_categories"]["private_dataset_repository"], 1)

    def test_invalid_jsonl_is_rejected(self):
        summary = self.scan('{"word":"create"}\nnot-json\n', "records.jsonl")
        self.assertEqual(summary["finding_categories"]["invalid_jsonl_line"], 1)

    def test_unsupported_file_type_is_rejected(self):
        summary = self.scan(b"PK\x03\x04", "archive.zip")
        self.assertEqual(summary["finding_categories"]["unsupported_file_type"], 1)

    def test_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.txt"
            target.write_text("safe", encoding="utf-8")
            link = root / "linked.txt"
            link.symlink_to(target)
            summary = scan_tree(root)
            self.assertEqual(summary["finding_categories"]["symlink_entry"], 1)

    def test_private_candidate_artifact_fails_public_scan(self):
        summary = self.scan(json.dumps({
            "records": [{
                "assertion_content_sha256": "c" * 64,
                "source_record_locator": "row:1",
                "source_record_hash": "d" * 64,
            }]
        }))
        self.assertFalse(summary["public_package_privacy_pass"])
        self.assertGreater(summary["finding_count"], 0)


if __name__ == "__main__":
    unittest.main()
