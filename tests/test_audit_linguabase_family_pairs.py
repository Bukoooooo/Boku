import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.audit_linguabase_family_pairs import audit, ACTIVE, QUARANTINED


class LinguabaseFamilyPairAuditTests(unittest.TestCase):
    def test_groups_undirected_pairs_and_preserves_provenance_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.tsv.gz"
            output = root / "pairs.tsv.gz"
            summary = root / "summary.json"
            report = root / "report.md"
            fields = [
                "headword", "relative", "source_row_id", "relative_position", "source_tier",
                "morphynet_pair_status", "morphynet_direction", "morphynet_quarantined_direction", "headword_in_boku", "relative_in_boku",
                "headword_is_multiword", "relative_is_multiword",
                "headword_affix_like", "relative_affix_like",
            ]
            rows = [
                ["Separate", "separately", "row-1", "1", "core", ACTIVE, "headword_to_relative", "no_directed_pair_match", "true", "false", "false", "false", "false", "false"],
                ["SEPARATELY", "separate", "row-2", "2", "full", QUARANTINED, "no_directed_pair_match", "relative_to_headword", "false", "true", "false", "false", "false", "false"],
                ["cat", "cats", "row-3", "1", "core", "no_morphynet_pair_match", "no_directed_pair_match", "no_directed_pair_match", "true", "false", "false", "false", "false", "false"],
            ]
            with gzip.open(source, "wt", encoding="utf-8", newline="") as fh:
                writer = csv.writer(fh, delimiter="\t")
                writer.writerow(fields)
                writer.writerows(rows)
            audit(SimpleNamespace(input=source, output=output, summary=summary, report=report))
            with gzip.open(output, "rt", encoding="utf-8", newline="") as fh:
                result = list(csv.DictReader(fh, delimiter="\t"))
            self.assertEqual(len(result), 2)
            pair = next(row for row in result if row["endpoint_a_casefold"] == "separate")
            self.assertEqual(pair["endpoint_b_casefold"], "separately")
            self.assertEqual(pair["membership_rows"], "2")
            self.assertEqual(pair["source_row_ids"], "row-1|row-2")
            self.assertEqual(pair["source_membership_refs"], "row-1:1|row-2:2")
            membership_records = json.loads(pair["source_membership_records_json"])
            self.assertEqual(membership_records, [
                {"source_row_id": "row-1", "relative_position": 1, "headword": "Separate",
                 "relative": "separately", "source_tier": "core", "morphynet_pair_status": ACTIVE,
                 "morphynet_active_direction": "headword_to_relative",
                 "morphynet_quarantined_direction": "no_directed_pair_match"},
                {"source_row_id": "row-2", "relative_position": 2, "headword": "SEPARATELY",
                 "relative": "separate", "source_tier": "full", "morphynet_pair_status": QUARANTINED,
                 "morphynet_active_direction": "no_directed_pair_match",
                 "morphynet_quarantined_direction": "relative_to_headword"},
            ])
            self.assertEqual(pair["morphynet_evidence_status"], "mixed_active_and_quarantined_morphynet_evidence")
            self.assertEqual(pair["directionality"], "undirected")
            self.assertEqual(pair["source_oriented_morphynet_headword_to_relative_rows"], "1")
            self.assertEqual(pair["source_oriented_morphynet_relative_to_headword_rows"], "0")
            self.assertEqual(pair["source_oriented_quarantined_morphynet_relative_to_headword_rows"], "1")
            self.assertEqual(pair["human_decision"], "pending")
            self.assertEqual(pair["approved"], "false")
            stats = json.loads(summary.read_text(encoding="utf-8"))["stats"]
            self.assertEqual(stats["source_membership_rows"], 3)
            self.assertEqual(stats["source_row_id_entries_exported"], 3)
            self.assertEqual(stats["source_membership_reference_entries_exported"], 3)
            self.assertEqual(stats["source_membership_records_exported"], 3)
            self.assertEqual(stats["unique_undirected_pairs"], 2)
            self.assertEqual(stats["duplicate_membership_rows"], 1)
            self.assertEqual(stats["human_approvals"], 0)
            self.assertEqual(stats["pairs_with_any_directed_morphynet_match"], 1)
            self.assertEqual(stats["pairs_with_any_quarantined_directed_morphynet_match"], 1)

    def test_rejects_duplicate_source_membership_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.tsv.gz"
            fields = [
                "headword", "relative", "source_row_id", "relative_position", "source_tier",
                "morphynet_pair_status", "morphynet_direction", "morphynet_quarantined_direction", "headword_in_boku", "relative_in_boku",
                "headword_is_multiword", "relative_is_multiword",
                "headword_affix_like", "relative_affix_like",
            ]
            base = ["word", "words", "same-row", "1", "core", "no_morphynet_pair_match",
                    "no_directed_pair_match", "no_directed_pair_match", "no_directed_pair_match", "false", "false", "false", "false", "false", "false"]
            duplicate = ["word", "worded", "same-row", "1", "core", "no_morphynet_pair_match",
                         "no_directed_pair_match", "false", "false", "false", "false", "false", "false"]
            with gzip.open(source, "wt", encoding="utf-8", newline="") as fh:
                writer = csv.writer(fh, delimiter="\t")
                writer.writerow(fields)
                writer.writerows([base, duplicate])
            with self.assertRaisesRegex(ValueError, "Duplicate source membership identity"):
                audit(SimpleNamespace(
                    input=source, output=root / "pairs.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                ))


if __name__ == "__main__":
    unittest.main()
