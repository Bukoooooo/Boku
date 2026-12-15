import copy
import unittest

from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index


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


    def test_dataset_version_index_uses_exact_normalizer_version_rules(self):
        manifest = {
            "snapshot": {"repository": "private-fixture", "revision": "a" * 40},
            "sources": [
                {"id": "morphynet", "upstream_commit": "b" * 40},
                {"id": "etymology_db", "upstream_commit": "c" * 40},
                {"id": "open_english_wordnet", "version": "2025-edition"},
            ],
        }
        self.assertEqual(build_dataset_version_index(manifest), {
            "morphynet": "a" * 40,
            "etymology_db": "c" * 40,
            "open_english_wordnet": "2025-edition",
        })



    def test_snapshot_digest_index_rejects_non_git_revision(self):
        manifest = self.fixture()
        manifest["snapshot"]["revision"] = "not-a-git-sha"
        with self.assertRaisesRegex(ValueError, "40-character Git SHA"):
            build_snapshot_digest_index(manifest)

    def test_dataset_version_index_rejects_non_git_revision(self):
        manifest = self.fixture()
        manifest["snapshot"]["revision"] = "A" * 40
        with self.assertRaisesRegex(ValueError, "40-character Git SHA"):
            build_dataset_version_index(manifest)

    def test_dataset_version_index_rejects_invalid_etymology_commit(self):
        manifest = {
            "snapshot": {"repository": "private-fixture", "revision": "a" * 40},
            "sources": [{"id": "etymology_db", "upstream_commit": "not-a-commit"}],
        }
        with self.assertRaisesRegex(ValueError, "Etymology-DB upstream commit"):
            build_dataset_version_index(manifest)

    def test_dataset_version_index_rejects_missing_sources_array(self):
        manifest = {"snapshot": {"revision": "a" * 40}}
        with self.assertRaisesRegex(ValueError, "sources must be an array"):
            build_dataset_version_index(manifest)

    def test_dataset_version_index_rejects_duplicate_dataset_ids(self):
        manifest = self.fixture()
        manifest["sources"].append(copy.deepcopy(manifest["sources"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate dataset IDs"):
            build_dataset_version_index(manifest)

    def test_dataset_version_index_rejects_invalid_source_entries(self):
        manifest = {
            "snapshot": {"revision": "a" * 40},
            "sources": ["not-an-object"],
        }
        with self.assertRaisesRegex(ValueError, "dataset IDs"):
            build_dataset_version_index(manifest)

    def test_dataset_version_index_rejects_whitespace_padded_version(self):
        manifest = {
            "snapshot": {"revision": "a" * 40},
            "sources": [{"id": "etymology_db", "upstream_commit": " " + "b" * 40}],
        }
        with self.assertRaisesRegex(ValueError, "Etymology-DB upstream commit"):
            build_dataset_version_index(manifest)

    def test_missing_dataset_version_fails_closed(self):
        manifest = {
            "snapshot": {"repository": "private-fixture", "revision": "a" * 40},
            "sources": [{"id": "etymology_db"}],
        }
        with self.assertRaisesRegex(ValueError, "Etymology-DB dataset version is missing"):
            build_dataset_version_index(manifest)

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
