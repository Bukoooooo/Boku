"""Regression tests for immutable Etymology-DB release verification."""
import unittest

from research.datasets.etymology_release_integrity import (
    EXPECTED_BYTES,
    EXPECTED_SHA256,
    verify_download,
    normalize_label,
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

    def test_aggregate_labels_ignore_case_and_whitespace_variants(self):
        self.assertEqual(normalize_label("  English  "), "english")
        self.assertEqual(normalize_label("ENGLISH"), "english")
        self.assertEqual(normalize_label("  derived_from "), "derived_from")


if __name__ == "__main__":
    unittest.main()
