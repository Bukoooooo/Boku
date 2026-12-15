from __future__ import annotations

import unittest

from research.datasets.publish_private_etymology_graph_queue import validate_queue


class PrivateEtymologyGraphQueueTests(unittest.TestCase):
    def test_accepts_locator_hash_only_rows(self):
        queue = {
            "source_sha256": "a" * 64,
            "items": [{
                "source_file": "upstream:etymology-db.parquet",
                "source_record_locator": "row:17",
                "source_record_hash": "b" * 64,
                "reason": "Boku endpoint needs review.",
                "status": "needs_review",
            }],
        }
        self.assertEqual(validate_queue(queue), 1)

    def test_rejects_raw_record_fields(self):
        queue = {
            "source_sha256": "a" * 64,
            "items": [{
                "source_file": "upstream:etymology-db.parquet",
                "source_record_locator": "row:17",
                "source_record_hash": "b" * 64,
                "term": "privateword",
            }],
        }
        with self.assertRaisesRegex(ValueError, "raw lexical/record fields"):
            validate_queue(queue)

    def test_rejects_unapproved_fields(self):
        queue = {
            "source_sha256": "a" * 64,
            "items": [{
                "source_file": "upstream:etymology-db.parquet",
                "source_record_locator": "row:17",
                "source_record_hash": "b" * 64,
                "unexpected": "value",
            }],
        }
        with self.assertRaisesRegex(ValueError, "unapproved fields"):
            validate_queue(queue)


if __name__ == "__main__":
    unittest.main()
