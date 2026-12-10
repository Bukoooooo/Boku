import tempfile
import unittest
from pathlib import Path
from scripts.verify_family_boundary_morphynet_source_rows import build, read_source

class MorphyNetSourceRowVerificationTests(unittest.TestCase):
    def edge(self, row=2):
        return {"edge_id":"edge:1","source":{"lemma":"accelerate"},"target":{"lemma":"decelerate"},
                "relationship":{"source_pos":"verb","target_pos":"verb","morpheme":"de","morpheme_type":"prefix"},
                "provenance":{"source_rows":[row]},"partition":{"source_component_index":34},
                "component_review_priority":"P1_both_endpoints_exact_pos_attested",
                "human_decision":"pending","approved":False}
    def source(self):
        return {2:{"source_lemma":"accelerate","target_lemma":"decelerate","source_pos":"verb",
                   "target_pos":"verb","morpheme":"de","morpheme_type":"prefix",
                   "raw_tsv_line":"accelerate\\tdecelerate\\tV\\tV\\tde\\tprefix"}}
    def test_first_line_is_not_mistaken_for_header(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"source.tsv"; p.write_text("sense\\tnonsense\\tN\\tN\\tnon\\tprefix\\n",encoding="utf-8")
            _, rows=read_source(p)
            self.assertIn(1,rows)
    def test_exact_match(self):
        r=build({"edge_records":[self.edge()]},self.source(),"abc","abc")
        self.assertEqual(r["stats"]["exact_source_row_matches"],1)
        self.assertEqual(r["stats"]["new_approvals_created"],0)
    def test_mismatch_is_reported(self):
        e=self.edge(); e["target"]["lemma"]="other"
        r=build({"edge_records":[e]},self.source(),"abc","abc")
        self.assertEqual(r["stats"]["field_mismatches"],1)
        self.assertIn("target_lemma",r["records"][0]["source_rows"][0]["mismatches"])
    def test_missing_row_is_unverified(self):
        r=build({"edge_records":[self.edge(99)]},self.source(),"abc","abc")
        self.assertEqual(r["stats"]["unverified_proposals"],1)
    def test_hash_mismatch_fails_closed(self):
        with self.assertRaises(ValueError): build({"edge_records":[self.edge()]},self.source(),"bad","expected")
    def test_decision_preserved(self):
        e=self.edge(); e["human_decision"]="reviewer_hold"
        r=build({"edge_records":[e]},self.source(),"abc")
        self.assertEqual(r["records"][0]["human_decision"],"reviewer_hold")

if __name__=="__main__": unittest.main()
