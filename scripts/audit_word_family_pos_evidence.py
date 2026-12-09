#!/usr/bin/env python3
"""Audit POS evidence and likely inflection-sensitive edges across the full graph."""
import argparse, json
from collections import Counter
from pathlib import Path

NODE_REASON_ORDER = (
    "assigned_pos_not_in_wordnet_pos",
    "multiple_morphynet_pos_assignments",
    "unknown_assigned_pos_with_morphynet_evidence",
)
EDGE_REASONS = (
    "edge_pos_not_supported_by_wordnet",
    "endpoint_pos_evidence_needs_review",
    "possible_inflectional_or_comparative_suffix_needs_review",
)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--graph",type=Path,required=True)
    p.add_argument("--out-json",type=Path,default=Path("build/word-family-pos-evidence-review.json"))
    p.add_argument("--report",type=Path,default=Path("build/word-family-pos-evidence-review.md"))
    p.add_argument("--markdown-samples",type=int,default=25)
    a=p.parse_args()
    graph=json.loads(a.graph.read_text(encoding="utf-8"))
    node_rows=[]; node_counts=Counter()
    for n in graph.get("nodes",[]):
        lex=n.get("lexical_evidence",{}); pos=n.get("pos"); wn=lex.get("wordnet_pos",[]); mn=lex.get("morphynet_pos",[])
        reasons=[]
        if wn and pos not in wn: reasons.append(NODE_REASON_ORDER[0])
        if len(mn)>1: reasons.append(NODE_REASON_ORDER[1])
        if pos=="unknown" and mn: reasons.append(NODE_REASON_ORDER[2])
        if not reasons: continue
        for reason in reasons: node_counts[reason]+=1
        node_rows.append({
            "node_id":n.get("node_id"),"lemma":n.get("lemma"),"pos":pos,
            "boku_status":n.get("boku_status"),"placeholder":n.get("placeholder",False),
            "wordnet_pos":wn,"morphynet_pos":mn,"validation_status":lex.get("validation_status"),
            "review_reasons":lex.get("review_reasons",[]),"audit_reasons":reasons,
            "wordnet_senses":lex.get("wordnet_senses",[]),
        })
    edge_rows=[]; edge_counts=Counter(); suffix_counts=Counter(); edge_reason_samples={r:[] for r in EDGE_REASONS}
    for e in graph.get("edges",[]):
        warnings=e.get("validation",{}).get("review_reasons",[])
        reasons=[r for r in EDGE_REASONS if r in warnings]
        if not reasons: continue
        row={
            "edge_id":e["edge_id"],"source_node_id":e["source_node_id"],"target_node_id":e["target_node_id"],
            "source_lemma":e.get("source_lemma"),"target_lemma":e.get("target_lemma"),
            "source_pos":e.get("source_pos"),"target_pos":e.get("target_pos"),
            "relation_kind":e.get("relation_kind"),"morpheme_type":e.get("morpheme_type"),
            "morpheme":e.get("morpheme"),"source_evidence":e.get("source_evidence",{}),
            "validation":e.get("validation",{}),"review_status":e.get("review_status"),
            "approved":e.get("approved",False),"audit_reasons":reasons,
        }
        edge_rows.append(row)
        for reason in reasons:
            edge_counts[reason]+=1
            if len(edge_reason_samples[reason])<max(0,a.markdown_samples):
                edge_reason_samples[reason].append(row)
        if "possible_inflectional_or_comparative_suffix_needs_review" in reasons:
            suffix_counts[(e.get("morpheme_type") or "unknown",e.get("morpheme") or "unknown")]+=1
    node_rows.sort(key=lambda x:(x["lemma"] or "",x["pos"] or "",x["node_id"] or ""))
    edge_rows.sort(key=lambda x:(x["source_lemma"] or "",x["target_lemma"] or "",x["edge_id"]))
    stats={
        "graph_nodes":len(graph.get("nodes",[])),"graph_edges":len(graph.get("edges",[])),
        "nodes_flagged":len(node_rows),"edges_flagged":len(edge_rows),
        "node_reason_counts":dict(node_counts),"edge_reason_counts":dict(edge_counts),
        "possible_inflection_suffix_counts":{f"{kind}:{morph}":count for (kind,morph),count in sorted(suffix_counts.items())},
    }
    out={
        "schema_version":1,"generated_by":"scripts/audit_word_family_pos_evidence.py",
        "policy":{"diagnostic_only":True,"wordnet_absence_is_not_proof_of_invalidity":True,
        "morphynet_multiple_pos_is_not_automatically_an_error":True,
        "possible_inflection_warnings_require_manual_relation_review":True,
        "source_provenance_is_preserved":True,"no_node_or_edge_is_approved_or_rejected":True},
        "stats":stats,"node_review_queue":node_rows,"edge_review_queue":edge_rows,
    }
    a.out_json.parent.mkdir(parents=True,exist_ok=True); a.report.parent.mkdir(parents=True,exist_ok=True)
    a.out_json.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Full-graph POS and inflection evidence audit","",
      "This report is diagnostic only. WordNet omissions and POS differences are review evidence, not proof that a word or relationship is invalid. Inflection-sensitive suffix warnings require individual relation review; no records are automatically accepted or rejected.","",
      "## Graph coverage","",
      f"- Graph nodes: **{stats['graph_nodes']:,}**","- Graph edges: **{stats['graph_edges']:,}**",
      f"- Nodes in POS evidence review: **{stats['nodes_flagged']:,}**",
      f"- Edges in POS / inflection review: **{stats['edges_flagged']:,}**","",
      "## Node review reasons","","| Reason | Nodes |","|---|---:|"]
    for reason,count in sorted(node_counts.items()): lines.append(f"| {reason} | {count:,} |")
    lines += ["","## Edge review reasons","","| Reason | Edges |","|---|---:|"]
    for reason,count in sorted(edge_counts.items()): lines.append(f"| {reason} | {count:,} |")
    lines += ["","## Possible inflection-sensitive suffixes","","| Morpheme type | Morpheme | Edges |","|---|---|---:|"]
    for (kind,morph),count in sorted(suffix_counts.items(),key=lambda x:(-x[1],x[0])):
        lines.append(f"| {kind} | {morph} | {count:,} |")
    for reason in EDGE_REASONS:
        lines += ["",f"## Sample edges: {reason}","","| Edge | Relationship | Morpheme | Dataset | Source rows |","|---|---|---|---|---|"]
        for e in edge_reason_samples[reason]:
            ev=e.get("source_evidence",{})
            lines.append(f"| {e['edge_id']} | {e['source_node_id']} → {e['target_node_id']} | {e.get('morpheme','')} | {ev.get('dataset','unknown')} | {', '.join(map(str,ev.get('source_rows',[])))} |")
    a.report.write_text("\n".join(lines)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
