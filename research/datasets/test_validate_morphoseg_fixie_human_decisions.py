import json
import tempfile
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

from research.datasets.validate_morphoseg_fixie_human_decisions import (
    build_templates, packet_items, validate_all,
)

P1 = "P1_integrity_or_role_label_problem"
P2 = "P2_role_conflict_or_unresolved_alignment"
P3 = "P3_multiple_analyses"
P4 = "P4_surface_segmentation_disagreement"
H1 = "1" * 64
H2 = "2" * 64
H3 = "3" * 64
H4 = "4" * 64


def write_packets(root):
    packets = {
        "integrity-review.json": {
            "priority": P1, "items": [{
                "item_id": H1, "word": "private-word",
                "sources": {
                    "fixie": [{"source_record_sha256": H1}],
                    "morphoseg": [{"source_record_sha256": H2}],
                },
            }],
        },
        "priority-2-review.json": {
            "priority": P2, "items": [{
                "pair_id": H2, "word": "private-word",
                "fixie": {"source_record_sha256": H1},
                "morphoseg": {"source_record_sha256": H2},
            }],
        },
        "priority-3-review.json": {
            "priority": P3, "items": [{
                "item_id": H3, "word": "private-word",
                "sources": {
                    "fixie": [{"source_record_sha256": H1}],
                    "morphoseg": [{"source_record_sha256": H3}],
                },
            }],
        },
        "priority-4-review.json": {
            "priority": P4, "items": [{
                "item_id": H4, "word": "private-word",
                "sources": {
                    "fixie": [{"source_record_sha256": H1}],
                    "morphoseg": [{"source_record_sha256": H4}],
                },
            }],
        },
    }
    for filename, payload in packets.items():
        (root / filename).write_text(json.dumps(payload), encoding="utf-8")


class HumanDecisionValidatorTests(unittest.TestCase):
    def test_four_tier_schema_accepts_valid_p2_and_rejects_missing_priority(self):
        schema_path = Path(__file__).with_name("morphoseg_fixie_human_decision_schema.json")
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        valid = {
            "review_item_id": H2,
            "priority": P2,
            "review_decision": "accept_both_as_alternatives",
            "selected_source_record_hashes": [H1, H2],
            "decision_evidence": "Both analyses have evidence and are retained.",
            "reviewed_by": "reviewer-01",
            "reviewed_at_utc": "2026-12-22T12:00:00Z",
        }
        self.assertEqual(list(validator.iter_errors(valid)), [])
        invalid = dict(valid)
        invalid.pop("priority")
        self.assertTrue(list(validator.iter_errors(invalid)))

    def test_blank_templates_cover_all_four_tiers_without_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_packets(root)
            indexed = packet_items(root)
            output = root / "templates"
            result = build_templates(indexed, output)
            self.assertEqual(len(result), 4)
            for prefix in ("P1", "P2", "P3", "P4"):
                rows = [json.loads(line) for line in
                        (output / f"{prefix}-decisions-template.jsonl").read_text(encoding="utf-8").splitlines()]
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["review_decision"], "")
                self.assertNotIn("word", rows[0])

    def test_empty_or_partial_decisions_are_allowed_and_remain_pending(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_packets(root)
            decisions = root / "decisions"
            decisions.mkdir()
            row = {
                "review_item_id": H2,
                "priority": P2,
                "review_decision": "accept_both_as_alternatives",
                "selected_source_record_hashes": [H1, H2],
                "decision_evidence": "Both source analyses are retained as alternatives.",
                "reviewed_by": "reviewer-01",
                "reviewed_at_utc": "2026-12-22T12:00:00Z",
            }
            (decisions / "P2-decisions.jsonl").write_text(json.dumps(row) + "\\n", encoding="utf-8")
            summary = validate_all(root, decisions)
            self.assertTrue(summary["valid"])
            self.assertEqual(summary["review_queue_items"], 4)
            self.assertEqual(summary["valid_decisions"], 1)
            self.assertEqual(summary["pending"], 3)

    def test_rejects_unknown_ids_duplicate_decisions_and_bad_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_packets(root)
            decisions = root / "decisions"
            decisions.mkdir()
            row = {
                "review_item_id": H2,
                "priority": P2,
                "review_decision": "accept_fixie",
                "selected_source_record_hashes": [H2],
                "decision_evidence": "",
                "reviewed_by": "reviewer-01",
                "reviewed_at_utc": "not-a-date",
            }
            text = json.dumps(row)
            (decisions / "P2-decisions.jsonl").write_text(text + "\\n" + text + "\\n", encoding="utf-8")
            summary = validate_all(root, decisions)
            self.assertFalse(summary["valid"])
            self.assertTrue(any("duplicate decision" in error for error in summary["errors"]))
            self.assertTrue(any("decision_evidence" in error for error in summary["errors"]))
            self.assertTrue(any("reviewed_at_utc" in error for error in summary["errors"]))

    def test_rejects_source_hash_from_wrong_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_packets(root)
            decisions = root / "decisions"
            decisions.mkdir()
            row = {
                "review_item_id": H2,
                "priority": P2,
                "review_decision": "accept_fixie",
                "selected_source_record_hashes": [H2],
                "decision_evidence": "Checked the record.",
                "reviewed_by": "reviewer-01",
                "reviewed_at_utc": "2026-12-22T12:00:00Z",
            }
            (decisions / "P2-decisions.jsonl").write_text(json.dumps(row) + "\\n", encoding="utf-8")
            summary = validate_all(root, decisions)
            self.assertFalse(summary["valid"])
            self.assertTrue(any("only Fixie source hashes" in error for error in summary["errors"]))


if __name__ == "__main__":
    unittest.main()
