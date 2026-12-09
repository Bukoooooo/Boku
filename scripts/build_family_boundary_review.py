#!/usr/bin/env python3
"""Build prioritized, diagnostic-only word-family boundary review queues."""
import argparse, json
from pathlib import Path

TRIAGE = {"large_cluster_needs_family_boundary_review": 5, "multiple_boku_base_candidates_need_review": 4}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--graph',type=Path,required=True)
    p.add_argument('--out-json',type=Path,default=Path('build/word-family-boundary-review.json'))
    p.add_argument('--report',type=Path,default=Path('build/word-family-boundary-review.md'))
    a=p.parse_args(); g=json.loads(a.graph.read_text(encoding='utf-8'))
    components={c['source_component_index']:c for c in g.get('source_components',[])}
    details={d['cluster_id']:d for d in g.get('cluster_review_details',[])}
    clusters=[]
    for c in g.get('exploratory_clusters',[]):
        reasons=c.get('review_reasons',[]); d=details.get(c['cluster_id'],{})
        bridge_details=d.get('anchor_separating_bridge_nodes',[])
        max_balance=max((x.get('anchor_balance_score',0) for x in bridge_details),default=0)
        balanced_count=sum(x.get('anchor_balance_score',0)>=2 for x in bridge_details)
        multi_parent_balanced_count=sum(
            x.get('anchor_balance_score',0)>=2 and x.get('distinct_parent_count',0)>1
            for x in bridge_details
        )
        score=sum(TRIAGE.get(r,1) for r in reasons)
        # Balance of separated POS-specific anchors is a stronger review hint than raw bridge count.
        score += min(6,2*max_balance)
        score += min(2,balanced_count//3)
        score += min(2,multi_parent_balanced_count)
        clusters.append({'cluster_id':c['cluster_id'],'source_component_index':c['source_component_index'],
          'source_cluster_index':c.get('source_cluster_index'),'member_count':c.get('member_count',len(c.get('member_node_ids',[]))),
          'edge_count':len(c.get('edge_ids',[])),'anchor_node_ids':c.get('anchor_node_ids',[]),
          'anchor_lemmas':c.get('anchor_lemmas',[]),'member_node_ids':c.get('member_node_ids',[]),
          'edge_ids':c.get('edge_ids',[]),'review_reasons':reasons,
          'potential_bridge_node_ids':[x.get('node_id') for x in d.get('potential_bridge_nodes',[])],
          'anchor_separating_bridge_node_ids':[x.get('node_id') for x in d.get('anchor_separating_bridge_nodes',[])],
          'anchor_separating_bridge_details':bridge_details,
          'max_anchor_balance_score':max_balance,'balanced_anchor_bridge_count':balanced_count,
          'multi_parent_balanced_anchor_bridge_count':multi_parent_balanced_count,
          'multi_parent_anchor_bridge_node_ids':[x.get('node_id') for x in d.get('multi_parent_anchor_bridge_nodes',[])],
          'multi_parent_anchor_bridge_details':d.get('multi_parent_anchor_bridge_nodes',[]),
          'triage_priority_score':score,'triage_only':True,'boundary_status':'needs_human_review','approved':False})
    clusters.sort(key=lambda x:(-x['triage_priority_score'],-x['member_count'],x['cluster_id']))
    cross=[{**e,'triage_only':True,'human_decision':'pending','approved':False}
           for e in g.get('edges',[]) if e.get('partition_status')=='cross_cluster_review']
    cross.sort(key=lambda e:(e.get('surface_form_triage',{}).get('category',''),e.get('source_lemma',''),e.get('target_lemma',''),e['edge_id']))
    split=[{'source_component_index':i,'source_base_candidates':c.get('source_base_candidates',[]),
      'cluster_ids':c.get('cluster_ids',[]),'cross_cluster_edge_ids':c.get('cross_cluster_edge_ids',[]),
      'boundary_status':'needs_human_review','triage_only':True,'approved':False}
      for i,c in components.items() if len(c.get('cluster_ids',[]))>=2]
    split.sort(key=lambda x:(-len(x['cluster_ids']),x['source_component_index']))
    out={'schema_version':1,'generated_by':'scripts/build_family_boundary_review.py',
      'policy':{'diagnostic_only':True,'heuristics_are_not_linguistic_evidence':True,'no_edges_approved_or_rejected':True,'no_families_approved':True},
      'stats':{'clusters_prioritized':len(clusters),'split_source_components':len(split),'cross_cluster_edges':len(cross),
        'clusters_with_anchor_separating_bridges':sum(bool(x['anchor_separating_bridge_node_ids']) for x in clusters),
        'clusters_with_multi_parent_anchor_bridges':sum(bool(x['multi_parent_anchor_bridge_node_ids']) for x in clusters)},
      'prioritized_clusters':clusters,'split_source_components':split,'cross_cluster_edges':cross}
    a.out_json.parent.mkdir(parents=True,exist_ok=True);a.report.parent.mkdir(parents=True,exist_ok=True)
    a.out_json.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines=['# Word-family boundary review queue','','Diagnostic prioritization only. No heuristic is proof of a family boundary. No edge or family is approved or rejected.','','## Summary','']
    lines += [f"- **{k.replace('_',' ')}:** {v:,}" for k,v in out['stats'].items()]
    lines += ['', '## Highest-priority clusters','', '| Cluster | Members | Edges | Anchors | Max balance | Balanced bridges | Bridge hints | Reasons |','|---|---:|---:|---:|---:|---:|---:|---|']
    for c in clusters[:250]:
        lines.append(f"| `{c['cluster_id']}` | {c['member_count']} | {c['edge_count']} | {', '.join(c['anchor_lemmas']) or 'none'} | {c['max_anchor_balance_score']} | {c['balanced_anchor_bridge_count']} | {len(c['anchor_separating_bridge_node_ids'])} | {', '.join(c['review_reasons']) or 'structural review'} |")
    lines += ['', '## Anchor-separating bridge samples','', '| Cluster | Bridge node | Incoming parents | Separated components | Anchor groups after removal |','|---|---|---:|---:|---|']
    for c in clusters[:250]:
        for bridge in c['anchor_separating_bridge_details'][:2]:
            groups = ' / '.join(', '.join(group) for group in bridge.get('separated_anchor_groups',[])[:4])
            lines.append(f"| `{c['cluster_id']}` | `{bridge.get('node_id')}` | {bridge.get('distinct_parent_count',0)} | {bridge.get('separated_component_count',0)} | {groups} |")
    lines += ['', '## Split source components','', '| Component | Cluster count | Clusters | Cross-cluster edges |','|---:|---:|---|---:|']
    for c in split: lines.append(f"| {c['source_component_index']} | {len(c['cluster_ids'])} | {', '.join(c['cluster_ids'])} | {len(c['cross_cluster_edge_ids'])} |")
    lines += ['', '## Cross-cluster edge triage','', '| Edge ID | Relationship | POS | Morpheme | Triage | Source rows | Validation warnings |','|---|---|---|---|---|---|---|']
    for e in cross:
        ev=e.get('source_evidence',{}); tri=e.get('surface_form_triage',{}); val=e.get('validation',{})
        lines.append(f"| `{e['edge_id']}` | {e.get('source_lemma')} → {e.get('target_lemma')} | {e.get('source_pos')} → {e.get('target_pos')} | {e.get('morpheme','')} | {tri.get('category','unclassified')} | {', '.join(map(str,ev.get('source_rows',[])))} | {', '.join(val.get('review_reasons',[]))} |")
    a.report.write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__': main()
