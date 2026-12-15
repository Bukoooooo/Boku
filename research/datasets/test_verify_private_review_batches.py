import json
import tempfile
import unittest
from pathlib import Path

from research.datasets.prepare_private_review_batches import prepare_batches, write_batches_atomically
from research.datasets.verify_private_review_batches import verify_batch_directory
from research.datasets.source_snapshot_identity import load_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID


SNAPSHOT_DIGEST = load_snapshot_digest_index()["linguabase"]
DATASET_VERSION = build_dataset_version_index(json.loads(Path("data/research/dataset_source_manifest_2026-12-12.json").read_text()))["linguabase"]


def item(i, reason="duplicate"):
    return {"dataset_id":"linguabase","dataset_version":DATASET_VERSION,"source_file":"a.jsonl",
            "source_record_locator":f"row:{i}","source_record_hash":f"{i:064x}",
            "source_snapshot_sha256":SNAPSHOT_DIGEST,"transformation_id":TRANSFORMATION_ID,"reason":reason,"status":"needs_review"}


class VerifyPrivateBatchesTests(unittest.TestCase):
    def make_directory(self, root, records=None):
        queue = root / "queue.json"
        queue.write_text("[]", encoding="utf-8")
        output = root / "batches"
        batches, manifest = prepare_batches(records if records is not None else [item(i) for i in range(3)], 2)
        write_batches_atomically(output, queue, batches, manifest)
        return output


    def test_batch_verifier_checks_pinned_snapshot_and_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            report = verify_batch_directory(
                directory,
                snapshot_digest_index={"linguabase": SNAPSHOT_DIGEST},
                dataset_version_index={"linguabase": DATASET_VERSION},
            )
            self.assertTrue(report["verified"])
            with self.assertRaisesRegex(ValueError, "snapshot does not match"):
                verify_batch_directory(
                    directory,
                    snapshot_digest_index={"linguabase": "f" * 64},
                    dataset_version_index={"linguabase": DATASET_VERSION},
                )

    def test_valid_batches_verify_with_aggregate_only_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = verify_batch_directory(self.make_directory(Path(tmp)))
            self.assertEqual(report["record_count"], 3)
            self.assertTrue(report["verified"])
            self.assertFalse(report["automatic_decisions_made"])

    def test_multiple_groups_use_independent_deterministic_offsets(self):
        with tempfile.TemporaryDirectory() as tmp:
            records = [item(1, "z_reason"), item(2, "a_reason"), item(3, "z_reason")]
            report = verify_batch_directory(self.make_directory(Path(tmp), records))
            self.assertEqual(report["record_count"], 3)
            self.assertEqual(report["batch_count"], 2)

    def test_original_source_queue_exactly_matches_prepared_batches(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = [item(1), item(2), item(3, "other")]
            directory = self.make_directory(root, records)
            queue = root / "queue.json"
            queue.write_text(json.dumps(records), encoding="utf-8")
            report = verify_batch_directory(directory, queue)
            self.assertTrue(report["source_queue_compared"])
            self.assertTrue(report["source_queue_exact_match"])

    def test_source_queue_hash_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = [item(1), item(2)]
            directory = self.make_directory(root, records)
            queue = root / "queue.json"
            queue.write_text(json.dumps(records), encoding="utf-8")
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["source_record_hash"] = "f" * 64
            lines = path.read_text().splitlines()
            lines[0] = json.dumps(record)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "exactly match original"):
                verify_batch_directory(directory, queue)

    def test_unexpected_file_in_batch_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            (directory / "private-extra.json").write_text('{"secret":"not allowed"}')
            with self.assertRaisesRegex(ValueError, "file inventory"):
                verify_batch_directory(directory)

    def test_symlinked_batch_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            directory = self.make_directory(root)
            batch = directory / "batch-0001.jsonl"
            target = root / "external.jsonl"
            target.write_bytes(batch.read_bytes())
            batch.unlink()
            try:
                batch.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are unavailable on this filesystem")
            with self.assertRaisesRegex(ValueError, "regular files"):
                verify_batch_directory(directory)

    def test_tampered_manifest_count_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "manifest.json"
            manifest = json.loads(path.read_text())
            manifest["input_queue_items"] += 1
            path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "totals"):
                verify_batch_directory(directory)

    def test_boolean_manifest_count_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "manifest.json"
            manifest = json.loads(path.read_text())
            manifest["input_queue_items"] = True
            path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "non-negative integers"):
                verify_batch_directory(directory)

    def test_boolean_batch_item_count_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "manifest.json"
            manifest = json.loads(path.read_text())
            manifest["batches"][0]["item_count"] = True
            path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "item count"):
                verify_batch_directory(directory)

    def test_non_string_batch_status_is_rejected_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["status"] = []
            path.write_text(json.dumps(record) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "batch item status"):
                verify_batch_directory(directory)

    def test_non_string_batch_hash_is_rejected_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["source_record_hash"] = []
            path.write_text(json.dumps(record) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "batch item digest"):
                verify_batch_directory(directory)

    def test_malformed_manifest_descriptor_metadata_is_rejected_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "manifest.json"
            manifest = json.loads(path.read_text())
            manifest["batches"][0]["dataset_id"] = []
            path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "batch descriptor metadata"):
                verify_batch_directory(directory)

    def test_tampered_batch_hash_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["source_record_hash"] = "x" * 64
            path.write_text(json.dumps(record) + "\n")
            with self.assertRaisesRegex(ValueError, "digest"):
                verify_batch_directory(directory)

    def test_extra_payload_field_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp))
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["word"] = "private"
            path.write_text(json.dumps(record) + "\n")
            with self.assertRaisesRegex(ValueError, "unknown or missing"):
                verify_batch_directory(directory)

    def test_duplicate_identity_across_batches_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.make_directory(Path(tmp), [item(1), item(2, "other")])
            first = json.loads((directory / "batch-0001.jsonl").read_text().splitlines()[0])
            path = directory / "batch-0002.jsonl"
            second = json.loads(path.read_text().splitlines()[0])
            second["source_record_locator"] = first["source_record_locator"]
            path.write_text(json.dumps(second) + "\n")
            with self.assertRaisesRegex(ValueError, "duplicate source-row"):
                verify_batch_directory(directory)


    def test_review_group_hash_is_preserved_and_matches_source_queue(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = [item(1), item(2)]
            records[0]["review_group_hash"] = "a" * 64
            records[1]["review_group_hash"] = "a" * 64
            directory = self.make_directory(root, records)
            queue = root / "queue.json"
            queue.write_text(json.dumps(records), encoding="utf-8")
            report = verify_batch_directory(directory, queue)
            self.assertTrue(report["verified"])
            self.assertTrue(report["source_queue_exact_match"])

    def test_tampered_review_group_hash_is_rejected_against_source_queue(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            records = [item(1)]
            records[0]["review_group_hash"] = "a" * 64
            directory = self.make_directory(root, records)
            queue = root / "queue.json"
            queue.write_text(json.dumps(records), encoding="utf-8")
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["review_group_hash"] = "b" * 64
            path.write_text(json.dumps(record) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "exactly match original"):
                verify_batch_directory(directory, queue)

    def test_invalid_review_group_hash_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            records = [item(1)]
            records[0]["review_group_hash"] = "a" * 64
            directory = self.make_directory(Path(tmp), records)
            path = directory / "batch-0001.jsonl"
            record = json.loads(path.read_text().splitlines()[0])
            record["review_group_hash"] = "not-a-hash"
            path.write_text(json.dumps(record) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "review-group digest"):
                verify_batch_directory(directory)


if __name__ == "__main__":
    unittest.main()
