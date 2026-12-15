import json
import tempfile
import unittest
from pathlib import Path

from research.datasets.flatten_relation_review_queue import flatten_relation_queue, write_jsonl_exclusive
from research.datasets.source_snapshot_identity import TRANSFORMATION_ID


REVISION = "a" * 40
HASH_A = "1" * 64
HASH_B = "2" * 64
GROUP = "3" * 64


def fixtures():
    lineage = {
        "source_revision": REVISION,
        "morphynet": {"path": "MorphyNet/MorphyNet/eng.derivational.v1.tsv"},
        "unimorph_derivations": {"path": "UniMorph/eng-master/eng.derivations.tsv"},
        "fixie_derivations": {"path": "Fixie/english-segmentations.csv"},
    }
    queue = {
        "source_revision": REVISION,
        "items": [{
            "pair_hash": GROUP,
            "reason_codes": ["cross_source_derivation", "insufficient_context"],
            "status": "needs_review",
            "sources": {
                "morphynet": {
                    "row_locators": ["row:12"],
                    "source_record_hashes": [HASH_A],
                },
                "unimorph": {
                    "row_locators": ["row:34"],
                    "source_record_hashes": [HASH_B],
                },
            },
        }],
    }
    return lineage, queue


class FlattenRelationQueueTests(unittest.TestCase):

    def test_attaches_pinned_snapshot_digest_to_each_source_row(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["fixie"] = {
            "row_locators": ["row:56"], "source_record_hashes": [HASH_A],
        }
        records, summary = flatten_relation_queue(
            lineage, queue,
            {"morphynet": "a" * 64, "unimorph": "b" * 64, "fixie": "c" * 64},
            {"morphynet": "a" * 40, "unimorph": "a" * 40, "fixie": "a" * 40},
        )
        self.assertEqual(len(records), summary["source_row_review_records"])
        self.assertEqual({row["source_snapshot_sha256"] for row in records},
                         {"a" * 64, "b" * 64, "c" * 64})
        self.assertTrue(all(row["transformation_id"] == TRANSFORMATION_ID for row in records))


    def test_dataset_version_must_match_pinned_manifest(self):
        lineage, queue = fixtures()
        with self.assertRaisesRegex(ValueError, "does not match pinned dataset version"):
            flatten_relation_queue(
                lineage, queue,
                {"morphynet": "a" * 64, "unimorph": "b" * 64},
                {"morphynet": "other-version", "unimorph": "a" * 40},
            )

    def test_missing_snapshot_digest_for_source_fails_closed(self):
        lineage, queue = fixtures()
        with self.assertRaisesRegex(ValueError, "no pinned source snapshot digest"):
            flatten_relation_queue(lineage, queue, {"morphynet": "a" * 64})

    def test_flattens_each_source_row_and_preserves_group_hash(self):
        lineage, queue = fixtures()
        records, summary = flatten_relation_queue(lineage, queue)
        self.assertEqual(len(records), 2)
        self.assertEqual({item["dataset_id"] for item in records}, {"morphynet", "unimorph"})
        self.assertEqual({item["review_group_hash"] for item in records}, {GROUP})
        self.assertEqual({item["dataset_version"] for item in records}, {REVISION})
        self.assertEqual(summary["pair_review_items"], 1)
        self.assertEqual(summary["source_row_review_records"], 2)
        self.assertEqual(summary["multi_source_pair_items"], 1)
        self.assertFalse(summary["raw_lexical_fields_exported"])
        self.assertTrue(all(item["status"] == "needs_review" for item in records))

    def test_maps_all_three_sources(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["fixie"] = {
            "row_locators": ["row:56"],
            "source_record_hashes": [HASH_A],
        }
        records, summary = flatten_relation_queue(lineage, queue)
        self.assertEqual(len(records), 3)
        self.assertEqual(summary["source_row_records_by_dataset"], {"fixie": 1, "morphynet": 1, "unimorph": 1})

    def test_rejects_revision_mismatch(self):
        lineage, queue = fixtures()
        queue["source_revision"] = "b" * 40
        with self.assertRaisesRegex(ValueError, "do not match"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_unknown_source(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["unknown"] = {
            "row_locators": ["row:1"],
            "source_record_hashes": [HASH_A],
        }
        with self.assertRaisesRegex(ValueError, "unknown sources"):
            flatten_relation_queue(lineage, queue)

    def test_empty_optional_source_entry_is_ignored_for_group_count(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["unimorph"]["row_locators"] = []
        queue["items"][0]["sources"]["unimorph"]["source_record_hashes"] = []
        records, summary = flatten_relation_queue(lineage, queue)
        self.assertEqual(len(records), 1)
        self.assertEqual(summary["multi_source_pair_items"], 0)
        self.assertEqual(summary["source_row_records_by_dataset"], {"morphynet": 1})

    def test_pair_with_only_empty_source_entries_is_rejected(self):
        lineage, queue = fixtures()
        for meta in queue["items"][0]["sources"].values():
            meta["row_locators"] = []
            meta["source_record_hashes"] = []
        with self.assertRaisesRegex(ValueError, "no source-row locators"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_locator_hash_length_mismatch(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["morphynet"]["source_record_hashes"] = []
        with self.assertRaisesRegex(ValueError, "mismatched"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_invalid_pair_hash(self):
        lineage, queue = fixtures()
        queue["items"][0]["pair_hash"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "pair_hash"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_invalid_source_hash(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["morphynet"]["source_record_hashes"] = ["bad"]
        with self.assertRaisesRegex(ValueError, "source hash"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_invalid_row_locator(self):
        lineage, queue = fixtures()
        queue["items"][0]["sources"]["morphynet"]["row_locators"] = ["row:0"]
        with self.assertRaisesRegex(ValueError, "row locator"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_duplicate_source_row_identity(self):
        lineage, queue = fixtures()
        queue["items"].append({
            "pair_hash": "4" * 64,
            "reason_codes": ["other_reason"],
            "status": "needs_review",
            "sources": {
                "morphynet": {
                    "row_locators": ["row:12"],
                    "source_record_hashes": [HASH_A],
                },
            },
        })
        with self.assertRaisesRegex(ValueError, "duplicate source-row identity"):
            flatten_relation_queue(lineage, queue)

    def test_rejects_unexpected_payload_fields(self):
        lineage, queue = fixtures()
        queue["items"][0]["word"] = "private lexical payload"
        with self.assertRaisesRegex(ValueError, "unexpected or missing fields"):
            flatten_relation_queue(lineage, queue)

    def test_output_is_jsonl_and_exclusive(self):
        lineage, queue = fixtures()
        records, _ = flatten_relation_queue(lineage, queue)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            lineage_path = root / "lineage.json"
            queue_path = root / "queue.json"
            output_path = root / "private-queue.jsonl"
            lineage_path.write_text(json.dumps(lineage), encoding="utf-8")
            queue_path.write_text(json.dumps(queue), encoding="utf-8")
            written = write_jsonl_exclusive(output_path, records, [lineage_path, queue_path])
            parsed = [json.loads(line) for line in written.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(parsed, records)
            with self.assertRaises(FileExistsError):
                write_jsonl_exclusive(output_path, records, [lineage_path, queue_path])
            with self.assertRaises(ValueError):
                write_jsonl_exclusive(lineage_path, records, [lineage_path, queue_path])

    def test_rejects_malformed_source_path(self):
        lineage, queue = fixtures()
        lineage["morphynet"]["path"] = "../private.tsv"
        with self.assertRaisesRegex(ValueError, "safe relative path"):
            flatten_relation_queue(lineage, queue)


    def test_rejects_unexpected_top_level_queue_fields(self):
        lineage, queue = fixtures()
        queue["private_word_list"] = ["not-exported"]
        with self.assertRaisesRegex(ValueError, "unexpected top-level fields"):
            flatten_relation_queue(lineage, queue)

    def test_load_json_rejects_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"
            path.write_text('{"source_revision":"a","source_revision":"b"}', encoding="utf-8")
            from research.datasets.flatten_relation_review_queue import load_json
            with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
                load_json(path)

    def test_output_symlink_is_rejected(self):
        lineage, queue = fixtures()
        records, _ = flatten_relation_queue(lineage, queue)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target.jsonl"
            target.write_text("keep", encoding="utf-8")
            link = root / "link.jsonl"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are unavailable on this filesystem")
            with self.assertRaisesRegex(ValueError, "symlink output path"):
                write_jsonl_exclusive(link, records, [])
            self.assertEqual(target.read_text(encoding="utf-8"), "keep")


if __name__ == "__main__":
    unittest.main()
