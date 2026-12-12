#!/usr/bin/env python3
"""Describe conflicting Linguabase duplicate payloads without exporting lexical forms."""
from __future__ import annotations
import hashlib, json, os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download
REPO="Gwizdo/Boku-Datasets"
HF_REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
revision=HF_REVISION
def norm(x): return " ".join(str(x or "").strip().casefold().split())
def canonical(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))
def digest(x): return hashlib.sha256(canonical(x).encode("utf-8")).hexdigest()
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
targets={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
targets|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
TABLES={
 "vocabulary":("Linguabase/vocabulary/vocabulary.core.parquet",["word"],["familiarity_score","familiarity_rank","in_core","core_rank","is_mwe","n_chars","n_words"]),
 "associations":("Linguabase/associations/associations.core.parquet",["word"],["associates"]),
 "senses":("Linguabase/senses/senses.core.parquet",["word"],["sense_labels"]),
 "scores_labels":("Linguabase/scores_labels/scores_labels.core.parquet",["word"],["iconability","game_suitability","morph_type","kid_appropriate","kid_familiar","cultural_scope","americana","time_stability","sensitivity","concreteness","register","domain_specificity","emotional_valence","geographic_english","pop_culture","religiosity","content_rating"]),
 "antonyms":("Linguabase/antonyms/antonyms.core.parquet",["word","axis"],["opposites"]),
 "sense_associations":("Linguabase/sense_associations/sense_associations.core.parquet",["word","sense"],["associates"]),
 "topics":("Linguabase/topics/topics.full.parquet",["headword","sense"],
   ["description","members","member_count","verdict","quality_score","content_rating","americana",
    "obviousness","trivia_knowledge","age_threshold","pop_culture","known_us_adult","valence","register"])}
def audit(name,path,key_columns,value_columns):
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=revision,token=TOKEN)
    pf=pq.ParquetFile(local); groups={}; target_rows=0; row_no=0; columns=key_columns+value_columns
    key_column=key_columns[0]
    for batch in pf.iter_batches(batch_size=5000,columns=columns):
        d=batch.to_pydict()
        for i in range(batch.num_rows):
            row_no+=1; word=norm(d[key_column][i])
            if word not in targets: continue
            target_rows+=1
            key=tuple([word]+[norm(d[c][i]) for c in key_columns if c!=key_column])
            payload={c:d[c][i] for c in value_columns}
            raw={c:d[c][i] for c in columns}
            groups.setdefault(key,[]).append({"row":row_no,"row_hash":digest(raw),"payload":payload})
    dup={k:v for k,v in groups.items() if len(v)>1}
    fields=Counter(); classes=Counter(); list_stats=Counter(); scalar_stats=Counter(); queue=[]
    for key,rows in dup.items():
        diff=[]
        for field in value_columns:
            if len({digest(r["payload"].get(field)) for r in rows})>1:
                fields[field]+=1; diff.append(field); values=[r["payload"].get(field) for r in rows]
                if all(isinstance(x,list) for x in values):
                    normed=[{canonical(v) for v in x} for x in values]
                    shared=set.intersection(*normed) if normed else set()
                    union=set.union(*normed) if normed else set()
                    list_stats[field+"_groups_differ"]+=1
                    list_stats[field+"_groups_with_intersection"]+=bool(shared)
                    list_stats[field+"_shared_items_total"]+=len(shared)
                    list_stats[field+"_union_items_total"]+=len(union)
                else: scalar_stats[field+"_groups_differ"]+=1
        if not diff: classes["identical_payload"]+=1
        elif all(isinstance(rows[0]["payload"].get(f),list) for f in diff): classes["list_only_conflict"]+=1
        elif all(not isinstance(rows[0]["payload"].get(f),list) for f in diff): classes["scalar_only_conflict"]+=1
        else: classes["mixed_conflict"]+=1
        group_hash=digest({"table":name,"key_columns":key_columns,"key":key,"row_hashes":sorted(r["row_hash"] for r in rows)})
        reason=("Multiple topic-group records share a headword/sense key; preserve each source row as a separate group candidate and do not collapse by headword/sense."
                if name=="topics" else
                "Duplicate payload group retained; inspect private source rows before reconciliation.")
        for r in rows:
            queue.append({"dataset_id":"linguabase","source_file":path,"source_record_locator":f"row:{r['row']}",
              "source_record_hash":r["row_hash"],"duplicate_group_hash":group_hash,
              "reason":reason,"status":"needs_review"})
    return {"target_rows":target_rows,"unique_target_keys":len(groups),"duplicate_keys":len(dup),
      "duplicate_rows":sum(len(v) for v in dup.values()),"duplicate_rows_beyond_first":sum(len(v)-1 for v in dup.values()),
      "max_rows_per_key":max((len(v) for v in dup.values()),default=1),"conflict_classes":dict(sorted(classes.items())),
      "groups_with_differing_payload_fields":dict(sorted(fields.items())),
      "list_conflict_metrics":dict(sorted(list_stats.items())),"scalar_conflict_metrics":dict(sorted(scalar_stats.items())),
      "review_queue_items":len(queue)},queue
def main():
    reports={}; queue=[]
    for name,(path,key,values) in TABLES.items():
        reports[name],items=audit(name,path,key,values); queue.extend(items)
    report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),"source_revision":revision,
      "target_word_count":len(targets),"tables":reports,"review_queue_items":len(queue),
      "raw_lexical_forms_or_payloads_exported":False,
      "table_notes":{"topics":"Repeated (headword,sense) keys can represent distinct topic-group records, not duplicate copies. Preserve each source row and group payload; do not collapse by headword/sense."},
      "interpretation":"Field-difference metrics do not establish which row is correct or authorize merging."}
    out=Path("linguabase-duplicate-payload-audit"); out.mkdir(exist_ok=True)
    (out/"duplicate-payload-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"duplicate-payload-review-queue.json").write_text(json.dumps({"source_revision":revision,"items":queue},indent=2)+"\n",encoding="utf-8")
    lines=["# Linguabase duplicate payload audit","",f"- Source revision: {revision}",f"- Target words: {len(targets):,}",f"- Locator-only review rows: {len(queue):,}","","## Per-table results",""]
    for name,data in reports.items():
        lines += [f"### {name}",f"- Duplicate keys: {data['duplicate_keys']:,}",f"- Duplicate rows: {data['duplicate_rows']:,}",
          f"- Conflict classes: {json.dumps(data['conflict_classes'],sort_keys=True)}",
          f"- Fields differing across duplicate groups: {json.dumps(data['groups_with_differing_payload_fields'],sort_keys=True)}",""]
    lines += ["No words or source payloads are included. These metrics do not authorize automatic merging."]
    (out/"duplicate-payload-audit.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()
