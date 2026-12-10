import csv
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from enrich_family_boundary_proposals_oewn import build


def write_tsv(path, rows, fields):
    with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


class OewnBoundaryEvidenceTests(unittest.TestCase):
    def test_exact_pos_and_direct_relation_are_evidence_not_approval(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            entries, synsets, relations = td / "e.tsv.gz", td / "s.tsv.gz", td / "r.tsv.gz"
            entry_fields = ["lemma", "entry_id", "pos_code", "pos_label", "sense_count", "form_count", "senses_json"]
            write_tsv(entries, [
                {"lemma": "root", "entry_id": "root-n", "pos_code": "n", "pos_label": "noun",
                 "sense_count": "1", "form_count": "0", "senses_json": json.dumps([{"attributes": {"id": "s1", "synset": "syn1"}}])},
                {"lemma": "rooted", "entry_id": "rooted-a", "pos_code": "a", "pos_label": "adjective",
                 "sense_count": "1", "form_count": "0", "senses_json": json.dumps([{"attributes": {"id": "s2", "synset": "syn2"}}])},
            ], entry_fields)
            write_tsv(synsets, [
                {"synset_id": "syn1", "definitions_json": json.dumps([{"text": "a starting point"}])},
                {"synset_id": "syn2", "definitions_json": json.dumps([{"text": "having roots"}])},
            ], ["synset_id", "definitions_json"])
            rel_fields = ["relation_type", "family_review_scope", "source_lemma", "source_pos", "target_lemma",
                          "target_pos", "source_dataset", "source_revision", "source_entry_id", "source_sense_id",
                          "target_entry_id", "target_sense_id", "relation_direction", "target_resolved"]
            write_tsv(relations, [{
                "relation_type": "derivation", "family_review_scope": "candidate_family_evidence",
                "source_lemma": "root", "source_pos": "n", "target_lemma": "rooted", "target_pos": "a",
                "source_dataset": "Open English WordNet", "source_revision": "2025:test",
                "source_entry_id": "root-n", "source_sense_id": "s1", "target_entry_id": "rooted-a",
                "target_sense_id": "s2", "relation_direction": "source_to_target_as_encoded", "target_resolved": "true",
            }], rel_fields)
            result = build({"proposals": [{
                "edge_id": "e1", "source": {"lemma": "root", "pos": "noun", "placeholder": False},
                "target": {"lemma": "rooted", "pos": "adjective", "placeholder": False},
                "human_decision": "pending", "approved": False,
            }]}, entries, synsets, relations)
            proposal = result["proposals"][0]
            evidence = proposal["oewn_2025_evidence"]
            self.assertEqual(evidence["source_endpoint"]["status"], "attested_exact_pos")
            self.assertEqual(evidence["target_endpoint"]["status"], "attested_exact_pos")
            self.assertEqual(evidence["source_endpoint"]["entries"][0]["senses"][0]["definitions"], ["a starting point"])
            self.assertEqual(evidence["direct_derivation_relation_status"], "matching_relation_records_found")
            self.assertEqual(proposal["human_decision"], "pending")
            self.assertFalse(proposal["approved"])
            self.assertEqual(result["stats"]["proposals_with_direct_oewn_derivation_pair_match"], 1)

    def test_other_pos_and_placeholder_are_not_misrepresented_as_attested(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            entries, synsets, relations = td / "e.tsv.gz", td / "s.tsv.gz", td / "r.tsv.gz"
            write_tsv(entries, [{"lemma": "root", "entry_id": "root-n", "pos_code": "n", "pos_label": "noun",
                                 "sense_count": "0", "form_count": "0", "senses_json": "[]"}],
                      ["lemma", "entry_id", "pos_code", "pos_label", "sense_count", "form_count", "senses_json"])
            write_tsv(synsets, [], ["synset_id", "definitions_json"])
            write_tsv(relations, [], ["relation_type", "family_review_scope", "source_lemma", "source_pos",
                                      "target_lemma", "target_pos", "source_dataset", "source_revision",
                                      "source_entry_id", "source_sense_id", "target_entry_id", "target_sense_id",
                                      "relation_direction", "target_resolved"])
            result = build({"proposals": [{
                "edge_id": "e2", "source": {"lemma": "root", "pos": "verb", "placeholder": False},
                "target": {"lemma": None, "pos": None, "placeholder": True},
                "human_decision": "pending", "approved": False,
            }]}, entries, synsets, relations)
            evidence = result["proposals"][0]["oewn_2025_evidence"]
            self.assertEqual(evidence["source_endpoint"]["status"], "lemma_attested_other_pos")
            self.assertEqual(evidence["source_endpoint"]["other_pos"], ["noun"])
            self.assertEqual(evidence["target_endpoint"]["status"], "unresolved_placeholder")
            self.assertEqual(evidence["direct_derivation_relation_status"], "not_evaluable_unresolved_endpoint")
            self.assertEqual(result["stats"]["approved_proposals"], 0)


if __name__ == "__main__":
    unittest.main()
