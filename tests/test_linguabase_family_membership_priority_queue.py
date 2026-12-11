import csv
import gzip
import json
import tempfile
import unittest
from types import SimpleNamespace
from pathlib import Path

from scripts.build_linguabase_family_membership_priority_queue import build_queue, pair_key, priority_for


FIELDS = [
    "source_dataset", "source_revision", "source_tier", "source_row_number",
    "source_row_id", "relative_position", "headword", "relative",
    "headword_in_vocabulary", "relative_in_vocabulary", "headword_in_core_vocabulary",
    "relative_in_core_vocabulary", "headword_is_multiword", "relative_is_multiword",
    "headword_affix_like", "relative_affix_like", "headword_in_boku",
    "relative_in_boku", "morphynet_pair_status", "morphynet_direction", "morphynet_quarantined_direction",
    "candidate_relation_type", "directionality", "human_decision", "approved",
]


def row(row_id, head, relative, left=False, right=False, status="no_morphynet_pair_match",
        left_mwe=False, right_mwe=False, left_affix=False, right_affix=False):
    values = {field: "" for field in FIELDS}
    values.update({
        "source_dataset": "Linguabase",
        "source_revision": "test",
        "source_tier": "core",
        "source_row_number": row_id,
        "source_row_id": row_id,
        "relative_position": "1",
        "headword": head,
        "relative": relative,
        "headword_in_vocabulary": "true",
        "relative_in_vocabulary": "true",
        "headword_in_core_vocabulary": "true",
        "relative_in_core_vocabulary": "true",
        "headword_is_multiword": str(left_mwe).lower(),
        "relative_is_multiword": str(right_mwe).lower(),
        "headword_affix_like": str(left_affix).lower(),
        "relative_affix_like": str(right_affix).lower(),
        "headword_in_boku": str(left).lower(),
        "relative_in_boku": str(right).lower(),
        "morphynet_pair_status": status,
        "morphynet_direction": "no_directed_pair_match",
        "morphynet_quarantined_direction": "no_directed_pair_match",
        "candidate_relation_type": "morphological_or_etymological_kin_unspecified",
        "directionality": "undirected",
        "human_decision": "pending",
        "approved": "false",
    })
    return values


class FamilyMembershipPriorityQueueTests(unittest.TestCase):
    def test_pair_key_is_undirected_and_casefolded(self):
        self.assertEqual(pair_key({"headword": "Necessary", "relative": "NECESSITY"}),
                         pair_key({"headword": "necessity", "relative": "necessary"}))

    def test_priority_tiers(self):
        self.assertEqual(priority_for(row("1", "a", "b", True, True))[0],
                         "P1_both_endpoints_in_boku")
        self.assertEqual(priority_for(row("2", "a", "b", True, False,
                                          "corroborated_by_active_morphynet_edge"))[0],
                         "P2_one_boku_endpoint_active_morphynet")
        self.assertEqual(priority_for(row("3", "a", "b", True, False))[0],
                         "P3_one_boku_endpoint_no_active_morphynet")
        self.assertEqual(priority_for(row("4", "a", "b", False, False,
                                          "corroborated_by_active_morphynet_edge"))[0],
                         "P4_no_boku_endpoint_active_morphynet")
        self.assertEqual(priority_for(row("5", "a", "b", False, False))[0],
                         "P5_no_boku_endpoint_no_active_morphynet")
        self.assertEqual(priority_for(row("6", "a", "b", True, False,
                                          "present_as_active_and_quarantined_morphynet_edges"))[0],
                         "P2_one_boku_endpoint_active_morphynet")
        self.assertEqual(priority_for(row("7", "a", "b", False, False,
                                          "present_as_active_and_quarantined_morphynet_edges"))[0],
                         "P4_no_boku_endpoint_active_morphynet")

    def test_build_preserves_rows_and_provenance_and_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "in.tsv.gz"
            output = root / "out.tsv.gz"
            summary = root / "summary.json"
            report = root / "report.md"
            rows = [
                row("1", "Necessary", "necessity", True, False,
                    "corroborated_by_active_morphynet_edge", right_affix=True),
                row("2", "necessity", "necessary", True, False,
                    "corroborated_by_active_morphynet_edge", right_mwe=True),
                row("3", "develop", "redevelop", False, False,
                    "present_only_as_quarantined_morphynet_edge"),
                row("4", "act", "action", True, False,
                    "present_as_active_and_quarantined_morphynet_edges"),
            ]
            with gzip.open(source, "wt", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=FIELDS, delimiter="\t",
                                        lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)

            args = SimpleNamespace(input=source, output=output, summary=summary, report=report)
            build_queue(args)
            with gzip.open(output, "rt", encoding="utf-8", newline="") as stream:
                result = list(csv.DictReader(stream, delimiter="\t"))
            self.assertEqual(len(result), 4)
            self.assertEqual([item["source_row_id"] for item in result], ["1", "2", "3", "4"])
            self.assertEqual(result[0]["undirected_pair_membership_count"], "2")
            self.assertEqual(result[1]["undirected_pair_membership_count"], "2")
            self.assertEqual(result[0]["has_affix_like_endpoint"], "true")
            self.assertEqual(result[1]["requires_multiword_review"], "true")
            self.assertEqual(result[2]["has_quarantined_morphynet_match"], "true")
            self.assertEqual(result[3]["has_active_morphynet_corroboration"], "true")
            self.assertEqual(result[3]["has_quarantined_morphynet_match"], "true")
            data = json.loads(summary.read_text(encoding="utf-8"))
            self.assertEqual(data["schema_version"], 2)
            self.assertTrue(data["policy"]["mixed_active_and_quarantined_matches_flag_both"])
            self.assertEqual(data["stats"]["source_membership_rows"], 4)
            self.assertEqual(data["stats"]["unique_undirected_pairs"], 3)
            self.assertEqual(data["stats"]["duplicate_pair_membership_rows"], 1)
            self.assertEqual(data["stats"]["human_approvals"], 0)
            self.assertTrue(data["policy"]["relations_remain_undirected"])


if __name__ == "__main__":
    unittest.main()
