from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from research.datasets.inspect_repeated_payload_rows import (
    ETYMOLOGY_COLUMNS,
    SOURCES,
    assemble_private_packet,
    collect_repeated_groups,
    etymology_record_hash,
    public_summary,
    resolve_etymology_rows,
    resolve_unimorph_rows,
    select_groups,
    sha256_text,
)


def assertion(dataset_id, locator, source_hash, *, version="v1", subject="sense",
              object_form="nonsense", kind="inflection", source_file=None):
    return {
        "assertion_kind": kind,
        "subject": {
            "form": subject, "normalized_form": subject.casefold(),
            "language": "en", "source_pos": ["N"], "boku_pos": ["noun"],
        },
        "object": {
            "form": object_form, "normalized_form": object_form.casefold(),
            "language": "en", "source_pos": ["N"], "boku_pos": ["noun"],
        },
        "relation": {"relation_type": "unimorph_inflection", "direction": "subject_to_object"},
        "validation": {"status": "candidate"},
        "source": {
            "dataset_id": dataset_id,
            "dataset_version": version,
            "source_file": source_file or SOURCES[dataset_id]["source_file"],
            "source_record_locator": locator,
            "source_record_hash": source_hash,
        },
    }


class RepeatedPayloadRowReviewTests(unittest.TestCase):
    def test_collects_only_same_edge_same_payload_repetitions(self):
        payload = "same raw source row"
        digest = sha256_text(payload)
        rows = [
            assertion("unimorph", "row:1", digest),
            assertion("unimorph", "row:2", digest),
            assertion("unimorph", "row:3", sha256_text("different payload"),
                      subject="other", object_form="different"),
            assertion("etymology_db", "row:4", digest, kind="etymology"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "assertions.jsonl"
            path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
            groups = collect_repeated_groups([str(path)])
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0]["dataset_id"], "unimorph")
        self.assertEqual(groups[0]["multiplicity"], 2)
        self.assertEqual(groups[0]["locators"], ["row:1", "row:2"])

    def test_selects_deterministically_and_includes_high_multiplicity_groups(self):
        groups = []
        for index in range(10):
            groups.append({
                "dataset_id": "unimorph", "edge_id": f"edge-{index}",
                "source_record_hash": f"hash-{index}", "multiplicity": 2,
                "locators": ["row:1", "row:2"],
            })
        groups.append({
            "dataset_id": "unimorph", "edge_id": "edge-triplicate",
            "source_record_hash": "hash-triplicate", "multiplicity": 3,
            "locators": ["row:3", "row:4", "row:5"],
        })
        first = select_groups(groups, 5)
        second = select_groups(groups, 5)
        self.assertEqual(first, second)
        self.assertTrue(any(item["multiplicity"] == 3 for item in first))

    def test_resolves_unimorph_rows_and_verifies_exact_source_hash(self):
        rows = ["sense\tnonsense\tN:N", "senseful\tsensefully\tN:ADV"]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "eng"
            path.write_text("\n".join(rows) + "\n", encoding="utf-8")
            digest = sha256_text(rows[0])
            groups = [{
                "dataset_id": "unimorph",
                "source_record_hash": digest,
                "locators": ["row:1"],
            }]
            found = resolve_unimorph_rows(str(path), groups)
        self.assertEqual(found[1]["record"]["lemma"], "sense")
        self.assertEqual(found[1]["raw_tsv"], rows[0])

    def test_unimorph_hash_mismatch_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "eng"
            path.write_text("sense\tnonsense\tN:N\n", encoding="utf-8")
            groups = [{
                "dataset_id": "unimorph",
                "source_record_hash": "0" * 64,
                "locators": ["row:1"],
            }]
            with self.assertRaisesRegex(ValueError, "failed its pinned source-record hash"):
                resolve_unimorph_rows(str(path), groups)

    def test_resolves_etymology_parquet_row_and_verifies_hash(self):
        record = {
            "term_id": "1", "lang": "English", "term": "sense",
            "reltype": "derived_from", "related_term_id": "2",
            "related_lang": "English", "related_term": "nonsense",
            "position": 1, "group_tag": None, "parent_tag": None,
            "parent_position": None,
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "source.parquet"
            table = pa.Table.from_pylist([record], schema=pa.schema([
                (name, pa.string()) for name in ETYMOLOGY_COLUMNS
            ]))
            pq.write_table(table, path)
            groups = [{
                "dataset_id": "etymology_db",
                "source_record_hash": etymology_record_hash(record),
                "locators": ["row:1"],
            }]
            found = resolve_etymology_rows(str(path), groups)
        self.assertEqual(found[1]["record"]["term"], "sense")

    def test_public_summary_contains_aggregate_counts_only(self):
        groups = [{
            "dataset_id": "unimorph", "multiplicity": 2,
            "edge_id": "private-edge-hash", "source_record_hash": "private-row-hash",
            "locators": ["row:1", "row:2"],
        }]
        summary = public_summary(groups, groups, verified_rows=2)
        rendered = json.dumps(summary)
        for forbidden in ("private-edge-hash", "private-row-hash", "row:1", "sense"):
            self.assertNotIn(forbidden, rendered)
        self.assertFalse(summary["raw_lexical_values_in_public_report"])
        self.assertFalse(summary["source_hashes_or_row_locators_in_public_report"])

    def test_private_packet_retains_source_records_for_human_review(self):
        groups = [{
            "dataset_id": "unimorph", "dataset_version": "v1",
            "source_file": SOURCES["unimorph"]["source_file"],
            "edge_id": "private-edge", "source_record_hash": "private-hash",
            "multiplicity": 2, "locators": ["row:1", "row:2"],
        }]
        rows = {
            1: {"source_record_locator": "row:1", "record": {"lemma": "sense"}},
            2: {"source_record_locator": "row:2", "record": {"lemma": "sense"}},
        }
        packet = assemble_private_packet(groups, rows, {})
        self.assertEqual(packet["groups"][0]["review_status"], "needs_review")
        self.assertIsNone(packet["groups"][0]["decision"])
        self.assertEqual(len(packet["groups"][0]["source_records"]), 2)


if __name__ == "__main__":
    unittest.main()
