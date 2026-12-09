import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts/build_word_family_boundary_case_studies.py'
class BoundaryCaseStudyTests(unittest.TestCase):
 def test_case_study_preserves_pos_groups_and_edge_provenance(self):
  graph={'edges':[{'edge_id':'edge-1','source_node_id':'root#noun','target_node_id':'bridge#noun','source_lemma':'root','target_lemma':'bridge','source_pos':'noun','target_pos':'noun','relation_kind':'derivation','morpheme_type':'suffix','morpheme':'-er','source_evidence':{'source_rows':[123],'dataset':'MorphyNet'},'validation':{'review_reasons':['needs_review']},'review_status':'candidate','approved':False}]}
  review={'prioritized_clusters':[{'cluster_id':'cluster:1:0','source_component_index':1,'member_count':3,'edge_count':2,'anchor_node_ids':['root#noun','other#noun'],'anchor_lemmas':['root','other'],'review_reasons':['multiple_boku_base_candidates_need_review'],'triage_priority_score':12,'max_anchor_balance_score':2,'balanced_anchor_bridge_count':1,'multi_parent_balanced_anchor_bridge_count':0,'anchor_separating_bridge_details':[{'node_id':'bridge#noun','degree':2,'is_anchor':False,'incoming_edge_count':1,'distinct_parent_count':1,'anchor_balance_score':2,'separated_component_count':2,'separated_anchor_lemma_count':2,'separated_anchor_node_count':2,'separated_anchor_groups':[['root#noun'],['other#noun']]}]}]}
  with tempfile.TemporaryDirectory() as td:
   td=Path(td);(td/'g.json').write_text(json.dumps(graph));(td/'q.json').write_text(json.dumps(review));subprocess.run([sys.executable,str(SCRIPT),'--graph',str(td/'g.json'),'--review',str(td/'q.json'),'--out-json',str(td/'o.json'),'--report',str(td/'r.md')],check=True)
   out=json.loads((td/'o.json').read_text());case=out['case_studies'][0];bridge=case['bridge_cases'][0];edge=bridge['incident_edges'][0]
   self.assertEqual(bridge['separated_anchor_groups'],[['root#noun'],['other#noun']]);self.assertEqual(edge['source_evidence']['source_rows'],[123]);self.assertFalse(case['approved']);self.assertTrue(out['policy']['diagnostic_only']);self.assertIn('edge-1',(td/'r.md').read_text())
if __name__=='__main__':unittest.main()
