import unittest
import tempfile
from pathlib import Path
from research.datasets.upstream_file_integrity import compare_upstream_digest, compare_upstream_file, git_blob_sha1

class UpstreamFileIntegrityTests(unittest.TestCase):
    def test_lfs_sha256_match_and_mismatch(self):
        data=b"pinned dataset bytes"
        import hashlib
        digest=hashlib.sha256(data).hexdigest()
        self.assertTrue(compare_upstream_digest(data,lfs_sha256=digest)["matches"])
        self.assertFalse(compare_upstream_digest(data,lfs_sha256="0"*64)["matches"])

    def test_git_blob_sha1_matches_git_object_format(self):
        data=b"README metadata"
        result=compare_upstream_digest(data,blob_id=git_blob_sha1(data))
        self.assertEqual(result["method"],"git-blob-sha1")
        self.assertTrue(result["matches"])

    def test_streaming_file_hash_matches_lfs_and_git_blob(self):
        data=b"streaming test payload" * 100
        import hashlib
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"sample.bin"
            path.write_bytes(data)
            lfs=compare_upstream_file(path,lfs_sha256=hashlib.sha256(data).hexdigest(),chunk_size=17)
            blob=compare_upstream_file(path,blob_id=git_blob_sha1(data),chunk_size=19)
        self.assertTrue(lfs["matches"])
        self.assertTrue(blob["matches"])

    def test_missing_digest_is_not_reported_as_a_match(self):
        result=compare_upstream_digest(b"data")
        self.assertIsNone(result["matches"])
        self.assertEqual(result["status"],"missing_upstream_digest")

if __name__ == "__main__":
    unittest.main()
