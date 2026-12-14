"""Pure, testable OEWN synset/sense relation graph extraction and comparison."""
from __future__ import annotations
import hashlib
from collections import Counter, defaultdict

SYNSET_RELATIONS={
 "also","attribute","causes","domain_region","domain_topic","entails","exemplifies",
 "hypernym","mero_member","mero_part","mero_substance","similar",
}
SENSE_RELATIONS={
 "agent","also","antonym","body_part","by_means_of","derivation","destination","event",
 "exemplifies","instrument","location","material","participle","pertainym","property",
 "result","similar","state","undergoer","uses","vehicle",
}

def _edges(records, fields, level):
    edges=set(); malformed=Counter(); per_type=Counter(); sources=0
    for source,record in records.items():
        if not isinstance(record,dict): malformed["non_object_record"]+=1; continue
        sources+=1
        for rel in fields:
            if rel not in record: continue
            targets=record[rel]
            if not isinstance(targets,list):
                malformed[level+":"+rel+":not_list"]+=1; continue
            for target in targets:
                if not isinstance(target,str) or not target:
                    malformed[level+":"+rel+":invalid_target"]+=1; continue
                edges.add((str(source),rel,target))
                per_type[rel]+=1
    return {"edges":edges,"per_type":per_type,"malformed":malformed,"sources":sources}

def _sense_records(entries):
    result={}
    for lemma_key,buckets in entries.items():
        if not isinstance(buckets,dict): continue
        for entry in buckets.values():
            if not isinstance(entry,dict): continue
            for sense in entry.get("sense",[]) or []:
                if not isinstance(sense,dict): continue
                sid=sense.get("id")
                if isinstance(sid,str) and sid:
                    if sid in result: raise ValueError("Duplicate sense identifier")
                    result[sid]=sense
    return result

SYNSET_INVERSES={
 "hypernym":"hyponym","hyponym":"hypernym",
 "instance_hypernym":"instance_hyponym","instance_hyponym":"instance_hypernym",
 "causes":"is_caused_by","is_caused_by":"causes",
 "entails":"is_entailed_by","is_entailed_by":"entails",
 "domain_region":"has_domain_region","has_domain_region":"domain_region",
 "domain_topic":"has_domain_topic","has_domain_topic":"domain_topic",
 "exemplifies":"is_exemplified_by","is_exemplified_by":"exemplifies",
 "mero_member":"holo_member","holo_member":"mero_member",
 "mero_part":"holo_part","holo_part":"mero_part",
 "mero_substance":"holo_substance","holo_substance":"mero_substance",
 "attribute":"attribute","similar":"similar",
}
SENSE_INVERSES={
 "domain_region":"has_domain_region","has_domain_region":"domain_region",
 "domain_topic":"has_domain_topic","has_domain_topic":"domain_topic",
 "antonym":"antonym","also":"also","derivation":"derivation","similar":"similar",
 "exemplifies":"is_exemplified_by","is_exemplified_by":"exemplifies",
}

def _expand_inverse(graph, inverse_map, valid_targets):
    edges=set(graph["edges"])
    stored_count=len(edges)
    for source,rel,target in tuple(edges):
        inverse=inverse_map.get(rel)
        if inverse and target in valid_targets:
            edges.add((target,inverse,source))
    graph["stored_edge_count"]=stored_count
    graph["inverse_edges_added_count"]=len(edges)-stored_count
    graph["edges"]=edges
    graph["per_type"]=Counter(rel for _,rel,_ in edges)

def extract_graphs(entries,synsets):
    senses=_sense_records(entries)
    synset_graph=_edges(synsets,SYNSET_RELATIONS,"synset")
    sense_graph=_edges(senses,SENSE_RELATIONS,"sense")
    _expand_inverse(synset_graph,SYNSET_INVERSES,set(synsets))
    _expand_inverse(sense_graph,SENSE_INVERSES,set(senses))
    return {"synset":synset_graph,"sense":sense_graph}

def sense_target_resolution(entries,synsets):
    senses=_sense_records(entries)
    counts=defaultdict(Counter)
    for sense in senses.values():
        for rel in SENSE_RELATIONS:
            targets=sense.get(rel,[])
            if not isinstance(targets,list): continue
            for target in targets:
                if not isinstance(target,str): continue
                kind="sense" if target in senses else ("synset" if target in synsets else "unresolved")
                counts[rel][kind]+=1
    return {rel:dict(sorted(values.items())) for rel,values in sorted(counts.items())}

def _hash(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def _diff_level(before,after):
    old,new=before["edges"],after["edges"]
    removed=old-new; added=new-old
    def counts(edges):
        c=Counter(rel for _,rel,_ in edges)
        return dict(sorted(c.items()))
    return {
      "before_edge_count":len(old),"after_edge_count":len(new),
      "stored_source_edges_before":before["stored_edge_count"],
      "stored_source_edges_after":after["stored_edge_count"],
      "inverse_edges_added_before":before["inverse_edges_added_count"],
      "inverse_edges_added_after":after["inverse_edges_added_count"],
      "removed_edge_count":len(removed),"added_edge_count":len(added),
      "net_change":len(new)-len(old),
      "before_edge_count_by_relation":dict(sorted(before["per_type"].items())),
      "after_edge_count_by_relation":dict(sorted(after["per_type"].items())),
      "removed_edge_count_by_relation":counts(removed),
      "added_edge_count_by_relation":counts(added),
      "malformed_before":dict(sorted(before["malformed"].items())),
      "malformed_after":dict(sorted(after["malformed"].items())),
      "source_records_before":before["sources"],"source_records_after":after["sources"],
      "sample_removed_edge_hashes":[_hash("|".join(e)) for e in sorted(removed)[:20]],
      "sample_added_edge_hashes":[_hash("|".join(e)) for e in sorted(added)[:20]],
    }

def compare_graphs(before,after):
    return {
      "levels":{level:_diff_level(before[level],after[level]) for level in ("synset","sense")},
      "combined_before_edge_count":sum(len(before[x]["edges"]) for x in ("synset","sense")),
      "combined_after_edge_count":sum(len(after[x]["edges"]) for x in ("synset","sense")),
      "combined_removed_edge_count":sum(len(before[x]["edges"]-after[x]["edges"]) for x in ("synset","sense")),
      "combined_added_edge_count":sum(len(after[x]["edges"]-before[x]["edges"]) for x in ("synset","sense")),
      "combined_net_change":sum(len(after[x]["edges"])-len(before[x]["edges"]) for x in ("synset","sense")),
    }

def relation_source_overlap(before_entries,after_entries,relation,words=None):
    def source_map(entries):
        result={}
        for lemma,buckets in entries.items():
            normalized=" ".join(str(lemma).replace("_"," ").casefold().split())
            if words is not None and normalized not in words: continue
            if not isinstance(buckets,dict): continue
            for entry in buckets.values():
                if not isinstance(entry,dict): continue
                for sense in entry.get("sense",[]) or []:
                    if not isinstance(sense,dict): continue
                    sid=sense.get("id"); targets=sense.get(relation)
                    if isinstance(sid,str) and isinstance(targets,list) and targets:
                        result[sid]=set(t for t in targets if isinstance(t,str))
        return result
    before=source_map(before_entries); after=source_map(after_entries)
    shared=set(before)&set(after)
    changed={sid for sid in shared if before[sid]!=after[sid]}
    return {
      "source_senses_before":len(before),"source_senses_after":len(after),
      "shared_source_senses":len(shared),
      "before_only_source_senses":len(set(before)-set(after)),
      "after_only_source_senses":len(set(after)-set(before)),
      "shared_sources_with_target_set_changes":len(changed),
      "shared_sources_with_identical_target_sets":len(shared-changed),
      "before_target_count":sum(len(v) for v in before.values()),
      "after_target_count":sum(len(v) for v in after.values()),
      "sample_changed_source_locator_hashes":[_hash(x) for x in sorted(changed)[:20]],
    }

def build_boku_edge_review_queue(words,before_entries,after_entries,before_graph,after_graph):
    sense_terms=defaultdict(set); synset_terms=defaultdict(set)
    for entries in (before_entries,after_entries):
        for lemma,buckets in entries.items():
            normalized=" ".join(str(lemma).replace("_"," ").casefold().split())
            if normalized not in words or not isinstance(buckets,dict): continue
            term_hash=_hash(normalized)
            for entry in buckets.values():
                if not isinstance(entry,dict): continue
                for sense in entry.get("sense",[]) or []:
                    if not isinstance(sense,dict): continue
                    sid=sense.get("id"); synset=sense.get("synset")
                    if isinstance(sid,str): sense_terms[sid].add(term_hash)
                    if isinstance(synset,str): synset_terms[synset].add(term_hash)
    rows=[]
    for level,term_map in (("synset",synset_terms),("sense",sense_terms)):
        before=before_graph[level]["edges"]; after=after_graph[level]["edges"]
        for status,edges in (("removed",before-after),("added",after-before)):
            for source,relation,target in edges:
                affected=term_map.get(source,set())|term_map.get(target,set())
                if not affected: continue
                edge_payload="|".join((level,source,relation,target))
                rows.append({
                  "graph_level":level,"change":status,"relation_type":relation,
                  "edge_locator_sha256":_hash(edge_payload),
                  "source_locator_sha256":_hash(source),
                  "target_locator_sha256":_hash(target),
                  "affected_boku_term_locator_sha256s":sorted(affected),
                  "review_status":"needs_review",
                })
    rows.sort(key=lambda row:(row["graph_level"],row["change"],row["relation_type"],row["edge_locator_sha256"]))
    return {
      "policy":"hash_only_no_words_or_raw_record_identifiers",
      "review_rows":rows,
      "summary":{
        "total_review_rows":len(rows),
        "removed_rows":sum(r["change"]=="removed" for r in rows),
        "added_rows":sum(r["change"]=="added" for r in rows),
        "synset_rows":sum(r["graph_level"]=="synset" for r in rows),
        "sense_rows":sum(r["graph_level"]=="sense" for r in rows),
        "all_rows_need_review":all(r["review_status"]=="needs_review" for r in rows),
      }
    }

def build_private_boku_edge_review_queue(words,before_entries,after_entries,before_synsets,after_synsets,before_graph,after_graph):
    def indexes(entries,synsets):
        senses={}; term_senses=defaultdict(set); term_synsets=defaultdict(set)
        for lemma,buckets in entries.items():
            normalized=" ".join(str(lemma).replace("_"," ").casefold().split())
            if not isinstance(buckets,dict): continue
            for pos,entry in buckets.items():
                if not isinstance(entry,dict): continue
                for sense in entry.get("sense",[]) or []:
                    if not isinstance(sense,dict): continue
                    sid=sense.get("id")
                    if isinstance(sid,str):
                        senses[sid]={
                          "record_type":"sense","record_id":sid,"lemma":normalized,
                          "part_of_speech":str(pos)[:1],"synset_id":sense.get("synset"),
                          "adjective_position":sense.get("adjposition"),
                        }
                        if normalized in words:
                            term_senses[normalized].add(sid)
                            if isinstance(sense.get("synset"),str):
                                term_synsets[normalized].add(sense["synset"])
        return senses,synsets,term_senses,term_synsets

    before_senses,before_synsets,_,_=indexes(before_entries,before_synsets)
    after_senses,after_synsets,_,_=indexes(after_entries,after_synsets)
    _,_,before_term_senses,before_term_synsets=indexes(before_entries,before_synsets)
    _,_,after_term_senses,after_term_synsets=indexes(after_entries,after_synsets)
    term_sense_map=defaultdict(set); term_synset_map=defaultdict(set)
    for term_map in (before_term_senses,after_term_senses):
        for term,ids in term_map.items():
            for sid in ids: term_sense_map[sid].add(term)
    for term_map in (before_term_synsets,after_term_synsets):
        for term,ids in term_map.items():
            for sid in ids: term_synset_map[sid].add(term)

    def summary(record_id,level,senses,synsets):
        if level=="sense":
            info=senses.get(record_id)
            if not info: return {"record_type":"unresolved","record_id":record_id}
            synset=synsets.get(info.get("synset_id"),{})
            return {
              **info,
              "associated_synset":{
                "record_id":info.get("synset_id"),
                "part_of_speech":synset.get("partOfSpeech"),
                "members":synset.get("members",[]),
                "definitions":synset.get("definition",[]),
              } if synset else None,
            }
        info=synsets.get(record_id)
        if not info: return {"record_type":"unresolved","record_id":record_id}
        return {
          "record_type":"synset","record_id":record_id,
          "part_of_speech":info.get("partOfSpeech"),
          "members":info.get("members",[]),
          "definitions":info.get("definition",[]),
        }

    rows=[]
    for level in ("synset","sense"):
        before=before_graph[level]["edges"]; after=after_graph[level]["edges"]
        for change,edges,entries,senses,synsets,term_map in (
          ("removed",before-after,before_entries,before_senses,before_synsets,term_synset_map if level=="synset" else term_sense_map),
          ("added",after-before,after_entries,after_senses,after_synsets,term_synset_map if level=="synset" else term_sense_map),
        ):
            for source,relation,target in edges:
                affected=term_map.get(source,set())|term_map.get(target,set())
                if not affected: continue
                rows.append({
                  "graph_level":level,"change":change,"relation_type":relation,
                  "source":summary(source,level,senses,synsets),
                  "target":summary(target,("synset" if level=="sense" and target in synsets else ("sense" if level=="sense" else "synset")),senses,synsets),
                  "affected_boku_terms":sorted(affected),
                  "review_status":"needs_review",
                })
    rows.sort(key=lambda r:(r["graph_level"],r["change"],r["relation_type"],r["source"].get("record_id",""),r["target"].get("record_id","")))
    return {
      "schema_version":1,
      "visibility":"private",
      "purpose":"Human review of Boku-linked OEWN 2025-to-2026 relation graph changes",
      "source_releases":{"before":"OEWN 2025 pinned private snapshot","after":"OEWN 2026-edition official release"},
      "policy":"private review data; includes raw OEWN record IDs and lexical forms; do not publish or import automatically",
      "review_rows":rows,
      "summary":{
        "total_review_rows":len(rows),
        "removed_rows":sum(r["change"]=="removed" for r in rows),
        "added_rows":sum(r["change"]=="added" for r in rows),
        "synset_rows":sum(r["graph_level"]=="synset" for r in rows),
        "sense_rows":sum(r["graph_level"]=="sense" for r in rows),
        "all_rows_need_review":all(r["review_status"]=="needs_review" for r in rows),
      }
    }

def summarize_boku_scope(words, before_entries, after_entries, before_graph, after_graph):
    def linked(entries):
        result=set()
        for lemma,buckets in entries.items():
            normalized=" ".join(str(lemma).replace("_"," ").casefold().split())
            if normalized not in words or not isinstance(buckets,dict): continue
            for entry in buckets.values():
                if isinstance(entry,dict):
                    for sense in entry.get("sense",[]) or []:
                        if isinstance(sense,dict) and isinstance(sense.get("synset"),str):
                            result.add(sense["synset"])
        return result
    syn_before=linked(before_entries); syn_after=linked(after_entries)
    sense_before=set(); sense_after=set()
    def sense_ids(entries, target):
        for lemma,buckets in entries.items():
            if " ".join(str(lemma).replace("_"," ").casefold().split()) not in words or not isinstance(buckets,dict): continue
            for entry in buckets.values():
                if isinstance(entry,dict):
                    for sense in entry.get("sense",[]) or []:
                        if isinstance(sense,dict) and isinstance(sense.get("id"),str): target.add(sense["id"])
    sense_ids(before_entries,sense_before); sense_ids(after_entries,sense_after)
    result={}
    for level,src_before,src_after in (("synset",syn_before,syn_after),("sense",sense_before,sense_after)):
        old=before_graph[level]["edges"]; new=after_graph[level]["edges"]
        old_scope={e for e in old if e[0] in src_before or e[2] in (syn_before if level=="synset" else sense_before)}
        new_scope={e for e in new if e[0] in src_after or e[2] in (syn_after if level=="synset" else sense_after)}
        target_records=(syn_before|syn_after) if level=="synset" else (sense_before|sense_after)
        source_records=src_before|src_after
        removed_actual={e for e in old-new if e[0] in source_records or e[2] in target_records}
        added_actual={e for e in new-old if e[0] in source_records or e[2] in target_records}
        retained_losing=(old_scope-new_scope)&old&new
        retained_gaining=(new_scope-old_scope)&old&new
        result[level]={
          "boku_source_record_count_before":len(src_before),"boku_source_record_count_after":len(src_after),
          "before_edges_touching_boku_records":len(old_scope),"after_edges_touching_boku_records":len(new_scope),
          "removed_edges_touching_boku_records":len(removed_actual),
          "added_edges_touching_boku_records":len(added_actual),
          "retained_edges_losing_boku_linkage":len(retained_losing),
          "retained_edges_gaining_boku_linkage":len(retained_gaining),
          "removed_edges_by_relation":dict(sorted(Counter(e[1] for e in removed_actual).items())),
          "added_edges_by_relation":dict(sorted(Counter(e[1] for e in added_actual).items())),
        }
    return result
