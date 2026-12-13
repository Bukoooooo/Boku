import json
import tempfile
import unittest
from pathlib import Path

from research.datasets.prepare_private_review_batches import prepare_batches, load_items


def queue_item(index, reason="duplicate_key", tier=None):
    item = {
        "dataset_id": "linguabase",
        "dataset_version": "revision-a",
        "source_file": "semantic/associations.parquet",
        "source_record_locator": f"row:{index}",
        "source_record_hash": f"{index:064x}",
        "reason": reason,
        "status": "needs_review",
        "word": "THIS_FIELD_MUST_NEVER_BE_EXPORTED",
    }
    if tier:
        item["tier"] = tier
    return item


class PrivateReviewBatchTests(unittest.TestCase):
    def test_batches_are_bounded_and_deterministic(self):
        records = [queue_item(i) for i in range(123)]
        batches, manifest = prepare_batches(records, 50)
        self.assertEqual([len(x["items"]) for x in batches], [50, 50, 23])
        self.assertEqual(manifest["batch_count"], 3)
        again, _ = prepare_batches(records, 50)
        self.assertEqual([x["batch_id"] for x in batches], [x["batch_id"] for x in again])

    def test_groups_are_homogeneous_by_source_file_and_reason(self):
        records = [queue_item(1), queue_item(2), queue_item(3, "sense_mismatch"),
                   queue_item(4, "duplicate_key", "full")]
        batches, manifest = prepare_batches(records, 50)
        self.assertEqual(len(batches), 3)
        self.assertEqual(manifest["dataset_file_reason_groups"], 3)

    def test_output_allowlist_excludes_arbitrary_payload_fields(self):
        batches, manifest = prepare_batches([queue_item(1)], 25)
        serialized = json.dumps(batches) + json.dumps(manifest)
        self.assertNotIn("THIS_FIELD_MUST_NEVER_BE_EXPORTED", serialized)
        self.assertNotIn('"word"', serialized)
        self.assertFalse(manifest["raw_source_payloads_exported"])
        self.assertFalse(manifest["source_record_locators_in_manifest"])

    def test_reason_list_is_order_independent(self):
        a = queue_item(1)
        b = queue_item(2)
        a["reasons"] = ["z_reason", "a_reason"]
        b["reasons"] = ["a_reason", "z_reason"]
        batches, _ = prepare_batches([a, b], 50)
        self.assertEqual(len(batches), 1)

    def test_duplicate_source_identity_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate source-row identity"):
            prepare_batches([queue_item(1), queue_item(1)], 25)

    def test_invalid_hash_is_rejected(self):
        bad = queue_item(1)
        bad["source_record_hash"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "non-SHA-256"):
            prepare_batches([bad], 25)

    def test_missing_dataset_fields_can_use_explicit_fallbacks(self):
        item = queue_item(1)
        del item["dataset_id"]
        del item["dataset_version"]
        batches, _ = prepare_batches([item], 25, "linguabase", "revision-a")
        self.assertEqual(batches[0]["items"][0]["dataset_id"], "linguabase")

    def test_json_wrapper_and_jsonl_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "queue.json"
            path.write_text(json.dumps({"items": [queue_item(1)]}), encoding="utf-8")
            self.assertEqual(len(load_items(path)), 1)
            path.write_text(json.dumps(queue_item(1)) + "\\n", encoding="utf-8")
            self.assertEqual(len(load_items(path)), 1)

    def test_batch_size_is_capped_at_fifty(self):
        with self.assertRaisesRegex(ValueError, "between 1 and 50"):
            prepare_batches([queue_item(1)], 51)


if __name__ == "__main__":
    unittest.main()
