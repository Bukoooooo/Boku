import csv
import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_linguabase_word_families import digest_pair


class LinguabaseFamilyAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.families = self.root / "families.tsv.gz"
        self.vocabulary = self.root / "vocabulary.tsv.gz"
        self.graph = self.root / "graph.json"
        self.boku_vocabulary = self.root / "boku-vocabulary.json"
        self.boku_vocabulary.write_text(json.dumps([["act", 1], ["acting", 2], ["activity", 3]]), encoding="utf-8")
        self.output = self.root / "memberships.tsv.gz"
        self.summary = self.root / "summary.json"
        self.report = self.root / "report.md"
        with gzip.open(self.families, "wt", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["word", "relatives"], delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerow({"word": "act", "relatives": "action|acting|act|New York"})
            w.writerow({"word": "action", "relatives": "act|activity"})
            w.writerow({"word": "-able", "relatives": "able|readable"})
        with gzip.open(self.vocabulary, "wt", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["word", "in_core", "is_mwe"], delimiter="\t", lineterminator="\n")
            w.writeheader()
            for word, core, mwe in [("act", True, False), ("action", True, False), ("acting", True, False),
                                    ("New York", False, True), ("able", True, False), ("readable", True, False),
                                    ("activity", True, False)]:
                w.writerow({"word": word, "in_core": str(core).lower(), "is_mwe": str(mwe).lower()})
        graph = {
            "nodes": [
                {"lemma": "act", "boku_status": "in_boku_vocabulary", "placeholder": False},
                {"lemma": "action", "boku_status": "source_attested_not_in_boku", "placeholder": False},
                {"lemma": "acting", "boku_status": "in_boku_vocabulary", "placeholder": False},
            ],
            "edges": [
                {"source_lemma": "act", "target_lemma": "action", "partition_status": "connected"},
                {"source_lemma": "action", "target_lemma": "act", "partition_status": "cross_cluster_review"},
            ],
        }
        self.graph.write_text(json.dumps(graph), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_audit(self):
        subprocess.run([
            sys.executable, str(Path(__file__).resolve().parents[1] / "scripts" / "audit_linguabase_word_families.py"),
            "--families", str(self.families), "--vocabulary", str(self.vocabulary), "--graph", str(self.graph), "--boku-vocabulary", str(self.boku_vocabulary),
            "--source-revision", "fixture-revision", "--output", str(self.output),
            "--summary", str(self.summary), "--report", str(self.report),
        ], check=True)

    def test_pair_digest_is_case_insensitive_and_undirected(self):
        self.assertEqual(digest_pair("Act", "Action"), digest_pair("action", "act"))

    def test_exports_review_only_memberships_with_source_row_provenance(self):
        self.run_audit()
        with gzip.open(self.output, "rt", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        self.assertEqual(len(rows), 8)
        self.assertEqual(rows[0]["source_row_id"], "Linguabase:v1.1:core:2")
        self.assertEqual(rows[0]["candidate_relation_type"], "morphological_or_etymological_kin_unspecified")
        self.assertEqual(rows[0]["directionality"], "undirected")
        self.assertEqual(rows[0]["approved"], "false")
        self.assertEqual(rows[0]["morphynet_pair_status"], "present_as_active_and_quarantined_morphynet_edges")
        self.assertEqual(rows[0]["morphynet_direction"], "headword_to_relative")
        self.assertEqual(rows[0]["morphynet_quarantined_direction"], "relative_to_headword")
        self.assertEqual(rows[3]["relative_is_multiword"], "true")
        self.assertEqual(rows[6]["headword_affix_like"], "true")
        self.assertEqual(rows[5]["relative_in_boku"], "true")

    def test_summary_records_duplicates_overlap_and_zero_approvals(self):
        self.run_audit()
        data = json.loads(self.summary.read_text(encoding="utf-8"))
        self.assertEqual(data["schema_version"], 2)
        self.assertTrue(data["policy"]["active_and_quarantined_morphynet_matches_preserved_separately"])
        self.assertTrue(data["policy"]["quarantined_directions_excluded_from_active_direction_counts"])
        self.assertEqual(data["source"]["revision"], "fixture-revision")
        self.assertEqual(data["stats"]["family_rows"], 3)
        self.assertEqual(data["stats"]["memberships"], 8)
        self.assertEqual(data["stats"]["memberships_with_active_morphynet_pair"], 2)
        self.assertEqual(data["stats"]["memberships_with_quarantined_morphynet_pair"], 2)
        self.assertEqual(data["stats"]["memberships_with_both_active_and_quarantined_morphynet_pairs"], 2)
        self.assertEqual(data["stats"]["memberships_with_both_endpoints_in_boku"], 2)
        self.assertEqual(data["stats"]["boku_vocabulary_unique_word_count"], 3)
        self.assertTrue(data["policy"]["boku_membership_uses_canonical_vocabulary_not_candidate_graph"])
        self.assertEqual(data["stats"]["self_memberships"], 1)
        self.assertEqual(data["stats"]["human_approvals"], 0)
        self.assertEqual(data["stats"]["production_approvals"], 0)


if __name__ == "__main__":
    unittest.main()
