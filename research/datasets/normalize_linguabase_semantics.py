#!/usr/bin/env python3
"""Aggregate-only Linguabase semantic normalization with duplicate/sense safeguards."""
from __future__ import annotations
import argparse, hashlib, json, os, io
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
try:
    from research.datasets.safe_output_path import ensure_distinct_output_path
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
from jsonschema import Draft202012Validator
try:
    from research.datasets.semantic_review_policy import semantic_review_status
except ModuleNotFoundError:
    from semantic_review_policy import semantic_review_status

try:
    from research.datasets.source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID

HF_REPO="Gwizdo/Boku-Datasets"
HF_REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
LICENCE="CC0-1.0"
ATTRIBUTION="Linguabase project (provenance retained internally)"
LINEAGE="linguabase"
SOURCE_SNAPSHOT_SHA256=load_snapshot_digest_index()["linguabase"]
SOURCE_URL="https://huggingface.co/datasets/Gwizdo/Boku-Datasets"
SOURCE_PATHS={
 "senses":"Linguabase/senses/senses.core.parquet",
 "associations":"Linguabase/associations/associations.core.parquet",
 "antonyms":"Linguabase/antonyms/antonyms.core.parquet",
 "sense_associations":"Linguabase/sense_associations/sense_associations.core.parquet"
}
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)

def norm(value):
    return " ".join(str(value or "").strip().casefold().split())

with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
TARGETS={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
TARGETS|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
with open("schemas/dataset-assertion.schema.json",encoding="utf-8") as h:
    SCHEMA=json.load(h)
VALIDATOR=Draft202012Validator(SCHEMA)

def sha_text(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))

def row_hash(raw):
    return sha_text(canonical(raw))

def fetch(path):
    return hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=path,
                           revision=HF_REVISION,token=TOKEN)

def target_key_counts(path,key_columns,target_column=None):
    pf=pq.ParquetFile(fetch(path))
    counts=Counter()
    row_no=0
    target_column=target_column or key_columns[0]
    for batch in pf.iter_batches(batch_size=10000,columns=key_columns):
        d=batch.to_pydict()
        for i in range(batch.num_rows):
            row_no+=1
            if norm(d[target_column][i]) not in TARGETS: continue
            key=tuple(norm(d[c][i]) for c in key_columns)
            counts[key]+=1
    dup={k for k,v in counts.items() if v>1}
    return {"unique_target_keys":len(counts),"duplicate_keys":len(dup),
            "duplicate_rows":sum(v for v in counts.values() if v>1),
            "duplicate_rows_beyond_first":sum(v-1 for v in counts.values() if v>1)},dup

def review_item(path,row_no,raw,reason,record_hash=None):
    return {"dataset_id":"linguabase","dataset_version":HF_REVISION,"source_file":path,
      "source_record_locator":f"row:{row_no}","source_record_hash":record_hash or row_hash(raw),
      "source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,
      "reason":reason,"status":"needs_review"}

def make_assertion(kind,word,path,row_no,raw,source_fields,object_form=None,
                   relation=None,sense_label=None,warning=None,record_hash=None,
                   validation_status="candidate",review_reason=None):
    rh=record_hash or row_hash(raw)
    rank_or_ordinal=source_fields.get("rank",source_fields.get("sense_ordinal",""))
    identity=f"{HF_REVISION}|{path}|{row_no}|{kind}|{rank_or_ordinal}|{norm(word)}|{norm(object_form or sense_label or '')}"
    assertion={
      "schema_version":"1.1.0",
      "assertion_id":"linguabase:"+sha_text(identity)[:40],
      "assertion_kind":kind,
      "source":{
        "dataset_id":"linguabase","dataset_version":HF_REVISION,"source_file":path,
        "source_record_locator":f"row:{row_no}","source_record_hash":rh,"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,
        "licence_id":LICENCE,"attribution_id":ATTRIBUTION,"lineage_group":LINEAGE,
        "source_url":SOURCE_URL
      },
      "subject":{"form":str(word).strip(),"normalized_form":norm(word),"language":"en"},
      "evidence":{"source_fields":source_fields,"independent_source_count":1,
        "lineage_warning":warning or "Linguabase semantic annotations are model-derived and are not independently corroborated."},
      "validation":{"status":validation_status,"checks":["source_row_preserved","target_scope_checked","schema_validated"],
        "warnings":[warning] if warning else []}
    }
    if review_reason:
        assertion["validation"]["review_reason"]=review_reason
    if object_form is not None:
        assertion["object"]={"form":str(object_form).strip(),"normalized_form":norm(object_form),"language":"en"}
    if relation is not None: assertion["relation"]=relation
    if sense_label is not None:
        assertion["sense_label"]={"label":str(sense_label).strip(),"ordinal":source_fields.get("sense_ordinal",1),"source_language":"en"}
    return assertion,rh

def validate(assertion,source_file,failures):
    errors=list(VALIDATOR.iter_errors(assertion))
    if errors:
        failures.append({"source_file":source_file,"path":list(errors[0].absolute_path),
                         "validator":errors[0].validator,"schema_path":list(errors[0].absolute_schema_path)})
        return False
    return True

def write_local_semantic_assertion(assertion, jsonl, counts):
    if jsonl is not None and assertion.get("assertion_kind")=="semantic_relation":
        jsonl.write(json.dumps(assertion,ensure_ascii=False)+"\n")
        counts["local_semantic_relation_jsonl_assertions"]+=1

def self_test():
    raw={"word":"bank","sense_labels":["financial institution","river edge"]}
    a,_=make_assertion("sense_label","bank","Linguabase/senses/senses.core.parquet",1,raw,
      {"word":"bank","sense_label":"financial institution","sense_ordinal":1},sense_label="financial institution")
    validate(a,"self-test",[])
    raw2={"word":"bank","axis":"financial","opposites":["loan:5"]}
    b,_=make_assertion("semantic_relation","bank","Linguabase/antonyms/antonyms.core.parquet",2,raw2,
      {"word":"bank","axis":"financial","opposite_token":"loan:5","rating":5,"rank":1},
      object_form="loan",relation={"relation_type":"antonym","direction":"symmetric","semantic_label":"financial"})
    errors=list(VALIDATOR.iter_errors(a))+list(VALIDATOR.iter_errors(b))
    if errors: raise SystemExit("Semantic assertion schema self-test failed: "+errors[0].message)
    buffer=io.StringIO(); written=Counter()
    write_local_semantic_assertion(a,buffer,written)
    write_local_semantic_assertion(b,buffer,written)
    lines=[x for x in buffer.getvalue().splitlines() if x.strip()]
    if len(lines)!=1 or json.loads(lines[0]).get("assertion_kind")!="semantic_relation":
        raise SystemExit("Semantic JSONL self-test failed: only semantic_relation assertions should be written.")
    print(json.dumps({"sense_label":True,"antonym_relation":True,"schema_fixtures_valid":True,
                      "semantic_relation_jsonl_only":True}))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--jsonl",help="Optional local-only semantic relation JSONL; never upload or commit this file.")
    args=parser.parse_args()
    if args.jsonl:
        protected = [
            "vocabulary.json", "word-families.json", "schemas/dataset-assertion.schema.json",
            "linguabase-semantic-normalization/semantic-preview.json",
            "linguabase-semantic-normalization/semantic-review-queue.json",
            "linguabase-semantic-normalization/semantic-preview.md",
        ]
        try:
            args.jsonl = str(ensure_distinct_output_path(args.jsonl, protected))
        except ValueError as error:
            parser.error(str(error))
    if args.self_test:
        self_test()
        return
    jsonl_counts=Counter()
    jsonl=None
    if args.jsonl:
        output_path=Path(args.jsonl)
        output_path.parent.mkdir(parents=True,exist_ok=True)
        jsonl=output_path.open("w",encoding="utf-8")
    reports={}
    review=[]
    failures=[]
    assertion_counts=Counter()
    senses_meta,dup_senses=target_key_counts(SOURCE_PATHS["senses"],["word"])
    assoc_meta,dup_assoc=target_key_counts(SOURCE_PATHS["associations"],["word"])
    antonym_meta,dup_antonyms=target_key_counts(SOURCE_PATHS["antonyms"],["word","axis"])
    sense_assoc_meta,dup_sense_assoc=target_key_counts(SOURCE_PATHS["sense_associations"],["word","sense"])
    duplicate_meta={"senses":senses_meta,"associations":assoc_meta,
      "antonyms":antonym_meta,"sense_associations":sense_assoc_meta}
    senses_by_word=defaultdict(set)
    senses_by_word_all=defaultdict(set)
    unique_sense_words=set()
    duplicate_sense_words={key[0] for key in dup_senses}
    sense_counts=Counter()
    path=SOURCE_PATHS["senses"]
    pf=pq.ParquetFile(fetch(path)); row_no=0
    for batch in pf.iter_batches(batch_size=5000,columns=["word","sense_labels"]):
        d=batch.to_pydict()
        for i in range(batch.num_rows):
            row_no+=1; word=d["word"][i]; labels=d["sense_labels"][i] or []
            if norm(word) not in TARGETS: continue
            raw={"word":word,"sense_labels":labels}
            rh=row_hash(raw)
            word_key=norm(word)
            for label in labels:
                if str(label or "").strip():
                    senses_by_word_all[word_key].add(norm(label))
            duplicate_word=(word_key,) in dup_senses
            row_reason=None
            if duplicate_word:
                row_reason="duplicate_word_key_with_conflicting_sense_payload"
                review.append(review_item(path,row_no,raw,row_reason,rh))
            else:
                unique_sense_words.add(word_key)
            seen=set()
            for ordinal,label in enumerate(labels,1):
                if not str(label or "").strip():
                    review.append(review_item(path,row_no,raw,"empty_sense_label",rh))
                    continue
                key=norm(label)
                duplicate_label=key in seen
                if duplicate_label:
                    review.append(review_item(path,row_no,raw,"duplicate_sense_label_within_source_row",rh))
                else:
                    seen.add(key)
                if not duplicate_word:
                    senses_by_word[word_key].add(key)
                review_reason=row_reason or ("duplicate_sense_label_within_source_row" if duplicate_label else None)
                status,_=semantic_review_status(review_reason)
                source_fields={"word":word,"sense_label":str(label).strip(),
                  "sense_ordinal":ordinal,"sense_count":len(labels),"source_tier":"core",
                  "duplicate_word_key":duplicate_word,"duplicate_label_within_row":duplicate_label}
                assertion,_=make_assertion("sense_label",word,path,row_no,raw,source_fields,
                  sense_label=str(label).strip(),
                  warning="Source sense label is a descriptor, not a full dictionary definition.",
                  record_hash=rh,validation_status=status,review_reason=review_reason)
                if validate(assertion,path,failures):
                    assertion_counts["sense_label"]+=1
                    if status!="candidate":
                        assertion_counts["sense_label_review_only"]+=1
                    sense_counts["unique_words_with_senses"]+=1
    reports["senses"]={**senses_meta,"sense_label_assertions":assertion_counts["sense_label"],
      "sense_label_review_only_assertions":assertion_counts["sense_label_review_only"],
      "unique_words_with_sense_inventory":len(senses_by_word),
      "duplicate_keys_preserved_review_only":len(dup_senses),
      "duplicate_rows_preserved_review_only":senses_meta["duplicate_rows"]}
    
    def process_associations():
        path=SOURCE_PATHS["associations"]; pf=pq.ParquetFile(fetch(path)); row_no=0
        counts=Counter()
        for batch in pf.iter_batches(batch_size=2000,columns=["word","associates"]):
            d=batch.to_pydict()
            for i in range(batch.num_rows):
                row_no+=1; word=d["word"][i]; items=d["associates"][i] or []
                if norm(word) not in TARGETS: continue
                raw={"word":word,"associates":items}
                rh=row_hash(raw)
                duplicate_key=(norm(word),) in dup_assoc
                review_reason=None
                if duplicate_key:
                    review_reason="duplicate_word_key_with_conflicting_ranked_association_lists"
                    review.append(review_item(path,row_no,raw,review_reason,rh))
                    counts["duplicate_rows_preserved_review_only"]+=1
                local_seen=set()
                for rank,item in enumerate(items,1):
                    obj=str(item or "").strip(); key=norm(obj)
                    if not key:
                        review.append(review_item(path,row_no,raw,"empty_association_item",rh)); continue
                    if key==norm(word):
                        review.append(review_item(path,row_no,raw,"self_association",rh)); continue
                    if key in local_seen:
                        review.append(review_item(path,row_no,raw,"duplicate_association_within_source_row",rh)); continue
                    local_seen.add(key)
                    status,_=semantic_review_status(review_reason)
                    source_fields={"word":word,"associate":obj,"rank":rank,
                      "list_length":len(items),"source_tier":"core",
                      "duplicate_source_key":duplicate_key}
                    assertion,_=make_assertion("semantic_relation",word,path,row_no,raw,source_fields,
                      object_form=obj,relation={"relation_type":"association","direction":"subject_to_object",
                      "semantic_label":"ranked_association"},
                      warning="Ranked association is a model estimate; source order is preserved and symmetry is not inferred.",
                      record_hash=rh,validation_status=status,review_reason=review_reason)
                    if validate(assertion,path,failures):
                        counts["association_assertions"]+=1; assertion_counts["association"]+=1
                        if status!="candidate":
                            counts["review_only_assertions"]+=1
                            assertion_counts["association_review_only"]+=1
                        write_local_semantic_assertion(assertion,jsonl,jsonl_counts)
        reports["associations"]={**assoc_meta,**dict(counts),
          "duplicate_keys_preserved_review_only":len(dup_assoc),
          "duplicate_rows_preserved_review_only":assoc_meta["duplicate_rows"]}
    
    def process_antonyms():
        path=SOURCE_PATHS["antonyms"]; pf=pq.ParquetFile(fetch(path)); row_no=0
        counts=Counter()
        for batch in pf.iter_batches(batch_size=2000,columns=["word","axis","opposites"]):
            d=batch.to_pydict()
            for i in range(batch.num_rows):
                row_no+=1; word=d["word"][i]; axis=d["axis"][i]; items=d["opposites"][i] or []
                if norm(word) not in TARGETS: continue
                raw={"word":word,"axis":axis,"opposites":items}
                rh=row_hash(raw)
                key=(norm(word),norm(axis))
                duplicate_key=key in dup_antonyms
                review_reason=None
                if duplicate_key:
                    review_reason="duplicate_word_axis_key_with_conflicting_antonym_lists"
                    review.append(review_item(path,row_no,raw,review_reason,rh))
                    counts["duplicate_rows_preserved_review_only"]+=1
                if not norm(axis):
                    review.append(review_item(path,row_no,raw,"empty_antonym_axis",rh)); continue
                local_seen=set()
                for rank,item in enumerate(items,1):
                    token=str(item or "").strip()
                    if ":" not in token:
                        review.append(review_item(path,row_no,raw,"antonym_missing_strength_rating",rh)); continue
                    obj,rating_text=token.rsplit(":",1)
                    try: rating=int(rating_text)
                    except ValueError:
                        review.append(review_item(path,row_no,raw,"antonym_invalid_strength_rating",rh)); continue
                    if not obj.strip() or rating not in range(1,8):
                        review.append(review_item(path,row_no,raw,"antonym_invalid_term_or_strength_rating",rh)); continue
                    if norm(obj)==norm(word):
                        review.append(review_item(path,row_no,raw,"self_antonym",rh)); continue
                    if norm(obj) in local_seen:
                        review.append(review_item(path,row_no,raw,"duplicate_antonym_within_source_row",rh)); continue
                    local_seen.add(norm(obj))
                    status,_=semantic_review_status(review_reason)
                    source_fields={"word":word,"axis":axis,"opposite_token":token,
                      "strength_rating":rating,"rank":rank,"list_length":len(items),"source_tier":"core",
                      "duplicate_source_key":duplicate_key}
                    assertion,_=make_assertion("semantic_relation",word,path,row_no,raw,source_fields,
                      object_form=obj.strip(),relation={"relation_type":"antonym","direction":"symmetric",
                      "semantic_label":str(axis).strip()},
                      warning="Axis-specific antonym and strength rating are source model estimates; rating and order are preserved.",
                      record_hash=rh,validation_status=status,review_reason=review_reason)
                    if validate(assertion,path,failures):
                        counts["antonym_assertions"]+=1; assertion_counts["antonym"]+=1
                        if status!="candidate":
                            counts["review_only_assertions"]+=1
                            assertion_counts["antonym_review_only"]+=1
                        write_local_semantic_assertion(assertion,jsonl,jsonl_counts)
        reports["antonyms"]={**antonym_meta,**dict(counts),
          "duplicate_keys_preserved_review_only":len(dup_antonyms),
          "duplicate_rows_preserved_review_only":antonym_meta["duplicate_rows"]}
    
    def process_sense_associations():
        path=SOURCE_PATHS["sense_associations"]; pf=pq.ParquetFile(fetch(path)); row_no=0
        counts=Counter()
        for batch in pf.iter_batches(batch_size=2000,columns=["word","sense","associates"]):
            d=batch.to_pydict()
            for i in range(batch.num_rows):
                row_no+=1; word=d["word"][i]; sense=d["sense"][i]; items=d["associates"][i] or []
                if norm(word) not in TARGETS: continue
                raw={"word":word,"sense":sense,"associates":items}
                rh=row_hash(raw)
                word_key=norm(word); sense_key=norm(sense)
                if sense_key in senses_by_word_all.get(word_key,set()):
                    counts["raw_union_sense_label_matches"]+=1
                else:
                    counts["raw_union_sense_label_unmatched"]+=1
                key=(word_key,sense_key)
                row_review_reasons=[]
                duplicate_sense_key=key in dup_sense_assoc
                duplicate_inventory=word_key in duplicate_sense_words
                if duplicate_sense_key:
                    reason="duplicate_word_sense_key_with_conflicting_association_lists"
                    review.append(review_item(path,row_no,raw,reason,rh))
                    row_review_reasons.append(reason)
                    counts["duplicate_rows_preserved_review_only"]+=1
                if duplicate_inventory:
                    if sense_key in senses_by_word_all.get(word_key,set()):
                        reason="sense_inventory_word_key_duplicated_label_present_in_conflicting_rows"
                    else:
                        reason="sense_inventory_word_key_duplicated_label_absent_from_all_rows"
                    review.append(review_item(path,row_no,raw,reason,rh))
                    row_review_reasons.append(reason)
                    counts["duplicate_inventory_rows_preserved_review_only"]+=1
                elif word_key not in unique_sense_words:
                    reason="word_missing_sense_inventory"
                    review.append(review_item(path,row_no,raw,reason,rh))
                    row_review_reasons.append(reason)
                    counts["missing_sense_inventory_rows_preserved_review_only"]+=1
                elif sense_key not in senses_by_word.get(word_key,set()):
                    reason="sense_label_not_in_unique_word_sense_inventory"
                    review.append(review_item(path,row_no,raw,reason,rh))
                    row_review_reasons.append(reason)
                    counts["unique_inventory_label_mismatch_rows_preserved_review_only"]+=1
                if not sense_key:
                    review.append(review_item(path,row_no,raw,"empty_sense_label",rh))
                    counts["empty_sense_rows_skipped"]+=1
                    continue
                if row_review_reasons:
                    counts["unmatched_sense_rows"]+=1
                else:
                    counts["matched_unique_inventory_rows"]+=1
                review_reason="; ".join(sorted(set(row_review_reasons))) if row_review_reasons else None
                status,_=semantic_review_status(review_reason)
                if duplicate_sense_key or duplicate_inventory:
                    join_status="ambiguous_duplicate_source_key"
                elif word_key not in unique_sense_words:
                    join_status="missing_sense_inventory"
                elif sense_key not in senses_by_word.get(word_key,set()):
                    join_status="label_mismatch"
                else:
                    join_status="matched_unique_inventory"
                local_seen=set()
                for rank,item in enumerate(items,1):
                    obj=str(item or "").strip(); key_obj=norm(obj)
                    if not key_obj:
                        review.append(review_item(path,row_no,raw,"empty_sense_association_item",rh)); continue
                    if key_obj==norm(word):
                        review.append(review_item(path,row_no,raw,"self_sense_association",rh)); continue
                    if key_obj in local_seen:
                        review.append(review_item(path,row_no,raw,"duplicate_sense_association_within_row",rh)); continue
                    local_seen.add(key_obj)
                    source_fields={"word":word,"sense":str(sense).strip(),"associate":obj,
                      "rank":rank,"list_length":len(items),"source_tier":"core",
                      "sense_inventory_join_status":join_status,
                      "duplicate_word_sense_key":duplicate_sense_key,
                      "duplicate_sense_inventory_word":duplicate_inventory}
                    assertion,_=make_assertion("semantic_relation",word,path,row_no,raw,source_fields,
                      object_form=obj,relation={"relation_type":"sense_association","direction":"subject_to_object",
                      "semantic_label":str(sense).strip()},
                      warning="Sense-specific ranked association is a model estimate; source order is preserved and unresolved sense joins remain review-only.",
                      record_hash=rh,validation_status=status,review_reason=review_reason)
                    if validate(assertion,path,failures):
                        counts["sense_association_assertions"]+=1; assertion_counts["sense_association"]+=1
                        if status!="candidate":
                            counts["review_only_assertions"]+=1
                            assertion_counts["sense_association_review_only"]+=1
                        write_local_semantic_assertion(assertion,jsonl,jsonl_counts)
        reports["sense_associations"]={**sense_assoc_meta,**dict(counts),
          "duplicate_keys_preserved_review_only":len(dup_sense_assoc)}
    
    process_associations()
    process_antonyms()
    process_sense_associations()
    if jsonl is not None:
        jsonl.close()
    report={
      "generated_at_utc":datetime.now(timezone.utc).isoformat(),
      "source_revision":HF_REVISION,"target_word_count":len(TARGETS),
      "source_tier":"core","assertion_counts":dict(sorted(assertion_counts.items())),
      "schema_validation_failures":len(failures),"validation_failure_examples":failures[:20],
      "review_queue_items":len(review),"review_queue_reasons":dict(sorted(Counter(x["reason"] for x in review).items())),
      "reports":reports,"raw_lexical_forms_or_payloads_exported":False,
      "local_semantic_relation_jsonl_written":bool(args.jsonl),
      "local_semantic_relation_jsonl_assertions":jsonl_counts["local_semantic_relation_jsonl_assertions"],
      "interpretation":"All emitted items are unapproved. Unique, unambiguous rows remain candidate status; duplicate source keys and ambiguous/missing sense joins are preserved as insufficient_evidence assertions. Duplicate lists are never merged or selected. Optional semantic relation JSONL is local-only and is not part of the aggregate report artifact."
    }
    out=Path("linguabase-semantic-normalization-preview");out.mkdir(exist_ok=True)
    (out/"semantic-preview.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"semantic-review-queue.json").write_text(json.dumps({"source_revision":HF_REVISION,"items":review},indent=2)+"\n",encoding="utf-8")
    lines=["# Linguabase semantic normalization preview","",f"- Target words: {len(TARGETS):,}",
      f"- Source revision: {HF_REVISION}","- Tier: core",
      f"- Schema validation failures: {len(failures):,}",
      f"- Locator/hash-only review items: {len(review):,}","","## Assertions",""]
    for k,v in sorted(assertion_counts.items()): lines.append(f"- {k}: {v:,}")
    lines += ["","## Per-table duplicate safeguards",""]
    for name,data in reports.items():
        lines.append(f"- {name}: {data.get('duplicate_keys',0):,} duplicate keys; {data.get('duplicate_rows',0):,} rows in duplicate groups are preserved with review status.")
    lines += ["","No raw lexical forms or payloads are included. No assertions are auto-approved."]
    (out/"semantic-preview.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    if failures: raise SystemExit(f"{len(failures)} semantic assertions failed schema validation.")
    print(json.dumps(report,indent=2))

if __name__=="__main__": main()
