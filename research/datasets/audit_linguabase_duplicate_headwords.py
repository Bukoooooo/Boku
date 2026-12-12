#!/usr/bin/env python3
"""Aggregate-only check of duplicate Linguabase headwords across core tables."""
from __future__ import annotations
import hashlib, json, os
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
revision=REVISION
def norm(x): return " ".join(str(x or "").strip().casefold().split())
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
target={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
target|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
def duplicates(dataset_id, path, key_columns, value_columns):
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=revision,token=TOKEN)
    pf=pq.ParquetFile(local)
    seen={}; dup_words=set(); rows=0; row_no=0
    for batch in pf.iter_batches(batch_size=5000,columns=key_columns+value_columns):
        data=batch.to_pydict()
        for i,raw_word in enumerate(data["word"]):
            row_no+=1
            word=norm(raw_word)
            if word not in target: continue
            rows+=1
            key=tuple([word]+[norm(data[c][i]) for c in key_columns if c!="word"])
            payload=[data[c][i] for c in key_columns+value_columns]
            raw=json.dumps(payload,ensure_ascii=False,default=str)
            signature_payload=[data[c][i] for c in value_columns]
            signature=hashlib.sha256(json.dumps(signature_payload,ensure_ascii=False,default=str).encode()).hexdigest()
            record={"row":row_no,"hash":hashlib.sha256(raw.encode()).hexdigest()}
            if key not in seen:
                seen[key]={"count":1,"signatures":{signature},"records":[record]}
            else:
                seen[key]["count"]+=1
                seen[key]["signatures"].add(signature)
                seen[key]["records"].append(record)
                dup_words.add(word)
    duplicate_keys={k:v for k,v in seen.items() if v["count"]>1}
    conflicting=sum(len(v["signatures"])>1 for v in duplicate_keys.values())
    queue=[]
    for group in duplicate_keys.values():
        reason=("Duplicate key with differing source-row payloads."
                if len(group["signatures"])>1 else
                "Duplicate key with identical source-row payloads.")
        for record in group["records"]:
            queue.append({"dataset_id":"linguabase","source_file":path,
                          "source_record_locator":f"row:{record['row']}",
                          "source_record_hash":record["hash"],
                          "reason":reason,"status":"needs_review"})
    metrics={"rows_for_target_words":rows,"unique_target_keys":len(seen),
             "duplicate_keys":len(duplicate_keys),
             "duplicate_rows_beyond_first":sum(v["count"]-1 for v in duplicate_keys.values()),
             "unique_words_with_duplicate_keys":len(dup_words),
             "conflicting_duplicate_keys":conflicting,
             "identical_duplicate_keys":len(duplicate_keys)-conflicting,
             "maximum_rows_per_key":max((v["count"] for v in duplicate_keys.values()),default=1)}
    return metrics,dup_words,queue
paths={
 "vocabulary":("Linguabase/vocabulary/vocabulary.core.parquet",["word"],["familiarity_score","familiarity_rank","in_core","core_rank","is_mwe","n_chars","n_words"]),
 "associations":("Linguabase/associations/associations.core.parquet",["word"],["associates"]),
 "senses":("Linguabase/senses/senses.core.parquet",["word"],["sense_labels"]),
 "scores_labels":("Linguabase/scores_labels/scores_labels.core.parquet",["word"],["iconability","game_suitability","morph_type","kid_appropriate","kid_familiar","cultural_scope","americana","time_stability","sensitivity","concreteness","register","domain_specificity","emotional_valence","geographic_english","pop_culture","religiosity","content_rating"]),
 "antonyms":("Linguabase/antonyms/antonyms.core.parquet",["word","axis"],["opposites"])
}
sets={}; metrics={}; review_items=[]
for name,(path,key_columns,value_columns) in paths.items():
    metrics[name],sets[name],items=duplicates(name,path,key_columns,value_columns)
    review_items.extend(items)
overlap={}
names=list(paths)
for i,left in enumerate(names):
    for right in names[i+1:]:
        overlap[left+"__"+right]=len(sets[left]&sets[right])
overlap["associations_senses_scores_labels"] = len(set.intersection(*(sets[n] for n in ["associations","senses","scores_labels"])))
overlap["all_five"] = len(set.intersection(*(sets[n] for n in names)))
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "source_revision":revision,"target_word_count":len(target),
        "tables":metrics,"duplicate_headword_overlap_counts":overlap,
        "review_queue_items":len(review_items),
        "review_queue_by_source":{name:sum(x["source_file"]==path for x in review_items) for name,(path,_,_) in paths.items()},
        "raw_lexical_forms_exported":False}
out=Path("linguabase-duplicate-audit");out.mkdir(exist_ok=True)
(out/"duplicate-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
(out/"duplicate-review-queue.json").write_text(json.dumps({"source_revision":revision,"items":review_items},indent=2)+"\n",encoding="utf-8")
(out/"duplicate-audit.md").write_text("# Linguabase duplicate-headword audit\n\n"+json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
