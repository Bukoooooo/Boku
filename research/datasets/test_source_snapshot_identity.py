import copy
import unittest

from research.datasets.source_snapshot_identity import build_snapshot_digest_index


class SourceSnapshotIdentityTests(unittest.TestCase):
    def fixture(self):
        return {
            "snapshot": {"repository": "private-fixture", "revision": "a" * 40},
            "sources": [
                {"id": "source-a", "version": "v1", "upstream_commit": "b" * 40},
                {"id": "source-b", "version": "v2", "archive_sha256": "c" * 64},
            ],
        }

    def test_digest_index_is_deterministic(self):
        manifest = self.fixture()
        self.assertEqual(build_snapshot_digest_index(manifest), build_snapshot_digest_index(manifest))

    def test_digest_binds_top_level_snapshot_revision(self):
        manifest = self.fixture()
        first = build_snapshot_digest_index(manifest)
        manifest["snapshot"]["revision"] = "d" * 40
        second = build_snapshot_digest_index(manifest)
        self.assertNotEqual(first["source-a"], second["source-a"])
        self.assertNotEqual(first["source-b"], second["source-b"])

    def test_digest_binds_source_specific_upstream_pins(self):
        manifest = self.fixture()
        first = build_snapshot_digest_index(manifest)
        manifest["sources"][0]["upstream_commit"] = "e" * 40
        second = build_snapshot_digest_index(manifest)
        self.assertNotEqual(first["source-a"], second["source-a"])
        self.assertEqual(first["source-b"], second["source-b"])

    def test_duplicate_dataset_ids_fail_closed(self):
        manifest = self.fixture()
        manifest["sources"].append(copy.deepcopy(manifest["sources"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate dataset IDs"):
            build_snapshot_digest_index(manifest)

    def test_missing_snapshot_descriptor_fails_closed(self):
        manifest = self.fixture()
        del manifest["snapshot"]
        with self.assertRaisesRegex(ValueError, "pinned snapshot descriptor"):
            build_snapshot_digest_index(manifest)


if __name__ == "__main__":
    unittest.main()
