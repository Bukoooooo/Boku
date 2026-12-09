#!/usr/bin/env python3
"""Compile explicitly approved word families from reviewed boundary decisions."""
import argparse,json
from collections import defaultdict
from pathlib import Path

INFLECTION={'inflection','inflectional','plural','past_tense','present_participle','comparative','superlative'}
FAMILY_BASES={'derivational_network','shared_etymological_base','mixed'}
def cycle_path(nodes,edges):
    """Iterative DFS avoids recursion limits on unusually large reviewed families."""
    adj=defaultdict(list)
    for e in edges: adj[e['source_node_id']].append(e['target_node_id'])
    state={}
    for root in nodes:
        if state.get(root,0): continue
        state[root]=1; path=[root]; positions={root:0}; stack=[(root,iter(adj[root]))]
        while stack:
            node,children=stack[-1]
            try: nxt=next(children)
            except StopIteration:
                stack.pop(); state[node]=2; positions.pop(node,None); path.pop(); continue
            if state.get(nxt,0)==1: return path[positions[nxt]:]+[nxt]
            if state.get(nxt,0)==0:
                state[nxt]=1; positions[nxt]=len(path); path.append(nxt); stack.append((nxt,iter(adj[nxt])))
    return None

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--graph',type=Path,required=True);p.add_argument('--ledger',type=Path,required=True);p.add_argument('--out',type=Path,default=Path('build/word-family-trees.json'));p.add_argument('--report',type=Path,default=Path('build/word-family-trees.md'));a=p.parse_args()
    g=json.loads(a.graph.read_text(encoding='utf-8'));ledger=json.loads(a.ledger.read_text(encoding='utf-8'))
    nodes={n['node_id']:n for n in g.get('nodes',[])};edges={e['edge_id']:e for e in g.get('edges',[])}
    families=[];blocked=[];seen=set()
    for f in ledger.get('families',[]):
        fid=f.get('family_id','')
        if f.get('boundary_status')!='approved' or f.get('approved') is not True: continue
        errors=[]; mids=set(f.get('member_node_ids',[])); anchors=f.get('anchor_node_ids',[]); accepted=f.get('accepted_edge_ids',[])
        membership_basis=f.get('family_membership_basis','derivational_network')
        etymological_base=f.get('etymological_base')
        if membership_basis not in FAMILY_BASES: errors.append('unknown_family_membership_basis')
        if membership_basis in {'shared_etymological_base','mixed'}:
            if not isinstance(etymological_base,dict) or not etymological_base.get('form') or not etymological_base.get('language'):
                errors.append('missing_etymological_base_form_or_language')
            elif not etymological_base.get('source_evidence'):
                errors.append('missing_etymological_source_evidence')
            elif any(not x.get('url') or not x.get('claim') for x in etymological_base.get('source_evidence',[])):
                errors.append('incomplete_etymological_source_evidence')
        if not fid: errors.append('missing_family_id')
        if not f.get('display_name'): errors.append('missing_display_name')
        if not mids: errors.append('empty_member_node_ids')
        if any(x not in nodes for x in mids): errors.append('unknown_member_node_id')
        if not anchors or any(x not in mids or x not in nodes for x in anchors): errors.append('anchor_missing_or_outside_family')
        if len(accepted)!=len(set(accepted)): errors.append('duplicate_accepted_edge_id')
        selected=[]
        for eid in accepted:
            e=edges.get(eid)
            if not e: errors.append('unknown_edge_id:'+str(eid));continue
            if e.get('relation_kind') in INFLECTION or e.get('morpheme_type') in INFLECTION: errors.append('inflection_edge_excluded:'+eid);continue
            if e.get('source_node_id') not in mids or e.get('target_node_id') not in mids: errors.append('edge_endpoint_outside_family:'+eid);continue
            # Presence in this human-maintained accepted_edge_ids list is the approval decision.
            # The source graph intentionally keeps every research candidate unapproved.
            selected.append(e)
        if len(accepted)!=len(selected): errors.append('accepted_edge_set_incomplete')
        if not selected: errors.append('no_accepted_edges')
        cyc=cycle_path(mids,selected)
        if cyc: errors.append('cycle_detected:'+ ' -> '.join(cyc))
        if fid in seen: errors.append('duplicate_family_id')
        seen.add(fid)
        if errors: blocked.append({'family_id':fid,'errors':errors});continue
        indegree=defaultdict(int);outgoing=defaultdict(list)
        for e in selected: indegree[e['target_node_id']]+=1;outgoing[e['source_node_id']].append(e['edge_id'])
        families.append({'family_id':fid,'display_name':f['display_name'],'family_membership_basis':membership_basis,'etymological_base':etymological_base,'anchor_node_ids':anchors,
          'member_node_ids':sorted(mids),'members':[nodes[n] for n in sorted(mids)],'accepted_edges':selected,
          'alternate_parent_node_ids':sorted(n for n,c in indegree.items() if c>1),
          'outgoing_edge_ids_by_node':dict(outgoing),'source_component_ids':f.get('source_component_ids',[]),
          'boundary_notes':f.get('boundary_notes',''),'graph_semantics':'directed_acyclic_graph','approved':True})
    out={'schema_version':1,'generated_by':'scripts/build_word_family_trees.py','policy':{'only_explicitly_approved_families_emitted':True,'only_individually_accepted_edges_emitted':True,'multi_parent_paths_preserved':True,'cycles_block_family':True,'inflectional_edges_excluded':True,'shared_etymological_base_supports_multiple_anchors':True,'shared_base_does_not_auto_accept_direct_edges':True},'stats':{'approved_families_emitted':len(families),'families_blocked':len(blocked),'accepted_edges_emitted':sum(len(f['accepted_edges']) for f in families)},'families':families,'blocked_families':blocked}
    a.out.parent.mkdir(parents=True,exist_ok=True);a.report.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines=['# Approved learner-facing word-family graph','','Only explicitly approved boundaries and individually accepted source edges are emitted. Multiple parents are preserved. Cyclic families are blocked, not repaired by deleting edges.','',f"- Approved families emitted: **{len(families):,}**",f"- Families blocked: **{len(blocked):,}**",f"- Accepted edges emitted: **{out['stats']['accepted_edges_emitted']:,}**",'']
    if not families: lines += ['No approved families are available yet. This is expected while the boundary decision ledger contains no human-approved families.','']
    for b in blocked: lines.append(f"- `{b['family_id']}`: {', '.join(b['errors'])}")
    a.report.write_text('\n'.join(lines)+'\n',encoding='utf-8')
if __name__=='__main__':main()
