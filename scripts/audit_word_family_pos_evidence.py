#!/usr/bin/env python3
"""Audit POS evidence and likely inflection-sensitive edges across the full graph."""
import argparse, json
from collections import Counter
from pathlib import Path

NODE_REASONS=("assigned_pos_not_in_wordnet_pos","multiple_morphynet_pos_assignments","unknown_assigned_pos_with_morphynet_evidence")
EDGE_REASONS=("edge_pos_not_supported_by_wordnet","endpoint_pos_evidence_needs_review","possible_inflectional_or_comparative_suffix_needs_review")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--graph",type=Path,required=True)
    p.add_argument("--out-json",type=Path,default=Path("build/word-family-pos-evidence-review.json"))
    p.add_argument("--report",type=Path,default=Path("build/word-family-pos-evidence-review.md"))
    p.add_argument("--markdown-samples",type=int,default=25)
    a=p.parse_args()
    graph=json.loads(a.graph.read_text(encoding="utf-8"))
    nodes={n["node_id"]:n for n in graph.get("nodes",[])}
    degree=Counter()
    for e in graph.get("edges",[]):
        degree[e["source_node_id"]]+=1; degree[e["target_node_id"]]+=1
    node_rows=[]; node_counts=Counter()
    for n in graph.get("nodes",[]):
        lex=n.get("lexical_evidence",{}); pos=n.get("pos"); wn=lex.get("wordnet_pos",[]); mn=lex.get("morphynet_pos",[])
        reasons=[]
        if wn and pos != "unknown" and pos not in wn: reasons.append(NODE_REASONS[0])
        if len(mn)>1: reasons.append(NODE_REASONS[1])
        if pos=="unknown" and mn: reasons.append(NODE_REASONS[2])
        if not reasons: continue
        for reason in reasons: node_counts[reason]+=1
        in_boku=n.get("boku_status")=="in_boku_vocabulary"
        score=(5 if NODE_REASONS[0] in reasons else 0)+(2 if NODE_REASONS[1] in reasons else 0)+(1 if NODE_REASONS[2] in reasons else 0)+(2 if in_boku else 0)+min(3,degree[n["node_id"]]//10)
        node_rows.append({
            "node_id":n.get("node_id"),"lemma":n.get("lemma"),"pos":pos,
            "boku_status":n.get("boku_status"),"is_boku_anchor":in_boku,"degree":degree[n["node_id"]],
            "review_priority_score":score,"exploratory_cluster_ids":n.get("exploratory_cluster_ids",[]),
            "placeholder":n.get("placeholder",False),"wordnet_pos":wn,"morphynet_pos":mn,
            "validation_status":lex.get("validation_status"),"review_reasons":lex.get("review_reasons",[]),
            "audit_reasons":reasons,"wordnet_senses":lex.get("wordnet_senses",[]),
        })
    edge_rows=[]; edge_counts=Counter(); suffix_counts=Counter(); edge_reason_samples={r:[] for r in EDGE_REASONS}
    for e in graph.get("edges",[]):
        warnings=e.get("validation",{}).get("review_reasons",[])
        reasons=[r for r in EDGE_REASONS if r in warnings]
        if not reasons: continue
        source=nodes.get(e["source_node_id"],{}); target=nodes.get(e["target_node_id"],{})
        source_boku=source.get("boku_status")=="in_boku_vocabulary"
        target_boku=target.get("boku_status")=="in_boku_vocabulary"
        score=(5 if EDGE_REASONS[2] in reasons else 0)+(4 if EDGE_REASONS[0] in reasons else 0)+(2 if EDGE_REASONS[1] in reasons else 0)+(2 if source_boku or target_boku else 0)+(2 if source_boku and target_boku else 0)
        row={
            "edge_id":e["edge_id"],"source_node_id":e["source_node_id"],"target_node_id":e["target_node_id"],
            "source_lemma":e.get("source_lemma"),"target_lemma":e.get("target_lemma"),
            "source_pos":e.get("source_pos"),"target_pos":e.get("target_pos"),
            "source_boku_status":source.get("boku_status"),"target_boku_status":target.get("boku_status"),
            "review_priority_score":score,"relation_kind":e.get("relation_kind"),
            "morpheme_type":e.get("morpheme_type"),"morpheme":e.get("morpheme"),
            "source_evidence":e.get("source_evidence",{}),"validation":e.get("validation",{}),
            "review_status":e.get("review_status"),"approved":e.get("approved",False),"audit_reasons":reasons,
        }
        edge_rows.append(row)
        for reason in reasons:
            edge_counts[reason]+=1
            if len(edge_reason_samples[reason])<max(0,a.markdown_samples): edge_reason_samples[reason].append(row)
        if EDGE_REASONS[2] in reasons:
            suffix_counts[(e.get("morpheme_type") or "unknown",e.get("morpheme") or "unknown")]+=1
    node_rows.sort(key=lambda x:(-x["review_priority_score"],x["lemma"] or "",x["pos"] or "",x["node_id"] or ""))
    edge_rows.sort(key=lambda x:(-x["review_priority_score"],x["source_lemma"] or "",x["target_lemma"] or "",x["edge_id"]))
    stats={
        "graph_nodes":len(nodes),"graph_edges":len(graph.get("edges",[])),
        "nodes_flagged":len(node_rows),"edges_flagged":len(edge_rows),
        "node_reason_counts":dict(node_counts),"edge_reason_counts":dict(edge_counts),
        "possible_inflection_suffix_counts":{f"{kind}:{morph}":count for (kind,morph),count in sorted(suffix_counts.items())},
        "highest_node_priority_score":max((x["review_priority_score"] for x in node_rows),default=0),
        "highest_edge_priority_score":max((x["review_priority_score"] for x in edge_rows),default=0),
        "boku_anchor_nodes_flagged":sum(x["is_boku_anchor"] for x in node_rows),
        "edges_touching_boku_anchors":sum(x["source_boku_status"]=="in_boku_vocabulary" or x["target_boku_status"]=="in_boku_vocabulary" for x in edge_rows),
    }
    out={"schema_version":2,"generated_by":"scripts/audit_word_family_pos_evidence.py",
      "policy":{"diagnostic_only":True,"priority_scores_are_review_order_hints_only":True,
      "wordnet_absence_is_not_proof_of_invalidity":True,"morphynet_multiple_pos_is_not_automatically_an_error":True,
      "possible_inflection_warnings_require_manual_relation_review":True,
      "source_provenance_is_preserved":True,"no_node_or_edge_is_approved_or_rejected":True},
      "stats":stats,"node_review_queue":node_rows,"edge_review_queue":edge_rows}
    a.out_json.parent.mkdir(parents=True,exist_ok=True); a.report.parent.mkdir(parents=True,exist_ok=True)
    a.out_json.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Full-graph POS and inflection evidence audit","",
      "Diagnostic only. Priority scores are review-order hints, not linguistic judgments. WordNet omissions and POS differences are not proof that a word or relationship is invalid. Potentially inflectional suffixes require individual relation review.","",
      "## Coverage","",f"- Graph nodes: **{stats['graph_nodes']:,}**",f"- Graph edges: **{stats['graph_edges']:,}**",
      f"- Nodes flagged: **{stats['nodes_flagged']:,}**",f"- Edges flagged: **{stats['edges_flagged']:,}**",
      f"- Flagged Boku vocabulary nodes: **{stats['boku_anchor_nodes_flagged']:,}**",
      f"- Flagged edges touching Boku vocabulary nodes: **{stats['edges_touching_boku_anchors']:,}**","",
      "## Node review reasons","","| Reason | Nodes |","|---|---:|"]
    for reason,count in sorted(node_counts.items()): lines.append(f"| {reason} | {count:,} |")
    lines += ["","## Edge review reasons","","| Reason | Edges |","|---|---:|"]
    for reason,count in sorted(edge_counts.items()): lines.append(f"| {reason} | {count:,} |")
    lines += ["","## Potentially inflection-sensitive suffixes","","| Morpheme type | Morpheme | Edges |","|---|---|---:|"]
    for (kind,morph),count in sorted(suffix_counts.items(),key=lambda x:(-x[1],x[0])): lines.append(f"| {kind} | {morph} | {count:,} |")
    lines += ["","## Highest-priority node review samples","","| Node | POS | Boku anchor | Degree | Score | Reasons |","|---|---|---:|---:|---:|---|"]
    for x in node_rows[:max(0,a.markdown_samples)]: lines.append(f"| {x['node_id']} | {x['pos']} | {x['is_boku_anchor']} | {x['degree']} | {x['review_priority_score']} | {', '.join(x['audit_reasons'])} |")
    lines += ["","## Highest-priority edge review samples","","| Edge | Relationship | Morpheme | Score | Source rows | Reasons |","|---|---|---|---:|---|---|"]
    for x in edge_rows[:max(0,a.markdown_samples)]:
        ev=x.get("source_evidence",{})
        lines.append(f"| {x['edge_id']} | {x['source_node_id']} → {x['target_node_id']} | {x.get('morpheme','')} | {x['review_priority_score']} | {', '.join(map(str,ev.get('source_rows',[])))} | {', '.join(x['audit_reasons'])} |")
    for reason in EDGE_REASONS:
        lines += ["",f"## Sample edges: {reason}","","| Edge | Relationship | Morpheme | Dataset | Source rows |","|---|---|---|---|---|"]
        for x in edge_reason_samples[reason]:
            ev=x.get("source_evidence",{})
            lines.append(f"| {x['edge_id']} | {x['source_node_id']} → {x['target_node_id']} | {x.get('morpheme','')} | {ev.get('dataset','unknown')} | {', '.join(map(str,ev.get('source_rows',[])))} |")
    a.report.write_text("\n".join(lines)+"\n",encoding="utf-8")

if __name__=="__main__": main()
