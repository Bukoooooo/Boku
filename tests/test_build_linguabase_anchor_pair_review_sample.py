import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.build_linguabase_anchor_pair_review_sample import build


class LinguabaseAnchorPairReviewSampleTests(unittest.TestCase):
    fields = [
        "endpoint_a_casefold", "endpoint_b_casefold", "membership_rows",
        "source_row_ids", "source_membership_refs", "source_membership_records_json",
        "core_membership_rows", "full_membership_rows", "active_morphynet_rows",
        "quarantined_morphynet_rows", "morphynet_evidence_status",
        "boku_both_endpoint_rows", "boku_one_endpoint_rows", "boku_no_endpoint_rows",
        "multiword_endpoint_rows", "affix_like_endpoint_rows",
        "directionality", "relation_semantics", "human_decision", "approved",
    ]

    def row(self, a, b, *, both=0, one=0, none=0, active=0, quarantined=0,
            evidence="no_morphynet_pair_match", multiword=0, affix=0, row_id="row"):
        return {
            "endpoint_a_casefold": a,
            "endpoint_b_casefold": b,
            "membership_rows": "1",
            "source_row_ids": row_id,
            "source_membership_refs": row_id + ":1",
            "source_membership_records_json": json.dumps([{
                "source_row_id": row_id, "relative_position": 1,
                "headword": a, "relative": b, "source_tier": "core",
            }]),
            "core_membership_rows": "1",
            "full_membership_rows": "0",
            "active_morphynet_rows": str(active),
            "quarantined_morphynet_rows": str(quarantined),
            "morphynet_evidence_status": evidence,
            "boku_both_endpoint_rows": str(both),
            "boku_one_endpoint_rows": str(one),
            "boku_no_endpoint_rows": str(none),
            "multiword_endpoint_rows": str(multiword),
            "affix_like_endpoint_rows": str(affix),
            "directionality": "undirected",
            "relation_semantics": "morphological_or_etymological_kin_unspecified",
            "human_decision": "pending",
            "approved": "false",
        }

    def write_input(self, path, rows):
        with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=self.fields, delimiter="\t")
            writer.writeheader()
            writer.writerows(rows)

    def run_build(self, root, rows, suffix, sample_per_stratum=1):
        source = root / f"input-{suffix}.tsv.gz"
        output = root / f"output-{suffix}.tsv.gz"
        summary = root / f"summary-{suffix}.json"
        report = root / f"report-{suffix}.md"
        self.write_input(source, rows)
        build(SimpleNamespace(
            input=source, output=output, summary=summary, report=report,
            seed="fixed-test-seed", sample_per_stratum=sample_per_stratum,
        ))
        with gzip.open(output, "rt", encoding="utf-8", newline="") as stream:
            selected = list(csv.DictReader(stream, delimiter="\t"))
        return selected, json.loads(summary.read_text(encoding="utf-8")), report.read_text(encoding="utf-8")

    def test_samples_only_word_level_p1_p2_pairs_and_preserves_provenance(self):
        rows = [
            self.row("alpha", "beta", both=1, active=1,
                     evidence="active_morphynet_pair_corroboration", row_id="p1-active"),
            self.row("gamma", "delta", both=1,
                     evidence="no_morphynet_pair_match", row_id="p1-none"),
            self.row("epsilon", "zeta", one=1, active=1,
                     evidence="active_morphynet_pair_corroboration", row_id="p2-active"),
            self.row("eta", "theta", one=1, active=1, quarantined=1,
                     evidence="mixed_active_and_quarantined_morphynet_evidence", row_id="p2-mixed"),
            self.row("iota", "kappa", one=1,
                     evidence="no_morphynet_pair_match", row_id="p3"),
            self.row("lambda", "mu", none=1, active=1,
                     evidence="active_morphynet_pair_corroboration", row_id="p4"),
            self.row("multi word", "nu", both=1, active=1,
                     evidence="active_morphynet_pair_corroboration", multiword=1, row_id="multi"),
            self.row("omicron", "suffix-like", both=1, active=1,
                     evidence="active_morphynet_pair_corroboration", affix=1, row_id="affix"),
            self.row("xi", "xi", both=1, evidence="no_morphynet_pair_match", row_id="self"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            selected, summary, report = self.run_build(Path(directory), rows, "sample")
        self.assertEqual(len(selected), 4)
        self.assertEqual({row["review_tier"] for row in selected}, {
            "P1_both_endpoints_in_boku",
            "P2_one_boku_endpoint_active_morphynet",
        })
        self.assertEqual({row["review_stratum"] for row in selected}, {
            "P1_both_endpoints_in_boku__active_morphynet_pair_corroboration",
            "P1_both_endpoints_in_boku__no_morphynet_pair_match",
            "P2_one_boku_endpoint_active_morphynet__active_morphynet_pair_corroboration",
            "P2_one_boku_endpoint_active_morphynet__mixed_active_and_quarantined_morphynet_evidence",
        })
        self.assertTrue(all(row["review_status"] == "pending_human_review" for row in selected))
        self.assertTrue(all(row["human_decision"] == "pending" for row in selected))
        self.assertTrue(all(row["approved"] == "false" for row in selected))
        self.assertTrue(all(row["source_membership_records_json"] for row in selected))
        self.assertEqual(summary["stats"]["multiword_p1_p2_pairs_excluded"], 1)
        self.assertEqual(summary["stats"]["affix_like_p1_p2_pairs_excluded"], 1)
        self.assertEqual(summary["stats"]["non_p1_p2_pairs_excluded"], 2)
        self.assertEqual(summary["stats"]["self_membership_pairs_excluded"], 1)
        self.assertTrue(summary["policy"]["self_membership_pairs_excluded_from_sample"])
        self.assertTrue(summary["policy"]["self_memberships_remain_in_full_queue"])
        self.assertEqual(summary["stats"]["human_approvals"], 0)
        self.assertEqual(len(summary["source"]["sha256"]), 64)
        self.assertEqual(summary["source"]["input_unique_pair_count"], 9)
        self.assertIn("not an approved family graph", report)

    def test_sampling_is_deterministic_across_input_order(self):
        rows = [
            self.row(f"left{i}", f"right{i}", both=1,
                     evidence="no_morphynet_pair_match", row_id=f"row-{i}")
            for i in range(5)
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, _, _ = self.run_build(root, rows, "first", sample_per_stratum=2)
            second, _, _ = self.run_build(root, list(reversed(rows)), "second", sample_per_stratum=2)
        pairs_a = [(row["endpoint_a_casefold"], row["endpoint_b_casefold"]) for row in first]
        pairs_b = [(row["endpoint_a_casefold"], row["endpoint_b_casefold"]) for row in second]
        self.assertEqual(pairs_a, pairs_b)

    def test_duplicate_pair_is_rejected(self):
        row = self.row("alpha", "beta", both=1, evidence="no_morphynet_pair_match")
        duplicate = dict(row, endpoint_a_casefold="BETA", endpoint_b_casefold="ALPHA")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            self.write_input(source, [row, duplicate])
            with self.assertRaisesRegex(ValueError, "Duplicate undirected pair"):
                build(SimpleNamespace(
                    input=source, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))


    def test_morphynet_evidence_status_must_match_counts(self):
        row = self.row("alpha", "beta", both=1, active=1,
                       evidence="no_morphynet_pair_match")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            self.write_input(source, [row])
            with self.assertRaisesRegex(ValueError, "status/count mismatch"):
                build(SimpleNamespace(
                    input=source, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))

    def test_non_pending_or_directional_input_is_rejected(self):
        row = self.row("alpha", "beta", both=1, evidence="no_morphynet_pair_match")
        row["approved"] = "true"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            self.write_input(source, [row])
            with self.assertRaisesRegex(ValueError, "non-pending decision"):
                build(SimpleNamespace(
                    input=source, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))


if __name__ == "__main__":
    unittest.main()
