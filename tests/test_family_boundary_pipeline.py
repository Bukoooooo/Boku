import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REVIEW=ROOT/'scripts/build_family_boundary_review.py'; TREES=ROOT/'scripts/build_word_family_trees.py'
class BoundaryPipelineTests(unittest.TestCase):
 def test_review_queue_is_diagnostic_and_preserves_cross_edges(self):
  graph={'nodes':[{'node_id':'root#noun'}], 'edges':[{'edge_id':'e1','partition_status':'cross_cluster_review','source_lemma':'a','target_lemma':'b','source_evidence':{'source_rows':[7]},'surface_form_triage':{'category':'far'}}], 'source_components':[{'source_component_index':0,'cluster_ids':['c1','c2'],'cross_cluster_edge_ids':['e1']}], 'exploratory_clusters':[{'cluster_id':'c1','source_component_index':0,'member_count':1,'member_node_ids':['root#noun'],'edge_ids':[],'anchor_node_ids':['root#noun'],'anchor_lemmas':['root'],'review_reasons':['large_cluster_needs_family_boundary_review']}], 'cluster_review_details':[{'cluster_id':'c1','potential_bridge_nodes':[{'node_id':'root#noun'}],'anchor_separating_bridge_nodes':[{'node_id':'root#noun','distinct_parent_count':1,'separated_component_count':2,'separated_anchor_groups':[['root'],['other']]}],'multi_parent_anchor_bridge_nodes':[]}]}
  with tempfile.TemporaryDirectory() as td:
   td=Path(td); (td/'g.json').write_text(json.dumps(graph)); subprocess.run([sys.executable,str(REVIEW),'--graph',str(td/'g.json'),'--out-json',str(td/'o.json'),'--report',str(td/'r.md')],check=True)
   out=json.loads((td/'o.json').read_text()); self.assertEqual(len(out['cross_cluster_edges']),1);self.assertFalse(out['cross_cluster_edges'][0]['approved']);self.assertTrue(out['policy']['diagnostic_only']);self.assertEqual(out['split_source_components'][0]['source_component_index'],0); self.assertEqual(out['prioritized_clusters'][0]['anchor_separating_bridge_details'][0]['separated_anchor_groups'],[['root'],['other']]); self.assertIn('Anchor-separating bridge samples',(td/'r.md').read_text())
 def test_no_approved_families_emitted_from_empty_ledger(self):
  with tempfile.TemporaryDirectory() as td:
   td=Path(td);(td/'g.json').write_text(json.dumps({'nodes':[],'edges':[]}));(td/'l.json').write_text(json.dumps({'families':[]}));subprocess.run([sys.executable,str(TREES),'--graph',str(td/'g.json'),'--ledger',str(td/'l.json'),'--out',str(td/'o.json'),'--report',str(td/'r.md')],check=True);out=json.loads((td/'o.json').read_text());self.assertEqual(out['families'],[])
 def test_multi_parent_is_preserved_and_cycle_blocks(self):
  ns=[{'node_id':x} for x in ['a#noun','b#noun','c#noun']]
  es=[{'edge_id':i,'source_node_id':s,'target_node_id':t,'relation_kind':'derivation','morpheme_type':'suffix','approved':False,'review_status':'candidate'} for i,s,t in [('1','a#noun','c#noun'),('2','b#noun','c#noun')]]
  ledger={'families':[{'family_id':'f','display_name':'F','boundary_status':'approved','approved':True,'member_node_ids':[n['node_id'] for n in ns],'anchor_node_ids':['a#noun','b#noun'],'accepted_edge_ids':['1','2']}]}
  with tempfile.TemporaryDirectory() as td:
   td=Path(td);(td/'g.json').write_text(json.dumps({'nodes':ns,'edges':es}));(td/'l.json').write_text(json.dumps(ledger));subprocess.run([sys.executable,str(TREES),'--graph',str(td/'g.json'),'--ledger',str(td/'l.json'),'--out',str(td/'o.json'),'--report',str(td/'r.md')],check=True);out=json.loads((td/'o.json').read_text());self.assertEqual(out['families'][0]['alternate_parent_node_ids'],['c#noun']); self.assertEqual([n['node_id'] for n in out['families'][0]['members']],['a#noun','b#noun','c#noun'])
   es.append({'edge_id':'3','source_node_id':'c#noun','target_node_id':'a#noun','relation_kind':'derivation','morpheme_type':'suffix','approved':True,'review_status':'accepted'});(td/'g.json').write_text(json.dumps({'nodes':ns,'edges':es}));ledger['families'][0]['accepted_edge_ids'].append('3');(td/'l.json').write_text(json.dumps(ledger));subprocess.run([sys.executable,str(TREES),'--graph',str(td/'g.json'),'--ledger',str(td/'l.json'),'--out',str(td/'o.json'),'--report',str(td/'r.md')],check=True);out=json.loads((td/'o.json').read_text());self.assertEqual(out['families'],[]);self.assertTrue(any('cycle_detected' in e for e in out['blocked_families'][0]['errors']))
 def test_long_acyclic_family_does_not_hit_python_recursion_limit(self):
  ns=[{'node_id':f'w{i}#noun'} for i in range(1305)]
  es=[{'edge_id':str(i),'source_node_id':f'w{i}#noun','target_node_id':f'w{i+1}#noun','relation_kind':'derivation','morpheme_type':'suffix'} for i in range(1304)]
  ledger={'families':[{'family_id':'long','display_name':'Long family','boundary_status':'approved','approved':True,'member_node_ids':[n['node_id'] for n in ns],'anchor_node_ids':['w0#noun'],'accepted_edge_ids':[str(i) for i in range(1304)]}]}
  with tempfile.TemporaryDirectory() as td:
   td=Path(td);(td/'g.json').write_text(json.dumps({'nodes':ns,'edges':es}));(td/'l.json').write_text(json.dumps(ledger));subprocess.run([sys.executable,str(TREES),'--graph',str(td/'g.json'),'--ledger',str(td/'l.json'),'--out',str(td/'o.json'),'--report',str(td/'r.md')],check=True);out=json.loads((td/'o.json').read_text());self.assertEqual(out['stats']['approved_families_emitted'],1)
if __name__=='__main__':unittest.main()
