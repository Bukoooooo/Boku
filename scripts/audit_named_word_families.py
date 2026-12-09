#!/usr/bin/env python3
"""Audit selected learner-relevant families for coverage and exploratory cluster splits."""
import argparse, json
from collections import defaultdict, Counter
from pathlib import Path

def edge_record(e):
    return {k:e.get(k) for k in (
        "edge_id","source_node_id","target_node_id","source_lemma","target_lemma",
        "source_pos","target_pos","relation_kind","morpheme_type","morpheme",
        "source_evidence","validation","partition_status","review_status","approved"
    )}

def node_record(n):
    lex=n.get("lexical_evidence",{})
    return {
        "node_id":n["node_id"],"lemma":n.get("lemma"),"pos":n.get("pos"),
        "boku_status":n.get("boku_status"),"placeholder":n.get("placeholder",False),
        "scowl_attested":lex.get("scowl_attested"),"wordnet_pos":lex.get("wordnet_pos",[]),
        "morphynet_pos":lex.get("morphynet_pos",[]),"wordnet_sense_count":len(lex.get("wordnet_senses",[])),
        "validation_status":lex.get("validation_status"),"review_required":lex.get("review_required"),
        "review_reasons":lex.get("review_reasons",[]),"exploratory_cluster_ids":n.get("exploratory_cluster_ids",[]),
        "source_component_indices":n.get("source_component_indices",[]),
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--graph",type=Path,required=True)
    p.add_argument("--seeds",type=Path,required=True)
    p.add_argument("--out-json",type=Path,default=Path("build/word-family-named-family-audit.json"))
    p.add_argument("--report",type=Path,default=Path("build/word-family-named-family-audit.md"))
    p.add_argument("--max-cluster-edges",type=int,default=5000)
    p.add_argument("--external-evidence",type=Path)
    a=p.parse_args()
    graph=json.loads(a.graph.read_text(encoding="utf-8"))
    seed_data=json.loads(a.seeds.read_text(encoding="utf-8"))
    evidence_data=json.loads(a.external_evidence.read_text(encoding="utf-8")) if a.external_evidence else {"evidence_notes": []}
    evidence_by_family={x["family_id"]:x for x in evidence_data.get("evidence_notes",[])}
    nodes=graph.get("nodes",[]); edges=graph.get("edges",[])
    edge_by_id={e["edge_id"]:e for e in edges}
    by_lemma=defaultdict(list); by_id={n["node_id"]:n for n in nodes}
    for n in nodes: by_lemma[n.get("lemma","")].append(n)
    clusters={c["cluster_id"]:c for c in graph.get("exploratory_clusters",[])}
    def summarize_nodes(member_node_ids):
        profiles=[node_record(by_id[nid]) for nid in member_node_ids if nid in by_id]
        validation=Counter(x.get("validation_status") or "missing" for x in profiles)
        pos_flags=Counter(reason for x in profiles for reason in x.get("review_reasons",[]))
        return profiles,dict(sorted(validation.items())),dict(sorted(pos_flags.items()))
    def summarize_edges(records):
        statuses=Counter((e.get("validation") or {}).get("status","missing") for e in records)
        reasons=Counter(r for e in records for r in (e.get("validation") or {}).get("review_reasons",[]))
        relations=Counter(e.get("relation_kind","unknown") for e in records)
        morphemes=Counter("{}:{}".format(e.get("morpheme_type","unknown"),e.get("morpheme","")) for e in records)
        return {"validation_status_counts":dict(sorted(statuses.items())),
                "review_reason_counts":dict(sorted(reasons.items())),
                "relation_kind_counts":dict(sorted(relations.items())),
                "morpheme_counts":dict(sorted(morphemes.items()))}
    families=[]
    for seed in seed_data.get("families",[]):
        expected=list(dict.fromkeys(seed.get("expected_lemmas",[])))
        found=[lemma for lemma in expected if by_lemma.get(lemma)]
        missing=[lemma for lemma in expected if not by_lemma.get(lemma)]
        lemma_clusters={}
        selected_cluster_ids=set()
        expected_node_ids=set()
        for lemma in found:
            ids=[]
            for n in by_lemma[lemma]:
                expected_node_ids.add(n["node_id"])
                for cid in n.get("exploratory_cluster_ids",[]):
                    ids.append(cid); selected_cluster_ids.add(cid)
            lemma_clusters[lemma]=sorted(set(ids))
        cluster_groups=[]
        cluster_member_profiles=[]
        for cid in sorted(selected_cluster_ids):
            c=clusters.get(cid,{})
            cluster_member_ids=sorted(c.get("member_node_ids",[]))
            member_profiles,node_validation_counts,node_review_reason_counts=summarize_nodes(cluster_member_ids)
            cluster_edges=[edge_by_id[eid] for eid in c.get("edge_ids",[]) if eid in edge_by_id]
            edge_summary=summarize_edges(cluster_edges)
            cluster_member_profiles.extend(member_profiles)
            cluster_groups.append({
                "cluster_id":cid,
                "expected_lemmas_in_cluster":[lemma for lemma in found if cid in lemma_clusters.get(lemma,[])],
                "member_count":c.get("member_count",0),"edge_count":len(c.get("edge_ids",[])),
                "anchor_node_ids":c.get("anchor_node_ids",[]),
                "review_reasons":c.get("review_reasons",[]),
                "boundary_status":c.get("boundary_status","unknown"),
                "member_validation_status_counts":node_validation_counts,
                "member_review_reason_counts":node_review_reason_counts,
                "edge_validation_summary":edge_summary,
            })
        member_ids=set()
        for cid in selected_cluster_ids:
            member_ids.update(clusters.get(cid,{}).get("member_node_ids",[]))
        cluster_edge_ids=set()
        for cid in selected_cluster_ids:
            cluster_edge_ids.update(clusters.get(cid,{}).get("edge_ids",[]))
        family_edges=[edge_by_id[eid] for eid in cluster_edge_ids if eid in edge_by_id]
        boundary_edges=[e for e in edges if (e["source_node_id"] in member_ids or e["target_node_id"] in member_ids) and e["edge_id"] not in cluster_edge_ids]
        expected_edges=[e for e in edges if e.get("source_lemma") in expected or e.get("target_lemma") in expected]
        family_edges.sort(key=lambda e:(e.get("source_lemma",""),e.get("target_lemma",""),e.get("edge_id","")))
        boundary_edges.sort(key=lambda e:(e.get("source_lemma",""),e.get("target_lemma",""),e.get("edge_id","")))
        expected_edges.sort(key=lambda e:(e.get("source_lemma",""),e.get("target_lemma",""),e.get("edge_id","")))
        truncated=len(family_edges)>max(0,a.max_cluster_edges)
        shown_family_edges=family_edges[:max(0,a.max_cluster_edges)]
        pos_multiplicity={lemma:sorted({n.get("pos","unknown") for n in by_lemma[lemma]}) for lemma in found}
        review_flags=[]
        if missing: review_flags.append("expected_forms_missing_from_graph")
        if len(selected_cluster_ids)>1: review_flags.append("expected_forms_span_multiple_exploratory_clusters")
        if any(len(pos)>1 for pos in pos_multiplicity.values()): review_flags.append("expected_forms_have_multiple_pos_nodes")
        if any(e.get("validation",{}).get("review_reasons") for e in expected_edges): review_flags.append("expected_form_edges_have_validation_warnings")
        if boundary_edges: review_flags.append("cross_cluster_boundary_edges_present")
        external_note=evidence_by_family.get(seed["family_id"])
        families.append({
            "family_id":seed["family_id"],"display_name":seed.get("display_name",seed["family_id"]),
            "expected_lemmas":expected,"expected_lemmas_found":found,"expected_lemmas_missing":missing,
            "lemma_cluster_membership":lemma_clusters,"cluster_groups":cluster_groups,
            "selected_cluster_ids":sorted(selected_cluster_ids),
            "expected_form_node_profiles":[node_record(n) for lemma in found for n in by_lemma[lemma]],
            "cluster_member_node_profiles":cluster_member_profiles,
            "expected_form_pos_variants":pos_multiplicity,
            "expected_form_edge_records":[edge_record(e) for e in expected_edges],
            "exploratory_cluster_edge_records":[edge_record(e) for e in shown_family_edges],
            "exploratory_cluster_edges_total":len(family_edges),
            "boundary_edge_records":[edge_record(e) for e in boundary_edges],
            "boundary_edges_total":len(boundary_edges),
            "external_evidence_note":external_note,
            "exploratory_cluster_edges_truncated":truncated,
            "review_flags":review_flags,"human_decision":"pending","approved":False,
            "diagnostic_only":True,
        })
    stats={
        "families_audited":len(families),
        "families_spanning_multiple_exploratory_clusters":sum("expected_forms_span_multiple_exploratory_clusters" in f["review_flags"] for f in families),
        "families_with_missing_expected_forms":sum(bool(f["expected_lemmas_missing"]) for f in families),
        "expected_lemmas_total":sum(len(f["expected_lemmas"]) for f in families),
        "expected_lemmas_found":sum(len(f["expected_lemmas_found"]) for f in families),
        "expected_lemmas_missing":sum(len(f["expected_lemmas_missing"]) for f in families),
        "expected_form_edge_records":sum(len(f["expected_form_edge_records"]) for f in families),
        "cluster_edge_records_emitted":sum(len(f["exploratory_cluster_edge_records"]) for f in families),
        "boundary_edge_records_emitted":sum(len(f["boundary_edge_records"]) for f in families),
        "families_with_external_evidence_notes":sum(bool(f["external_evidence_note"]) for f in families),
    }
    out={"schema_version":2,"generated_by":"scripts/audit_named_word_families.py",
         "policy":{"diagnostic_only":True,"seed_forms_are_not_approved_family_membership":True,
         "cluster_connectivity_is_not_linguistic_proof":True,"spelling_similarity_does_not_create_edges":True,
         "missing_expected_form_is_a_coverage_flag_not_a_rejection":True,
         "all_relationships_remain_candidates":True,"etymological_evidence_does_not_imply_direct_english_derivation_edges":True},
         "stats":stats,"families":families}
    a.out_json.parent.mkdir(parents=True,exist_ok=True); a.report.parent.mkdir(parents=True,exist_ok=True)
    a.out_json.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Named word-family coverage audit","",
      "This is a targeted research audit, not a family approval list. Expected forms are test inputs. A shared cluster does not prove a family, and separate clusters do not prove unrelatedness. No edge is created from spelling similarity.","",
      "## Summary","",f"- Families audited: **{stats['families_audited']}**",
      f"- Families spanning multiple exploratory clusters: **{stats['families_spanning_multiple_exploratory_clusters']}**",
      f"- Families with missing expected forms: **{stats['families_with_missing_expected_forms']}**",
      f"- Expected forms found: **{stats['expected_lemmas_found']} / {stats['expected_lemmas_total']}**",
      f"- Expected-form edge records: **{stats['expected_form_edge_records']}**",
      f"- Cluster edge records emitted: **{stats['cluster_edge_records_emitted']}**",""]
    for f in families:
        lines += [f"## {f['display_name']}","",
          f"- Expected forms found: {len(f['expected_lemmas_found'])} / {len(f['expected_lemmas'])}",
          f"- Missing forms: {', '.join(f['expected_lemmas_missing']) or 'none'}",
          f"- Exploratory clusters: {', '.join(f['selected_cluster_ids']) or 'none'}",
          f"- Review flags: {', '.join(f['review_flags']) or 'none'}","",
          "| Expected lemma | Node IDs | POS variants | Cluster IDs |","|---|---|---|---|"]
        for lemma in f["expected_lemmas"]:
            profiles=[x for x in f["expected_form_node_profiles"] if x["lemma"]==lemma]
            lines.append(f"| {lemma} | {', '.join(x['node_id'] for x in profiles) or 'not found'} | {', '.join(f['expected_form_pos_variants'].get(lemma,[])) or 'none'} | {', '.join(f['lemma_cluster_membership'].get(lemma,[])) or 'none'} |")
        lines += ["","### Exploratory cluster split","","| Cluster | Expected forms present | Members | Edges | Boundary status |","|---|---|---:|---:|---|"]
        for c in f["cluster_groups"]:
            lines.append(f"| {c['cluster_id']} | {', '.join(c['expected_lemmas_in_cluster'])} | {c['member_count']} | {c['edge_count']} | {c['boundary_status']} |")
        note=f.get("external_evidence_note")
        if note:
            lines += ["","### External etymological evidence","",f"- Etymological base: {note.get('etymological_base','not specified')}",f"- Interpretation: {note.get('interpretation','')}",f"- Review recommendation: {note.get('review_recommendation','')}",f"- Human decision: {note.get('human_decision','pending')}","","| Source | Evidence summary | URL |","|---|---|---|"]
            for source in note.get("sources",[]):
                lines.append(f"| {source.get('source_name','')} | {source.get('claim','')} | {source.get('url','')} |")
        lines += ["","### Source-backed relationships","","| Edge | Relationship | Morpheme | Dataset | Source rows | Warnings |","|---|---|---|---|---|---|"]
        for e in f["expected_form_edge_records"]:
            ev=e.get("source_evidence",{}); val=e.get("validation",{})
            lines.append(f"| {e['edge_id']} | {e['source_node_id']} → {e['target_node_id']} | {e.get('morpheme','')} | {ev.get('dataset','unknown')} | {', '.join(map(str,ev.get('source_rows',[])))} | {', '.join(val.get('review_reasons',[]))} |")
        if not f["expected_form_edge_records"]: lines.append("| none | | | | | |")
        lines += ["","### Boundary edges touching selected clusters","","| Edge | Relationship | Partition status | Dataset | Source rows | Warnings |","|---|---|---|---|---|---|"]
        for e in f["boundary_edge_records"]:
            ev=e.get("source_evidence",{}); val=e.get("validation",{})
            lines.append(f"| {e['edge_id']} | {e['source_node_id']} → {e['target_node_id']} | {e.get('partition_status','')} | {ev.get('dataset','unknown')} | {', '.join(map(str,ev.get('source_rows',[])))} | {', '.join(val.get('review_reasons',[]))} |")
        if not f["boundary_edge_records"]: lines.append("| none | | | | | |")
        lines.append("")
    a.report.write_text("\n".join(lines)+"\n",encoding="utf-8")

if __name__=="__main__": main()
