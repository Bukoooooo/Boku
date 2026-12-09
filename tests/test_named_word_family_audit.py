import json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audit_named_word_families.py"

class NamedWordFamilyAuditTests(unittest.TestCase):
    def test_detects_missing_forms_and_cross_cluster_families(self):
        graph={
            "nodes":[
                {"node_id":"necessary#adjective","lemma":"necessary","pos":"adjective","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["adjective"],"morphynet_pos":["adjective"]},"exploratory_cluster_ids":["cluster-a"]},
                {"node_id":"necessity#noun","lemma":"necessity","pos":"noun","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["noun"]},"exploratory_cluster_ids":["cluster-b"]},
            ],
            "edges":[
                {"edge_id":"edge-1","source_node_id":"necessary#adjective","target_node_id":"necessarily#adverb","source_lemma":"necessary","target_lemma":"necessarily","morpheme":"ly","source_evidence":{"dataset":"MorphyNet","source_rows":[1]},"validation":{"review_reasons":[]},"partition_status":"connected","approved":False},
            ],
            "exploratory_clusters":[
                {"cluster_id":"cluster-a","member_node_ids":["necessary#adjective","necessarily#adverb"],"member_count":2,"edge_ids":["edge-1"],"anchor_node_ids":["necessary#adjective"],"review_reasons":[],"boundary_status":"exploratory"},
                {"cluster_id":"cluster-b","member_node_ids":["necessity#noun"],"member_count":1,"edge_ids":[],"anchor_node_ids":["necessity#noun"],"review_reasons":[],"boundary_status":"exploratory"},
            ],
        }
        seeds={"families":[{"family_id":"necessary","display_name":"necessary","expected_lemmas":["necessary","necessarily","necessity","necessitate"]}]}
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); (tmp/"g.json").write_text(json.dumps(graph)); (tmp/"s.json").write_text(json.dumps(seeds))
            subprocess.run([sys.executable,str(SCRIPT),"--graph",str(tmp/"g.json"),"--seeds",str(tmp/"s.json"),"--out-json",str(tmp/"o.json"),"--report",str(tmp/"r.md")],check=True)
            out=json.loads((tmp/"o.json").read_text()); f=out["families"][0]
            self.assertEqual(f["expected_lemmas_missing"],["necessarily","necessitate"])
            self.assertIn("expected_forms_span_multiple_exploratory_clusters",f["review_flags"])
            self.assertEqual(f["cluster_groups"][0]["edge_count"],1)\n            self.assertFalse(f["approved"])
            self.assertEqual(f["expected_form_edge_records"][0]["source_evidence"]["source_rows"],[1])
            self.assertIn("cluster-a",(tmp/"r.md").read_text())

if __name__=="__main__": unittest.main()
