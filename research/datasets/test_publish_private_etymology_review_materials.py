from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from research.datasets import publish_private_etymology_review_materials as publisher


class PrivateEtymologyReviewPublisherTests(unittest.TestCase):
    def test_manifest_contains_only_file_metadata_and_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in publisher.SOURCE_FILES:
                (root / name).write_text("word,relation\nprivateword,derivation\n", encoding="utf-8")
            manifest = publisher.build_manifest(root)
        serialized = json.dumps(manifest)
        self.assertEqual(manifest["visibility"], "private")
        self.assertEqual(manifest["summary"]["file_count"], len(publisher.SOURCE_FILES))
        self.assertEqual(manifest["summary"]["total_data_rows"], len(publisher.SOURCE_FILES))
        self.assertNotIn("privateword", serialized)
        self.assertNotIn("source_record", serialized)
        self.assertEqual(manifest["review_policy"].startswith("All rows are unapproved"), True)

    def test_manifest_supports_a_single_private_source_audit_queue(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            name = "etymology-db-english-candidate-review-queue.csv"
            (root / name).write_text("word,relation\\nprivateword,derivation\\n", encoding="utf-8")
            manifest = publisher.build_manifest(root, filenames=(name,))
        self.assertEqual(manifest["summary"]["file_count"], 1)
        self.assertEqual(manifest["files"][0]["filename"], name)
        self.assertNotIn("privateword", json.dumps(manifest))

    def test_manifest_fails_closed_when_a_required_file_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                publisher.build_manifest(Path(tmp))


if __name__ == "__main__":
    unittest.main()
