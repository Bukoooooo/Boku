#!/usr/bin/env python3
"""Research-only Linguabase grouping-resource normalizer.

Lexical group payloads are written only to an explicitly requested local JSONL.
The aggregate report contains counts, hashes and source metadata only.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, json, os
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
PATHS={
 "categories":"Linguabase/categories/categories.full.parquet",
 "category_antonyms":"Linguabase/category_antonyms/category_antonyms.full.parquet",
 "opposite_pairs":"Linguabase/opposite_pairs/opposite_pairs.full.parquet",
 "topics":"Linguabase/topics/topics.full.parquet",
}

def norm(value):
    return " ".join(str(value or "").strip().casefold().split())

def sha(value):
    if not isinstance(value,str):
        value=json.dumps(value,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def parse_csv_members(value):
    if not isinstance(value,str) or not value.strip():
        return None,"not_string_or_blank"
    try:
        rows=list(csv.reader(io.StringIO(value),delimiter=",",quotechar='"',escapechar="\\",strict=True))
    except csv.Error:
        return None,"csv_parse_error"
    if len(rows)!=1:
        return None,"multiple_csv_records"
    members=[x.strip() for x in rows[0]]
    if any(not x for x in members):
        return None,"empty_member_token"
    return members,"csv"

def duplicate_member_forms(forms):
    counts=Counter(norm(x) for x in forms if norm(x))
    return sorted(value for value,count in counts.items() if count>1)

def member(form,role="member",source_order=0,rating=None):
    item={"form":str(form).strip(),"normalized_form":norm(form),
          "language":"en","member_role":role,"source_order":source_order}
    if rating is not None:
        item["rating"]=int(rating)
    return item

def source_record(path,row_no,raw):
    return {
      "dataset_id":"linguabase","dataset_version":REVISION,
      "source_file":path,"source_record_locator":f"row:{row_no}",
      "source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,"licence_id":LICENCE,
      "attribution_id":ATTRIBUTION,"lineage_group":LINEAGE,
      "source_url":SOURCE_URL
    }

def resource(kind,path,row_no,raw,group,metadata=None,review_reason=None):
    source=source_record(path,row_no,raw)
    identity=f"{REVISION}|{path}|{row_no}|{kind}|{group.get('membership_tier','')}"
    return {
      "schema_version":"1.0.0","resource_id":sha(identity),
      "resource_kind":kind,"source":source,"group":group,
      "metadata":metadata or {},
      "validation":{"status":"needs_review","automatic_approval":False,
        "audience_review_status":"pending",
        "review_reason":review_reason or "Research-only group resource; learner-facing audience and content approval is pending."}
    }

def target_filter(members,targets):
    return any(norm(x) in targets for x in members)

def category_resources(path,row_no,raw,targets):
    category=raw.get("category")
    metadata={k:raw.get(k) for k in (
      "game_suitability","category_strength","sensitivity_topic",
      "sensitivity_innuendo","cultural_scope","alt_names","familiarity","relatedness"
    )}
    for field,tier in (("members","full"),("members_core","core"),("members_loose","loose")):
        parsed,status=parse_csv_members(raw.get(field))
        if parsed is None:
            yield None,{"reason":"category_member_parse_failed","field":field,"parse_status":status}
            continue
        if isinstance(raw.get("n_members"),int) and field=="members" and len(parsed)!=raw["n_members"]:
            yield None,{"reason":"category_member_count_mismatch","field":field,
                        "parsed_count":len(parsed),"expected_count":raw["n_members"]}
            continue
        if not target_filter(parsed,targets):
            continue
        duplicates=duplicate_member_forms(parsed)
        issue=({"reason":"duplicate_normalized_member_forms","field":field,
                "duplicate_member_count":len(duplicates)} if duplicates else None)
        group={"group_id":f"category:{row_no}:{tier}","label":category,
          "members":[member(x,"member",i) for i,x in enumerate(parsed)],
          "source_order":row_no,"membership_tier":tier,
          "source_member_field":field,"source_n_members":raw.get("n_members")}
        review_reason=("Duplicate normalized member forms in source membership list; inspect the source row."
                       if duplicates else None)
        yield resource("category_group",path,row_no,raw,group,
          {**metadata,"membership_tier":tier},review_reason),issue

def category_antonym_resource(path,row_no,raw,targets):
    names=raw.get("opposite_names") or []
    tokens=raw.get("opposite_members") or []
    members=[]
    issues=[]
    for i,token in enumerate(tokens):
        if not isinstance(token,str) or ":" not in token:
            issues.append({"reason":"category_antonym_invalid_rating_token","item_index":i})
            continue
        form,rating_text=token.rsplit(":",1)
        try:
            rating=int(rating_text)
        except ValueError:
            issues.append({"reason":"category_antonym_invalid_rating_token","item_index":i})
            continue
        if not form.strip() or rating not in range(1,8):
            issues.append({"reason":"category_antonym_invalid_rating_token","item_index":i})
            continue
        members.append(member(form.strip(),"opposite",i,rating))
    if not members or not target_filter([x["form"] for x in members],targets):
        return None,issues
    duplicates=duplicate_member_forms([x["form"] for x in members])
    if duplicates:
        issues.append({"reason":"duplicate_normalized_antonym_members",
                       "duplicate_member_count":len(duplicates)})
    review_reason=("Invalid antonym tokens were skipped; inspect the source row."
                   if issues else None)
    if duplicates:
        review_reason=("Duplicate normalized antonym members in source row; inspect the source row."
                       if not review_reason else review_reason+" Duplicate normalized antonym members also require review.")
    group={"group_id":f"category-antonym:{row_no}:{sha([raw.get('category'),raw.get('axis')])[:16]}",
      "label":raw.get("category"),"members":members,"source_order":row_no,
      "axis":raw.get("axis"),"opposite_names":names}
    return resource("category_antonym_group",path,row_no,raw,group,
      {"axis":raw.get("axis")},review_reason),issues

def opposite_pair_resource(path,row_no,raw,targets):
    left=raw.get("topic_a_members") or []
    right=raw.get("topic_b_members") or []
    if not isinstance(left,list) or not isinstance(right,list):
        return None,[{"reason":"opposite_topic_members_not_list"}]
    if any(not isinstance(x,str) or not x.strip() for x in left+right):
        return None,[{"reason":"opposite_topic_member_invalid_value"}]
    if not target_filter(left+right,targets):
        return None,[]
    left_duplicates=duplicate_member_forms(left)
    right_duplicates=duplicate_member_forms(right)
    overlap=sorted(set(norm(x) for x in left if norm(x)) & set(norm(x) for x in right if norm(x)))
    issues=[]
    if left_duplicates or right_duplicates or overlap:
        issues.append({"reason":"duplicate_or_overlapping_opposite_topic_members",
          "topic_a_duplicate_count":len(left_duplicates),
          "topic_b_duplicate_count":len(right_duplicates),
          "cross_topic_overlap_count":len(overlap)})
    review_reason=("Duplicate or overlapping normalized members in opposite-topic lists; inspect the source row."
                   if issues else None)
    left_members=[member(x,"topic_a_member",i) for i,x in enumerate(left)]
    right_members=[member(x,"topic_b_member",i) for i,x in enumerate(right)]
    group={"group_id":f"opposite-topic-pair:{row_no}","label":None,
      "topic_a_label":raw.get("topic_a"),"topic_b_label":raw.get("topic_b"),
      "topic_a_members":left_members,"topic_b_members":right_members,
      "members":left_members+right_members,"source_order":row_no}
    metadata={k:raw.get(k) for k in ("score","axis","differentiation","member_strength")}
    return resource("opposite_topic_pair",path,row_no,raw,group,metadata,review_reason),issues

def topic_resource(path,row_no,raw,targets):
    headword=raw.get("headword")
    if norm(headword) not in targets:
        return None,[]
    raw_members=raw.get("members") or []
    if not isinstance(raw_members,list):
        return None,[{"reason":"topic_members_not_list"}]
    if any(not isinstance(x,str) or not x.strip() for x in raw_members):
        return None,[{"reason":"topic_member_invalid_value"}]
    members=[member(x,"member",i) for i,x in enumerate(raw_members)]
    duplicates=duplicate_member_forms(raw_members)
    issues=([{"reason":"duplicate_normalized_topic_members",
              "duplicate_member_count":len(duplicates)}] if duplicates else [])
    review_reason=("Duplicate normalized topic members in source row; inspect the source row."
                   if duplicates else None)
    group={"group_id":f"topic:{row_no}","label":raw.get("description"),
      "headword":{"form":str(headword).strip(),"normalized_form":norm(headword),"language":"en"},
      "headword_sense":raw.get("sense"),"members":members,"source_order":row_no,
      "description":raw.get("description")}
    metadata={k:raw.get(k) for k in (
      "verdict","quality_score","content_rating","americana","obviousness",
      "trivia_knowledge","age_threshold","pop_culture","known_us_adult",
      "valence","register","member_count"
    )}
    return resource("topic_group",path,row_no,raw,group,metadata,review_reason),issues

def self_test():
    parsed,status=parse_csv_members('alpha,"beta, gamma",delta')
    assert status=="csv" and parsed==["alpha","beta, gamma","delta"]
    assert parse_csv_members('alpha,,beta')[0] is None
    targets={"alpha"}
    raw={"category":"test","n_members":2,"members":"alpha,beta",
         "members_core":"alpha","members_loose":"beta",
         "game_suitability":5}
    rows=[x for x,issue in category_resources("categories.parquet",1,raw,targets) if x]
    assert len(rows)==2 and all(x["validation"]["automatic_approval"] is False for x in rows)
    antonym={"category":"test","axis":"warm-cold","opposite_names":["cold"],
             "opposite_members":["alpha:5","beta:7"]}
    obj,issues=category_antonym_resource("antonyms.parquet",2,antonym,targets)
    assert obj and obj["group"]["members"][0]["rating"]==5 and not issues
    pair={"topic_a":"warm","topic_b":"cold","topic_a_members":["alpha"],
          "topic_b_members":["beta"],"score":0.8,"axis":"temperature"}
    obj,issues=opposite_pair_resource("pairs.parquet",3,pair,targets)
    assert obj and len(obj["group"]["members"])==2 and not issues
    topic={"headword":"alpha","sense":"first sense","description":"demo topic",
      "members":["alpha","beta"],"member_count":2,"content_rating":"PG-13","quality_score":0.7}
    obj,issues=topic_resource("topics.parquet",4,topic,targets)
    assert obj and obj["group"]["headword_sense"]=="first sense"
    assert obj["metadata"]["content_rating"]=="PG-13" and not issues
    print(json.dumps({"csv_quoted_commas":True,"empty_member_rejected":True,
      "category_tiers_separate":True,"antonym_ratings_preserved":True,
      "opposite_topic_members_separate":True,"topic_headword_sense_and_rating_preserved":True,
      "automatic_approval":False}))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--jsonl",help="Local-only group resource JSONL; never upload or commit.")
    parser.add_argument("--aggregate-output",default="group-resource-preview.json")
    args=parser.parse_args()
    if args.self_test:
        self_test()
        return
    token=os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is not configured.")
    import pyarrow.parquet as pq
    from huggingface_hub import HfApi,hf_hub_download
    api=HfApi(token=token)
    resolved=api.dataset_info(REPO,revision=REVISION).sha
    if resolved!=REVISION:
        raise SystemExit("Pinned Linguabase source revision mismatch.")
    with open("vocabulary.json",encoding="utf-8") as f:
        vocab=json.load(f)
    with open("word-families.json",encoding="utf-8") as f:
        families=json.load(f)
    targets={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
    targets|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
    with open("schemas/group-resource.schema.json",encoding="utf-8") as f:
        schema=json.load(f)
    from jsonschema import Draft202012Validator
    validator=Draft202012Validator(schema)
    output_paths=ensure_distinct_output_paths(
      [*([args.jsonl] if args.jsonl else []),args.aggregate_output,"group-resource-review-queue.json"],
      ["vocabulary.json","word-families.json","schemas/group-resource.schema.json"])
    output=None
    if args.jsonl:
        out=output_paths[0];out.parent.mkdir(parents=True,exist_ok=True)
        output=out.open("w",encoding="utf-8")
    aggregate_path=output_paths[-2]
    counts=Counter(); reviews=[]; failures=[]
    builders={
      "categories":category_resources,
      "category_antonyms":category_antonym_resource,
      "opposite_pairs":opposite_pair_resource,
      "topics":topic_resource,
    }
    for table,path in PATHS.items():
        local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,
          revision=REVISION,token=token)
        pf=pq.ParquetFile(local); row_no=0
        for batch in pf.iter_batches(batch_size=2000):
            columns=batch.to_pydict()
            for i in range(batch.num_rows):
                row_no+=1;raw={k:columns[k][i] for k in columns}
                built=builders[table](path,row_no,raw,targets)
                if table=="categories":
                    for item,issue in built:
                        if issue:
                            reviews.append({"source_file":path,"source_record_locator":f"row:{row_no}",
                              "source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,**issue,"status":"needs_review"})
                        if item:
                            errors=list(validator.iter_errors(item))
                            if errors:
                                failures.append({"source_file":path,"row":row_no,
                                  "validator":errors[0].validator})
                            else:
                                counts["category_group_resources"]+=1
                                counts["category_group_"+item["group"]["membership_tier"]]+=1
                                if output: output.write(json.dumps(item,ensure_ascii=False)+"\n")
                else:
                    item,issues=built
                    for issue in issues:
                        reviews.append({"source_file":path,"source_record_locator":f"row:{row_no}",
                          "source_record_hash":sha(raw),"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,**issue,"status":"needs_review"})
                    if item:
                        errors=list(validator.iter_errors(item))
                        if errors:
                            failures.append({"source_file":path,"row":row_no,
                              "validator":errors[0].validator})
                        else:
                            counts[item["resource_kind"]+"_resources"]+=1
                            if output: output.write(json.dumps(item,ensure_ascii=False)+"\n")
        counts[table+"_source_rows"]+=row_no
    if output: output.close()
    report={
      "schema_version":"1.0.0","source_revision":REVISION,
      "target_word_count":len(targets),"source_rows":dict(sorted((k,v) for k,v in counts.items() if k.endswith("_source_rows"))),
      "resource_counts":dict(sorted((k,v) for k,v in counts.items() if k.endswith("_resources") or k.startswith("category_group_"))),
      "review_queue_items":len(reviews),"schema_failures":len(failures),
      "schema_failure_examples":failures[:20],
      "all_resources_automatic_approval":False,"audience_review_status":"pending",
      "local_group_resource_jsonl_written":bool(args.jsonl),
      "raw_group_payloads_exported":False,
      "interpretation":"Groups are not lexical antonym, derivation or family edges. All records remain needs_review with audience_review_status pending."
    }
    aggregate_path.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    output_paths[-1].write_text(json.dumps({"source_revision":REVISION,"items":reviews},indent=2)+"\n",encoding="utf-8")
    if failures:
        raise SystemExit(f"{len(failures)} group resource schema failures.")
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    main()
