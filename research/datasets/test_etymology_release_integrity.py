"""Regression tests for immutable Etymology-DB release verification."""
import unittest

from research.datasets.inspect_etymology_db_release import (
    EXPECTED_BYTES,
    EXPECTED_SHA256,
    verify_download,
)


class EtymologyReleaseIntegrityTests(unittest.TestCase):
    def test_pinned_release_metadata_is_validated(self):
        self.assertTrue(verify_download(EXPECTED_BYTES, EXPECTED_SHA256))

    def test_wrong_byte_count_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "Unexpected Etymology-DB size"):
            verify_download(EXPECTED_BYTES - 1, EXPECTED_SHA256)

    def test_wrong_checksum_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "SHA-256 mismatch"):
            verify_download(EXPECTED_BYTES, "0" * 64)


if __name__ == "__main__":
    unittest.main()
