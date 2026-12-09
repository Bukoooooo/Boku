#!/usr/bin/env python3
"""Build evidence-linked, POS-aware diagnostic dossiers for boundary review."""
import argparse, json
from collections import defaultdict
from pathlib import Path

def node_profile(node):
    lexical = node.get("lexical_evidence", {})
    pos = node.get("pos")
    wn = lexical.get("wordnet_pos", [])
    support = "wordnet_pos_unavailable" if not wn else (
        "wordnet_pos_supported" if pos in wn else "assigned_pos_not_supported_by_wordnet"
    )
    return {
        "node_id": node.get("node_id"), "lemma": node.get("lemma"), "pos": pos,
        "boku_status": node.get("boku_status"), "placeholder": node.get("placeholder", False),
        "pos_support_status": support, "scowl_attested": lexical.get("scowl_attested"),
        "wordnet_pos": wn, "morphynet_pos": lexical.get("morphynet_pos", []),
        "validation_status": lexical.get("validation_status"),
        "review_required": lexical.get("review_required"),
        "review_reasons": lexical.get("review_reasons", []),
        "wordnet_senses": lexical.get("wordnet_senses", []),
    }

def edge_summary(edge):
    return {k: edge.get(k) for k in (
        "edge_id", "source_node_id", "target_node_id", "source_lemma", "target_lemma",
        "source_pos", "target_pos", "relation_kind", "morpheme_type", "morpheme",
        "source_evidence", "validation", "partition_status", "review_status", "approved"
    )}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--graph",type=Path,required=True)
    p.add_argument("--review",type=Path,required=True)
    p.add_argument("--out-json",type=Path,default=Path("build/word-family-boundary-case-studies.json"))
    p.add_argument("--report",type=Path,default=Path("build/word-family-boundary-case-studies.md"))
    p.add_argument("--limit",type=int,default=50)
    p.add_argument("--bridges-per-cluster",type=int,default=5)
    p.add_argument("--edges-per-bridge",type=int,default=20)
    a=p.parse_args()
    graph=json.loads(a.graph.read_text(encoding="utf-8"))
    review=json.loads(a.review.read_text(encoding="utf-8"))
    nodes={n["node_id"]:n for n in graph.get("nodes",[])}
    incident=defaultdict(list)
    for edge in graph.get("edges",[]):
        incident[edge["source_node_id"]].append(edge)
        if edge["target_node_id"] != edge["source_node_id"]:
            incident[edge["target_node_id"]].append(edge)
    selected=[c for c in review.get("prioritized_clusters",[])
              if c.get("max_anchor_balance_score",0)>=2 and c.get("anchor_separating_bridge_details")]
    cases=[]
    for cluster in selected[:max(0,a.limit)]:
        anchors=[node_profile(nodes[nid]) for nid in cluster.get("anchor_node_ids",[]) if nid in nodes]
        lemma_pos=defaultdict(set)
        for item in anchors: lemma_pos[item["lemma"]].add(item["pos"])
        same_pos={lemma:sorted(pos) for lemma,pos in lemma_pos.items() if len(pos)>1}
        mismatches=[x["node_id"] for x in anchors if x["pos_support_status"]=="assigned_pos_not_supported_by_wordnet"]
        bridges=sorted(cluster["anchor_separating_bridge_details"],
            key=lambda b:(-b.get("anchor_balance_score",0),-b.get("distinct_parent_count",0),-b.get("degree",0),b.get("node_id",""))
        )[:max(0,a.bridges_per_cluster)]
        bridge_cases=[]
        for bridge in bridges:
            rows=sorted(incident.get(bridge["node_id"],[]),
                key=lambda e:(e.get("source_lemma",""),e.get("target_lemma",""),e.get("morpheme",""),e.get("edge_id","")))
            shown=rows[:max(0,a.edges_per_bridge)]
            groups=bridge.get("separated_anchor_groups",[])
            bridge_cases.append({
                "node_id":bridge["node_id"],
                "node_profile":node_profile(nodes[bridge["node_id"]]) if bridge["node_id"] in nodes else None,
                "degree":bridge.get("degree",0),"is_anchor":bridge.get("is_anchor",False),
                "incoming_edge_count":bridge.get("incoming_edge_count",0),
                "distinct_parent_count":bridge.get("distinct_parent_count",0),
                "anchor_balance_score":bridge.get("anchor_balance_score",0),
                "separated_component_count":bridge.get("separated_component_count",0),
                "separated_anchor_lemma_count":bridge.get("separated_anchor_lemma_count",0),
                "separated_anchor_node_count":bridge.get("separated_anchor_node_count",0),
                "separated_anchor_groups":groups,
                "anchor_group_profiles":[[node_profile(nodes[nid]) for nid in group if nid in nodes] for group in groups],
                "incident_edge_count":len(rows),"incident_edges_truncated":len(rows)>len(shown),
                "incident_edges":[edge_summary(e) for e in shown],
            })
        cases.append({
            "cluster_id":cluster["cluster_id"],"source_component_index":cluster["source_component_index"],
            "member_count":cluster["member_count"],"edge_count":cluster["edge_count"],
            "anchor_node_ids":cluster.get("anchor_node_ids",[]),"anchor_lemmas":cluster.get("anchor_lemmas",[]),
            "anchor_node_profiles":anchors,"same_lemma_multiple_pos_anchor_groups":same_pos,
            "anchors_with_pos_not_supported_by_wordnet":mismatches,
            "review_reasons":cluster.get("review_reasons",[]),
            "triage_priority_score":cluster.get("triage_priority_score",0),
            "max_anchor_balance_score":cluster.get("max_anchor_balance_score",0),
            "balanced_anchor_bridge_count":cluster.get("balanced_anchor_bridge_count",0),
            "multi_parent_balanced_anchor_bridge_count":cluster.get("multi_parent_balanced_anchor_bridge_count",0),
            "bridge_cases":bridge_cases,"triage_only":True,"human_decision":"pending","approved":False,
        })
    stats={
        "clusters_with_balanced_bridge_hints":sum(c.get("max_anchor_balance_score",0)>=2 for c in review.get("prioritized_clusters",[])),
        "case_studies_emitted":len(cases),"bridge_cases_emitted":sum(len(c["bridge_cases"]) for c in cases),
        "incident_edge_records_emitted":sum(len(b["incident_edges"]) for c in cases for b in c["bridge_cases"]),
        "anchor_node_profiles_emitted":sum(len(c["anchor_node_profiles"]) for c in cases),
        "anchors_with_pos_not_supported_by_wordnet":sum(len(c["anchors_with_pos_not_supported_by_wordnet"]) for c in cases),
        "cases_with_same_lemma_multiple_pos_anchors":sum(bool(c["same_lemma_multiple_pos_anchor_groups"]) for c in cases),
    }
    out={"schema_version":2,"generated_by":"scripts/build_word_family_boundary_case_studies.py",
         "policy":{"diagnostic_only":True,"structural_bridges_are_not_linguistic_proof":True,
         "wordnet_pos_mismatch_is_an_evidence_flag_not_a_rejection":True,
         "source_edges_and_full_provenance_are_preserved_not_rewritten":True,
         "no_family_or_edge_decisions_are_approved":True},"stats":stats,"case_studies":cases}
    a.out_json.parent.mkdir(parents=True,exist_ok=True); a.report.parent.mkdir(parents=True,exist_ok=True)
    a.out_json.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Word-family boundary case studies","",
      "These are evidence-linked structural diagnostics, not family-boundary decisions. A bridge does not prove that source relationships are wrong or that a family should be split.","",
      "WordNet POS mismatches are evidence flags, not proof that a source annotation is wrong. WordNet coverage and POS conventions are incomplete; inspect lexical evidence before deciding.","",
      "## Summary","",
      f"- Balanced-bridge clusters: **{stats['clusters_with_balanced_bridge_hints']:,}**",
      f"- Case studies: **{stats['case_studies_emitted']:,}**",
      f"- Bridge cases: **{stats['bridge_cases_emitted']:,}**",
      f"- Incident source-edge records: **{stats['incident_edge_records_emitted']:,}**",
      f"- Anchor node profiles: **{stats['anchor_node_profiles_emitted']:,}**",
      f"- Anchor POS assignments not supported by WordNet: **{stats['anchors_with_pos_not_supported_by_wordnet']:,}**",
      f"- Cases with same-lemma, multiple-POS anchors: **{stats['cases_with_same_lemma_multiple_pos_anchors']:,}**",""]
    for case in cases:
        lines += [f"## {case['cluster_id']}","",
          f"- Members / edges: {case['member_count']:,} / {case['edge_count']:,}",
          f"- Boku anchors: {', '.join(case['anchor_node_ids']) or 'none'}",
          f"- Priority score: {case['triage_priority_score']}; maximum anchor balance: {case['max_anchor_balance_score']}",
          f"- Review reasons: {', '.join(case['review_reasons']) or 'structural review'}",
          f"- Anchor POS mismatches against WordNet: {', '.join(case['anchors_with_pos_not_supported_by_wordnet']) or 'none'}",
          f"- Same lemma with multiple anchor POS: {json.dumps(case['same_lemma_multiple_pos_anchor_groups'],ensure_ascii=False) if case['same_lemma_multiple_pos_anchor_groups'] else 'none'}",
          "","| Anchor node | Assigned POS | WordNet POS | MorphyNet POS | Boku status | Validation |","|---|---|---|---|---|---|"]
        for x in case["anchor_node_profiles"]:
            lines.append(f"| {x['node_id']} | {x['pos']} | {', '.join(x['wordnet_pos']) or 'none'} | {', '.join(x['morphynet_pos']) or 'none'} | {x['boku_status']} | {x['validation_status']} |")
        lines.append("")
        for bridge in case["bridge_cases"]:
            lines += [f"### Bridge: {bridge['node_id']}",
              f"- Degree: {bridge['degree']}; incoming edges: {bridge['incoming_edge_count']}; distinct parents: {bridge['distinct_parent_count']}",
              f"- Anchor balance: {bridge['anchor_balance_score']}; separated components: {bridge['separated_component_count']}",
              f"- POS-specific anchor groups: {' / '.join('['+', '.join(g)+']' for g in bridge['separated_anchor_groups'])}",
              f"- Bridge POS evidence: {bridge.get('node_profile',{}).get('pos_support_status','unavailable')}",
              f"- Incident source edges shown: {len(bridge['incident_edges'])} of {bridge['incident_edge_count']}",
              "","| Edge | Relationship | Morpheme | Dataset and source rows | Validation warnings |","|---|---|---|---|---|"]
            for edge in bridge["incident_edges"]:
                ev=edge.get("source_evidence",{}); val=edge.get("validation",{})
                lines.append(f"| {edge['edge_id']} | {edge['source_node_id']} → {edge['target_node_id']} | {edge.get('morpheme','')} | {ev.get('dataset','unknown')}: {', '.join(map(str,ev.get('source_rows',[])))} | {', '.join(val.get('review_reasons',[]))} |")
            lines.append("")
    a.report.write_text("\n".join(lines)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
