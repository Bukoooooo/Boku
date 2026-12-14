import unittest

from research.datasets.audit_upstream_pin_gaps import audit_cognet, audit_zenodo_record


class UpstreamPinGapAuditTests(unittest.TestCase):
    def test_zenodo_record_normalizes_license_object_and_file_metadata(self):
        record = {
            "id": 24264741,
            "doi": "10.5281/zenodo.24264741",
            "metadata": {
                "title": "English Morpheme Segmentation Dataset",
                "version": "1.0",
                "publication_date": "2018-12-01",
                "license": {"id": "CC-BY-SA-3.0"},
                "creators": [{"name": "Researcher"}],
            },
            "files": [
                {"key": "train.tsv", "size": 12, "checksum": "md5:0123456789abcdef0123456789abcdef"},
                {"key": "README.md", "size": 4, "checksum": "md5:abcdef0123456789abcdef0123456789"},
            ],
        }
        result = audit_zenodo_record(record)
        self.assertEqual(result["doi"], "10.5281/zenodo.24264741")
        self.assertEqual(result["license_id"], "CC-BY-SA-3.0")
        self.assertEqual(result["file_count"], 2)
        self.assertEqual(result["creators_count"], 1)
        self.assertEqual(result["files"][0]["checksum_algorithm"], "md5")
        self.assertNotIn("rows", result)
        self.assertNotIn("content", result)

    def test_zenodo_record_accepts_string_license_and_missing_optional_metadata(self):
        result = audit_zenodo_record({
            "metadata": {"license": "CC0-1.0"},
            "files": [],
        })
        self.assertEqual(result["license_id"], "CC0-1.0")
        self.assertEqual(result["file_count"], 0)
        self.assertIsNone(result["doi"])
        self.assertIsNone(result["version"])

    def test_cognet_archive_identity_is_not_mistaken_for_exact_morphynet_build_pin(self):
        commit = {
            "sha": "819c3aeb373ec66621a7ea6b74ff082a91d8b03a",
            "commit": {"author": {"date": "2021-03-21T16:54:47Z"}, "message": "CogNet-v2.0.zip"},
            "files": [{"filename": "CogNet-v2.0.zip", "sha": "b09638b53749e78a643859e8aad63eb7970efe3d"}],
        }
        file_record = {
            "sha": "b09638b53749e78a643859e8aad63eb7970efe3d",
            "size": 47162529,
            "path": "CogNet-v2.0.zip",
        }
        result = audit_cognet(commit, file_record)
        self.assertTrue(result["archive_present_at_pinned_commit"])
        self.assertEqual(result["license"], "CC BY-NC-SA 4.0")
        self.assertEqual(result["release_match_assessment"], "strong_historical_candidate_not_explicitly_version_pinned_by_morphynet")
        self.assertIn("exclude", result["distribution_gate"])

    def test_cognet_mismatched_blob_is_not_reported_as_present(self):
        commit = {
            "sha": "819c3aeb373ec66621a7ea6b74ff082a91d8b03a",
            "commit": {"author": {"date": "2021-03-21T16:54:47Z"}, "message": "CogNet-v2.0.zip"},
            "files": [{"filename": "CogNet-v2.0.zip", "sha": "different"}],
        }
        file_record = {
            "sha": "b09638b53749e78a643859e8aad63eb7970efe3d",
            "size": 47162529,
            "path": "CogNet-v2.0.zip",
        }
        result = audit_cognet(commit, file_record)
        self.assertFalse(result["archive_present_at_pinned_commit"])


if __name__ == "__main__":
    unittest.main()
