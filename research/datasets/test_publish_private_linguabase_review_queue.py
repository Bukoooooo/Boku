from __future__ import annotations

import unittest

from research.datasets.publish_private_linguabase_review_queue import (
    SOURCE_REVISION,
    validate_queue,
)


class PrivateLinguabaseReviewQueueTests(unittest.TestCase):
    def test_accepts_locator_hash_only_review_rows(self):
        queue = {
            "source_revision": SOURCE_REVISION,
            "items": [{
                "dataset_id": "linguabase",
                "source_file": "Linguabase/example.parquet",
                "source_record_locator": "row:12",
                "source_record_hash": "a" * 64,
                "reason": "Duplicate source row needs review.",
                "status": "needs_review",
            }],
        }
        self.assertEqual(validate_queue(queue), 1)

    def test_rejects_raw_lexical_or_payload_fields(self):
        queue = {
            "source_revision": SOURCE_REVISION,
            "items": [{
                "source_file": "Linguabase/example.parquet",
                "source_record_locator": "row:12",
                "source_record_hash": "a" * 64,
                "word": "privateword",
            }],
        }
        with self.assertRaisesRegex(ValueError, "raw lexical/payload fields"):
            validate_queue(queue)

    def test_rejects_unapproved_fields(self):
        queue = {
            "source_revision": SOURCE_REVISION,
            "items": [{
                "source_file": "Linguabase/example.parquet",
                "source_record_locator": "row:12",
                "source_record_hash": "a" * 64,
                "unexpected_field": "value",
            }],
        }
        with self.assertRaisesRegex(ValueError, "unapproved fields"):
            validate_queue(queue)

    def test_rejects_wrong_source_revision(self):
        with self.assertRaisesRegex(ValueError, "source revision"):
            validate_queue({"source_revision": "wrong", "items": []})


if __name__ == "__main__":
    unittest.main()
