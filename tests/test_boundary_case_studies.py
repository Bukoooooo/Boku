import json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/build_word_family_boundary_case_studies.py"

class BoundaryCaseStudyTests(unittest.TestCase):
    def test_pos_profiles_and_full_edge_provenance_are_preserved(self):
        graph={"nodes":[
            {"node_id":"root#noun","lemma":"root","pos":"noun","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["noun"],"validation_status":"existing_boku_entry"}},
            {"node_id":"other#adjective","lemma":"other","pos":"adjective","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["adjective"],"validation_status":"existing_boku_entry"}},
            {"node_id":"bridge#noun","lemma":"bridge","pos":"noun","boku_status":"source_attested_not_in_boku","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["noun"],"validation_status":"supported_by_both_sources"}}],
            "edges":[{"edge_id":"edge-1","source_node_id":"root#noun","target_node_id":"bridge#noun","source_lemma":"root","target_lemma":"bridge","source_pos":"noun","target_pos":"noun","relation_kind":"derivation","morpheme_type":"suffix","morpheme":"-er","source_evidence":{"source_rows":[123],"dataset":"MorphyNet","source_url":"https://example.test/source","license":"CC BY-SA"},"validation":{"review_reasons":["needs_review"]},"review_status":"candidate","approved":False}]}
        review={"prioritized_clusters":[{"cluster_id":"cluster:1:0","source_component_index":1,"member_count":3,"edge_count":2,"anchor_node_ids":["root#noun","other#adjective"],"anchor_lemmas":["root","other"],"review_reasons":["multiple_boku_base_candidates_need_review"],"triage_priority_score":12,"max_anchor_balance_score":2,"balanced_anchor_bridge_count":1,"multi_parent_balanced_anchor_bridge_count":0,"anchor_separating_bridge_details":[{"node_id":"bridge#noun","degree":2,"is_anchor":False,"incoming_edge_count":1,"distinct_parent_count":1,"anchor_balance_score":2,"separated_component_count":2,"separated_anchor_lemma_count":2,"separated_anchor_node_count":2,"separated_anchor_groups":[["root#noun"],["other#adjective"]]}]}]}
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); (tmp/"g.json").write_text(json.dumps(graph)); (tmp/"r.json").write_text(json.dumps(review))
            subprocess.run([sys.executable,str(SCRIPT),"--graph",str(tmp/"g.json"),"--review",str(tmp/"r.json"),"--out-json",str(tmp/"o.json"),"--report",str(tmp/"report.md")],check=True)
            out=json.loads((tmp/"o.json").read_text()); case=out["case_studies"][0]; bridge=case["bridge_cases"][0]; edge=bridge["incident_edges"][0]
            self.assertEqual(case["anchor_node_profiles"][1]["pos_support_status"],"assigned_pos_not_supported_by_wordnet")
            self.assertEqual(bridge["node_profile"]["pos_support_status"],"wordnet_pos_supported")
            self.assertEqual(edge["source_evidence"]["source_rows"],[123]); self.assertEqual(edge["source_evidence"]["license"],"CC BY-SA")
            self.assertFalse(case["approved"]); self.assertTrue(out["policy"]["diagnostic_only"])
            self.assertTrue(out["policy"]["wordnet_pos_mismatch_is_an_evidence_flag_not_a_rejection"])
            report=(tmp/"report.md").read_text(); self.assertIn("Anchor POS assignments not supported by WordNet",report); self.assertIn("edge-1",report)

if __name__=="__main__": unittest.main()
