import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.join_linguabase_pairs_oewn_evidence import run


class LinguabaseOEWNEvidenceJoinTests(unittest.TestCase):
    def test_exact_pair_join_preserves_oewn_direction_and_pending_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pairs, relations = root / "pairs.tsv.gz", root / "relations.tsv.gz"
            output, summary, report = root / "out.tsv.gz", root / "summary.json", root / "report.md"
            with gzip.open(pairs, "wt", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=[
                    "endpoint_a_casefold", "endpoint_b_casefold", "directionality", "human_decision", "approved"
                ], delimiter="\t")
                writer.writeheader()
                writer.writerow({"endpoint_a_casefold":"separate","endpoint_b_casefold":"separately","directionality":"undirected","human_decision":"pending","approved":"false"})
                writer.writerow({"endpoint_a_casefold":"cat","endpoint_b_casefold":"cats","directionality":"undirected","human_decision":"pending","approved":"false"})
                writer.writerow({"endpoint_a_casefold":"same","endpoint_b_casefold":"same","directionality":"undirected","human_decision":"pending","approved":"false"})
            with gzip.open(relations, "wt", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=[
                    "source_lemma","target_lemma","relation_type","source_sense_id","target_sense_id","target_resolved"
                ], delimiter="\t")
                writer.writeheader()
                writer.writerow({"source_lemma":"separate","target_lemma":"separately","relation_type":"derivation","source_sense_id":"s1","target_sense_id":"s2","target_resolved":"true"})
                writer.writerow({"source_lemma":"separately","target_lemma":"separate","relation_type":"pertainym","source_sense_id":"s3","target_sense_id":"s4","target_resolved":"true"})
                writer.writerow({"source_lemma":"cat","target_lemma":"cats","relation_type":"participle","source_sense_id":"s5","target_sense_id":"s6","target_resolved":"false"})
                writer.writerow({"source_lemma":"same","target_lemma":"same","relation_type":"derivation","source_sense_id":"s7","target_sense_id":"s8","target_resolved":"true"})
            run(SimpleNamespace(pairs=pairs, relations=relations, output=output, summary=summary, report=report))
            with gzip.open(output, "rt", encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh, delimiter="\t"))
            self.assertEqual(rows[0]["oewn_exact_derivation_rows"], "1")
            self.assertEqual(rows[0]["oewn_exact_pertainym_rows"], "1")
            self.assertEqual(rows[0]["oewn_derivation_a_to_b_rows"], "1")
            self.assertEqual(rows[0]["oewn_derivation_b_to_a_rows"], "0")
            self.assertEqual(rows[0]["directionality"], "undirected")
            self.assertEqual(rows[0]["human_decision"], "pending")
            self.assertEqual(rows[0]["oewn_evidence_approved"], "false")
            self.assertEqual(rows[1]["oewn_exact_relation_evidence_status"], "no_exact_oewn_sense_relation_match")
            self.assertEqual(rows[2]["oewn_exact_derivation_rows"], "1")
            self.assertEqual(rows[2]["oewn_derivation_a_to_b_rows"], "0")
            self.assertEqual(rows[2]["oewn_derivation_b_to_a_rows"], "0")
            self.assertEqual(rows[2]["oewn_derivation_self_pair_rows"], "1")
            self.assertEqual(rows[2]["directionality"], "undirected")
            stats = json.loads(summary.read_text(encoding="utf-8"))["stats"]
            self.assertEqual(stats["pairs_exported"], 3)
            self.assertEqual(stats["exact_oewn_sense_relation_match"], 2)
            self.assertEqual(stats["no_exact_oewn_sense_relation_match"], 1)
            self.assertEqual(stats["matched_oewn_sense_relation_rows"], 3)
            self.assertEqual(stats["matched_oewn_derivation_rows"], 2)
            self.assertEqual(stats["matched_oewn_derivation_self_pair_rows"], 1)
            self.assertEqual(stats["matched_oewn_pertainym_rows"], 1)
            self.assertEqual(stats["matched_oewn_derivation_a_to_b_rows"], 1)
            self.assertEqual(stats["matched_oewn_derivation_b_to_a_rows"], 0)
            self.assertEqual(stats["pairs_with_oewn_derivation_evidence"], 2)
            self.assertEqual(stats["pairs_with_oewn_pertainym_evidence"], 1)
            self.assertEqual(stats["pairs_with_oewn_participle_evidence"], 0)
            self.assertEqual(stats["pairs_with_oewn_other_relation_evidence"], 0)
            self.assertEqual(stats["pairs_with_oewn_derivation_both_directions"], 0)
            self.assertEqual(stats["pairs_with_oewn_derivation_a_to_b_only"], 1)
            self.assertEqual(stats["pairs_with_oewn_derivation_b_to_a_only"], 0)
            self.assertEqual(stats["human_approvals"], 0)
            self.assertTrue(json.loads(summary.read_text(encoding="utf-8"))["policy"]["oewn_same_lemma_derivation_rows_separated_from_directional_counts"])


if __name__ == "__main__":
    unittest.main()
