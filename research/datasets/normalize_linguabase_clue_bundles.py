#!/usr/bin/env python3
"""Local-only, audience-gated Linguabase clue-bundle normalizer."""
from __future__ import annotations
import argparse, hashlib, json, os, re
from collections import Counter
from pathlib import Path
try:
    from research.datasets.safe_output_path import ensure_distinct_output_paths
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_paths

try:
    from research.datasets.source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID

REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
REPO="Gwizdo/Boku-Datasets"
SOURCE_URL="https://huggingface.co/datasets/Gwizdo/Boku-Datasets"
LICENCE="CC0-1.0"
ATTRIBUTION="Linguabase project (provenance retained internally)"
LINEAGE="linguabase"
SOURCE_SNAPSHOT_SHA256=load_snapshot_digest_index()["linguabase"]
CLUE_COLUMNS=(
 "clue_W1","clue_W2","clue_W3","clue_W4","clue_W5","clue_SYN","clue_DEF",
 "clue_CAT","clue_FUN","clue_ASS","clue_PRO","clue_CON","clue_FIG","clue_EX",
 "clue_ACT","clue_NEG","clue_SIT","clue_LOC","clue_SND","clue_OBV",
 "clue_L1","clue_L2","clue_L3","clue_E1","clue_E2","clue_E3")
PATHS={"core":"Linguabase/clues/clues.core.parquet",
       "full":"Linguabase/clues/clues.full.parquet"}

def validate_columns(columns):
    names=set(columns)
    required={"word","meaning","senses","sense_words",*CLUE_COLUMNS}
    missing=sorted(required-names)
    unexpected=sorted(x for x in names if x.startswith("clue_") and x not in CLUE_COLUMNS)
    return missing,unexpected

def norm(value):
    return " ".join(str(value or "").strip().casefold().split())

def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))

def sha(value):
    return hashlib.sha256((value if isinstance(value,str) else canonical(value)).encode("utf-8")).hexdigest()

def clue_value(field,value):
    if value is None or not str(value).strip() or norm(value)=="n/a":
        return {"source_field":field,"raw_value":None if value is None else str(value),
          "recommendation_stars":0,"usable":False,"normalized_display_text":None},None
    raw=str(value).strip()
    match=re.search(r"(\*+)$",raw)
    stars=len(match.group(1)) if match else 0
    clean=raw[:match.start()].rstrip() if match else raw
    if stars>20:
        return {"source_field":field,"raw_value":raw,"recommendation_stars":0,
          "usable":False,"normalized_display_text":None},"recommendation_marker_out_of_schema_range"
    if not clean or norm(clean)=="n/a":
        return {"source_field":field,"raw_value":raw,"recommendation_stars":stars,
          "usable":False,"normalized_display_text":None},None
    return {"source_field":field,"raw_value":raw,"recommendation_stars":stars,
      "usable":True,"normalized_display_text":clean},None

def source_record(path,row_no,raw):
    return {"dataset_id":"linguabase","dataset_version":REVISION,
      "source_file":path,"source_record_locator":f"row:{row_no}",
      "source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,"licence_id":LICENCE,
      "attribution_id":ATTRIBUTION,"lineage_group":LINEAGE,"source_url":SOURCE_URL}

def build_bundle(path,row_no,raw,tier,duplicate_key=False):
    word=raw.get("word"); meaning=raw.get("meaning")
    if not norm(word) or not isinstance(meaning,str) or not meaning.strip():
        return None,["missing_word_or_meaning"]
    clues={}; reasons=["audience_review_pending"]; seen=set(); usable=0
    for field in CLUE_COLUMNS:
        item,issue=clue_value(field,raw.get(field))
        clues[field]=item
        if issue: reasons.append(field+":"+issue)
        if item["usable"]:
            usable+=1
            text=item["normalized_display_text"]
            if len(text)>200 or len(text.split())>8:
                reasons.append(field+":length_or_word_count_outlier")
            key=norm(text)
            if key in seen:
                reasons.append(field+":duplicate_clue_text_within_row")
            seen.add(key)
            if item["recommendation_stars"]>3:
                reasons.append(field+":unexpected_recommendation_marker_count")
    if usable==0:
        reasons.append("no_usable_clues")
    if duplicate_key:
        reasons.append("duplicate_word_meaning_key")
    senses=raw.get("senses") or []
    sense_words=raw.get("sense_words") or []
    identity=f"{REVISION}|{path}|{row_no}|{norm(word)}|{norm(meaning)}"
    bundle={
      "schema_version":"1.0.0","bundle_id":sha(identity),
      "source":source_record(path,row_no,raw),
      "word":{"form":str(word).strip(),"normalized_form":norm(word),"language":"en"},
      "meaning":meaning,"senses":senses,"sense_words":sense_words,
      "clues":clues,
      "validation":{"status":"needs_review","automatic_approval":False,
        "audience_review_status":"pending",
        "review_reasons":sorted(set(reasons))}
    }
    return bundle,reasons

def self_test():
    item,issue=clue_value("clue_W1","brief hint***")
    assert issue is None and item["recommendation_stars"]==3
    assert item["normalized_display_text"]=="brief hint"
    item,_=clue_value("clue_W2","N/A")
    assert not item["usable"]
    raw={"word":"alpha","meaning":"main","senses":["sense"],"sense_words":["beta"],
         **{field:None for field in CLUE_COLUMNS}}
    raw["clue_W1"]="short hint"
    bundle,reasons=build_bundle("clues.core.parquet",1,raw,"core")
    assert bundle and bundle["validation"]["automatic_approval"] is False
    assert bundle["validation"]["audience_review_status"]=="pending"
    assert bundle["clues"]["clue_W1"]["usable"] is True
    duplicate,_=build_bundle("clues.core.parquet",2,raw,"core",True)
    assert "duplicate_word_meaning_key" in duplicate["validation"]["review_reasons"]
    print(json.dumps({"trailing_star_parse":True,"na_not_usable":True,
      "all_26_fields_present":len(bundle["clues"])==26,
      "duplicate_rows_retained":True,"audience_review_pending":True}))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--tier",choices=["core","full","both"],default="both")
    parser.add_argument("--jsonl",help="Local-only clue bundle JSONL; never upload or commit.")
    parser.add_argument("--aggregate-output",default="clue-bundle-preview.json")
    args=parser.parse_args()
    if args.self_test:
        self_test();return
    token=os.environ.get("HF_TOKEN")
    if not token: raise SystemExit("HF_TOKEN is not configured.")
    import pyarrow.parquet as pq
    from huggingface_hub import HfApi,hf_hub_download
    from jsonschema import Draft202012Validator
    api=HfApi(token=token)
    if api.dataset_info(REPO,revision=REVISION).sha!=REVISION:
        raise SystemExit("Pinned Linguabase source revision mismatch.")
    with open("vocabulary.json",encoding="utf-8") as f: vocab=json.load(f)
    with open("word-families.json",encoding="utf-8") as f: families=json.load(f)
    targets={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
    targets|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
    schema=json.loads(Path("schemas/clue-bundle.schema.json").read_text(encoding="utf-8"))
    validator=Draft202012Validator(schema)
    output_paths=ensure_distinct_output_paths(
      [*([args.jsonl] if args.jsonl else []),args.aggregate_output,"clue-bundle-review-queue.json"],
      ["vocabulary.json","word-families.json","schemas/clue-bundle.schema.json"])
    output=None
    if args.jsonl:
        out=output_paths[0];out.parent.mkdir(parents=True,exist_ok=True)
        output=out.open("w",encoding="utf-8")
    aggregate_path=output_paths[-2]
    tiers=("core","full") if args.tier=="both" else (args.tier,)
    report={"schema_version":"1.0.0","source_revision":REVISION,
      "target_word_count":len(targets),"tiers":{},"schema_failures":0,
      "review_queue_items":0,"local_clue_bundle_jsonl_written":bool(args.jsonl),
      "raw_clue_text_or_lexical_forms_exported":False,
      "all_bundles_automatic_approval":False,"audience_review_status":"pending"}
    review=[]
    for tier in tiers:
        path=PATHS[tier]
        local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,
          revision=REVISION,token=token)
        pf=pq.ParquetFile(local)
        missing,unexpected=validate_columns(pf.schema_arrow.names)
        if missing or unexpected:
            raise SystemExit(f"{tier}: clue schema mismatch; missing={missing}, unexpected={unexpected}")
        columns=["word","meaning","senses","sense_words",*CLUE_COLUMNS]
        counts=Counter(); keys=Counter(); row_no=0
        for batch in pf.iter_batches(batch_size=2000,columns=["word","meaning"]):
            d=batch.to_pydict()
            for word,meaning in zip(d["word"],d["meaning"]):
                if norm(word) in targets:
                    keys[(norm(word),norm(meaning))]+=1
        duplicate_keys={key for key,count in keys.items() if count>1}
        for batch in pf.iter_batches(batch_size=1000,columns=columns):
            d=batch.to_pydict()
            for i in range(batch.num_rows):
                row_no+=1;word=d["word"][i]
                if norm(word) not in targets: continue
                raw={name:d[name][i] for name in columns}
                duplicate=(norm(word),norm(d["meaning"][i])) in duplicate_keys
                bundle,reasons=build_bundle(path,row_no,raw,tier,duplicate)
                if bundle is None:
                    review.append({"tier":tier,"source_file":path,
                      "source_record_locator":f"row:{row_no}","source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,
                      "reasons":reasons,"status":"needs_review"})
                    counts["invalid_rows_skipped"]+=1
                    continue
                errors=list(validator.iter_errors(bundle))
                if errors:
                    counts["schema_failures"]+=1
                    report["schema_failures"]+=1
                    review.append({"tier":tier,"source_file":path,
                      "source_record_locator":f"row:{row_no}","source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,
                      "reason":"clue_bundle_schema_failure","schema_path":list(errors[0].absolute_schema_path),
                      "status":"needs_review"})
                    continue
                counts["bundles_emitted"]+=1
                counts["rows_with_any_usable_clue"]+=any(x["usable"] for x in bundle["clues"].values())
                counts["rows_without_usable_clues"]+=not any(x["usable"] for x in bundle["clues"].values())
                counts["duplicate_word_meaning_rows"]+=duplicate
                row_review_reasons=[x for x in reasons if x!="audience_review_pending"]
                counts["bundles_with_data_quality_review_reasons"]+=bool(row_review_reasons)
                counts["bundles_audience_review_pending"]+=1
                counts["outlier_or_marker_review_rows"]+=any(
                  "outlier" in reason or "marker_count" in reason for reason in row_review_reasons)
                if output: output.write(json.dumps(bundle,ensure_ascii=False)+"\n")
                if row_review_reasons:
                    review.append({"tier":tier,"source_file":path,
                      "source_record_locator":f"row:{row_no}","source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,
                      "reasons":sorted(set(row_review_reasons)),"status":"needs_review"})
        report["tiers"][tier]={
          "source_rows":pf.metadata.num_rows,"target_rows":sum(keys.values()),
          "unique_word_meaning_keys":len(keys),"duplicate_word_meaning_keys":len(duplicate_keys),
          **dict(sorted(counts.items()))
        }
    if output: output.close()
    report["review_queue_items"]=len(review)
    aggregate_path.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    output_paths[-1].write_text(json.dumps(
      {"source_revision":REVISION,"items":review},indent=2)+"\n",encoding="utf-8")
    if report["schema_failures"]:
        raise SystemExit(f"{report['schema_failures']} clue bundle schema failures.")
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    main()
