import json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audit_word_family_pos_evidence.py"

class PosEvidenceAuditTests(unittest.TestCase):
    def test_flags_pos_mismatches_and_inflection_warnings_without_decisions(self):
        graph={"nodes":[
            {"node_id":"logic#adjective","lemma":"logic","pos":"adjective","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["adjective","noun"],"validation_status":"existing_boku_entry","wordnet_senses":[{"gloss":"reasoning"}]}},
            {"node_id":"teach#verb","lemma":"teach","pos":"verb","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["verb"],"morphynet_pos":["verb"],"validation_status":"existing_boku_entry"}},
            {"node_id":"punk#unknown","lemma":"punk","pos":"unknown","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["noun","verb"],"validation_status":"existing_boku_entry"}}],
            "edges":[
            {"edge_id":"e-ing","source_node_id":"teach#verb","target_node_id":"teaching#verb","source_lemma":"teach","target_lemma":"teaching","source_pos":"verb","target_pos":"verb","relation_kind":"derivation","morpheme_type":"suffix","morpheme":"ing","source_evidence":{"dataset":"MorphyNet","source_rows":[42],"license":"CC BY-SA"},"validation":{"review_reasons":["possible_inflectional_or_comparative_suffix_needs_review"]},"approved":False},
            {"edge_id":"e-ok","source_node_id":"teach#verb","target_node_id":"teacher#noun","source_lemma":"teach","target_lemma":"teacher","source_pos":"verb","target_pos":"noun","relation_kind":"derivation","morpheme_type":"suffix","morpheme":"er","source_evidence":{},"validation":{"review_reasons":[]},"approved":False}]}
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); (tmp/"g.json").write_text(json.dumps(graph))
            subprocess.run([sys.executable,str(SCRIPT),"--graph",str(tmp/"g.json"),"--out-json",str(tmp/"o.json"),"--report",str(tmp/"r.md")],check=True)
            out=json.loads((tmp/"o.json").read_text())
            self.assertEqual(out["stats"]["nodes_flagged"],2)
            logic=next(x for x in out["node_review_queue"] if x["node_id"]=="logic#adjective")
            self.assertEqual(logic["audit_reasons"],["assigned_pos_not_in_wordnet_pos","multiple_morphynet_pos_assignments"])
            self.assertEqual(logic["review_priority_score"],9)
            punk=next(x for x in out["node_review_queue"] if x["node_id"]=="punk#unknown")
            self.assertNotIn("assigned_pos_not_in_wordnet_pos",punk["audit_reasons"])
            self.assertIn("unknown_assigned_pos_with_morphynet_evidence",punk["audit_reasons"])
            self.assertEqual(out["stats"]["edges_flagged"],1)
            self.assertEqual(out["edge_review_queue"][0]["source_evidence"]["source_rows"],[42])
            self.assertEqual(out["edge_review_queue"][0]["review_priority_score"],7)
            self.assertTrue(out["policy"]["no_node_or_edge_is_approved_or_rejected"])
            self.assertIn("possible_inflectional_or_comparative_suffix_needs_review",(tmp/"r.md").read_text())

if __name__=="__main__": unittest.main()
