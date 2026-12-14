import unittest
import tempfile
import gzip
from pathlib import Path
from research.datasets.upstream_file_integrity import compare_upstream_digest, compare_upstream_file, compute_file_digests, gzip_content_sha256, git_blob_sha1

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

    def test_compute_both_file_digests_in_one_pass(self):
        data=b"both digests" * 80
        import hashlib
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"both.bin"
            path.write_bytes(data)
            result=compute_file_digests(path,chunk_size=23)
        self.assertEqual(result["size_bytes"],len(data))
        self.assertEqual(result["sha256"],hashlib.sha256(data).hexdigest())
        self.assertEqual(result["git_blob_sha1"],git_blob_sha1(data))

    def test_gzip_content_hash_ignores_container_compression(self):
        data=b"canonical tabular rows\nrow two\n"
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"sample.tsv.gz"
            with gzip.open(path,"wb") as handle:
                handle.write(data)
            result=gzip_content_sha256(path,chunk_size=5)
        import hashlib
        self.assertEqual(result["uncompressed_size_bytes"],len(data))
        self.assertEqual(result["uncompressed_sha256"],hashlib.sha256(data).hexdigest())

    def test_missing_digest_is_not_reported_as_a_match(self):
        result=compare_upstream_digest(b"data")
        self.assertIsNone(result["matches"])
        self.assertEqual(result["status"],"missing_upstream_digest")

if __name__ == "__main__":
    unittest.main()
