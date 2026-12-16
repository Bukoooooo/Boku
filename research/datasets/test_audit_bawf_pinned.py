"""Tests for the pinned BAWF source text decoder."""
import unittest

from research.datasets.audit_bawf_pinned import decode_csv_payload


class BawfCsvDecoderTests(unittest.TestCase):
    def test_utf8_bom_is_removed_and_encoding_is_reported(self):
        text, encoding = decode_csv_payload(b"\xef\xbb\xbfword,base\ncaf\xc3\xa9,cafe\n")
        self.assertEqual(encoding, "utf-8-sig")
        self.assertEqual(text.splitlines()[0], "word,base")
        self.assertIn("café", text)

    def test_windows_1252_punctuation_is_preserved(self):
        text, encoding = decode_csv_payload(b"word,definition\nword,smart\x85quote\n")
        self.assertEqual(encoding, "cp1252")
        self.assertIn("smart…quote", text)


if __name__ == "__main__":
    unittest.main()
