import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research.datasets.source_snapshot_identity import load_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID
from research.datasets.prepare_private_review_batches import (
    prepare_batches, load_items, write_batches_atomically
)


SNAPSHOT_DIGEST = load_snapshot_digest_index()["linguabase"]
DATASET_VERSION = build_dataset_version_index(json.loads(Path("data/research/dataset_source_manifest_2026-12-12.json").read_text()))["linguabase"]


def queue_item(index, reason="duplicate_key", tier=None):
    item = {
        "dataset_id": "linguabase",
        "dataset_version": "revision-a",
        "source_file": "semantic/associations.parquet",
        "source_record_locator": f"row:{index}",
        "source_record_hash": f"{index:064x}",
        "source_snapshot_sha256": SNAPSHOT_DIGEST,
        "transformation_id": TRANSFORMATION_ID,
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
        self.assertEqual(manifest["reason_bucket_count"], 2)

    def test_output_allowlist_excludes_arbitrary_payload_fields(self):
        batches, manifest = prepare_batches([queue_item(1)], 25)
        serialized = json.dumps(batches) + json.dumps(manifest)
        self.assertNotIn("THIS_FIELD_MUST_NEVER_BE_EXPORTED", serialized)
        self.assertNotIn('"word"', serialized)
        self.assertEqual(batches[0]["items"][0]["source_snapshot_sha256"], SNAPSHOT_DIGEST)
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

    def test_same_source_locator_with_different_hash_is_rejected(self):
        first = queue_item(1)
        second = queue_item(1)
        second["source_record_hash"] = "f" * 64
        with self.assertRaisesRegex(ValueError, "duplicate source-row identity"):
            prepare_batches([first, second], 25)

    def test_explicit_empty_status_is_rejected(self):
        bad = queue_item(1)
        bad["status"] = ""
        with self.assertRaisesRegex(ValueError, "unsupported review-queue status"):
            prepare_batches([bad], 25)

    def test_explicit_null_status_uses_pending_default(self):
        item = queue_item(1)
        item["status"] = None
        batches, _ = prepare_batches([item], 25)
        self.assertEqual(batches[0]["items"][0]["status"], "needs_review")

    def test_malformed_explicit_reason_code_is_rejected(self):
        bad = queue_item(1)
        bad["reason_code"] = ""
        with self.assertRaisesRegex(ValueError, "invalid reason metadata"):
            prepare_batches([bad], 25)

    def test_invalid_hash_is_rejected(self):
        bad = queue_item(1)
        bad["source_record_hash"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "non-SHA-256"):
            prepare_batches([bad], 25)



    def test_dataset_version_must_match_pinned_manifest_when_index_supplied(self):
        with self.assertRaisesRegex(ValueError, "dataset_version does not match"):
            prepare_batches([queue_item(1)], 25, snapshot_digest_index={"linguabase": SNAPSHOT_DIGEST},
                            dataset_version_index={"linguabase": "other-version"})

    def test_snapshot_hash_must_match_pinned_manifest_when_index_supplied(self):
        with self.assertRaisesRegex(ValueError, "does not match the pinned source manifest"):
            prepare_batches([queue_item(1)], 25, snapshot_digest_index={"linguabase": "f" * 64})

    def test_invalid_snapshot_hash_is_rejected(self):
        bad = queue_item(1)
        bad["source_snapshot_sha256"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "source_snapshot_sha256"):
            prepare_batches([bad], 25)

    def test_invalid_status_is_rejected(self):
        bad = queue_item(1)
        bad["status"] = {"accepted": True}
        with self.assertRaisesRegex(ValueError, "unsupported review-queue status"):
            prepare_batches([bad], 25)

    def test_metadata_lengths_and_types_are_checked(self):
        bad = queue_item(1)
        bad["source_file"] = ["not", "a", "path"]
        with self.assertRaisesRegex(ValueError, "invalid source_file"):
            prepare_batches([bad], 25)
        bad = queue_item(2)
        bad["dataset_version"] = "v" * 257
        with self.assertRaisesRegex(ValueError, "invalid dataset_version"):
            prepare_batches([bad], 25)

    def test_invalid_reason_values_are_rejected(self):
        bad = queue_item(1)
        bad["reasons"] = ["valid", {"unexpected": "object"}]
        with self.assertRaisesRegex(ValueError, "invalid reason metadata"):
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
            path.write_text(json.dumps(queue_item(1)) + "\n", encoding="utf-8")
            self.assertEqual(len(load_items(path)), 1)

    def test_duplicate_json_keys_rejected_in_json_and_jsonl(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "queue.json"
            path.write_text('{"items":[{"dataset_id":"a","dataset_id":"b"}]}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
                load_items(path)
            path.write_text('{"dataset_id":"a","dataset_id":"b"}\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
                load_items(path)

    def test_batch_size_is_capped_at_fifty(self):
        with self.assertRaisesRegex(ValueError, "between 1 and 50"):
            prepare_batches([queue_item(1)], 51)

    def test_export_is_atomic_and_cleans_staging_on_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            queue = root / "queue.json"
            queue.write_text("[]", encoding="utf-8")
            output = root / "review-batches"
            batches, manifest = prepare_batches([queue_item(1)], 25)
            with patch("research.datasets.prepare_private_review_batches.json.dump",
                       side_effect=OSError("simulated disk failure")):
                with self.assertRaisesRegex(OSError, "simulated disk failure"):
                    write_batches_atomically(output, queue, batches, manifest)
            self.assertFalse(output.exists())
            self.assertEqual(list(root.glob(".review-batches.staging-*")), [])

    def test_existing_output_directory_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            queue = root / "queue.json"
            queue.write_text("[]", encoding="utf-8")
            output = root / "existing"
            output.mkdir()
            sentinel = output / "keep.txt"
            sentinel.write_text("keep", encoding="utf-8")
            batches, manifest = prepare_batches([], 25)
            with self.assertRaisesRegex(ValueError, "new directory"):
                write_batches_atomically(output, queue, batches, manifest)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "keep")


    def test_review_group_hash_is_preserved_only_in_private_batch_items(self):
        item = queue_item(1)
        item["review_group_hash"] = "a" * 64
        batches, manifest = prepare_batches([item], 25)
        self.assertEqual(batches[0]["items"][0]["review_group_hash"], "a" * 64)
        self.assertNotIn("review_group_hash", manifest)

    def test_invalid_review_group_hash_is_rejected(self):
        item = queue_item(1)
        item["review_group_hash"] = "not-a-sha256"
        with self.assertRaisesRegex(ValueError, "review_group_hash"):
            prepare_batches([item], 25)


if __name__ == "__main__":
    unittest.main()
