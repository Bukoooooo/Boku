#!/usr/bin/env python3
"""Aggregate-only schema and Boku-target coverage audit for Linguabase grouping tables."""
from __future__ import annotations
import csv, hashlib, io, json, os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import pyarrow as pa
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)

def norm(v):
    return " ".join(str(v or "").strip().casefold().split())

def h(v):
    if not isinstance(v,str):
        v=json.dumps(v,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))
    return hashlib.sha256(v.encode("utf-8")).hexdigest()

def parse_serialized_members(value):
    """Parse the documented comma-separated categories member string as CSV."""
    if not isinstance(value,str) or not value.strip():
        return None,"not_string_or_blank"
    try:
        rows=list(csv.reader(io.StringIO(value),delimiter=",",quotechar='"',escapechar="\\",strict=True))
    except csv.Error:
        return None,"csv_parse_error"
    if len(rows)!=1:
        return None,"multiple_csv_records"
    parsed=[item.strip() for item in rows[0]]
    if any(not item for item in parsed):
        return None,"empty_member_token"
    return parsed,"csv"

def file_sha(path):
    digest=hashlib.sha256()
    with open(path,"rb") as handle:
        for chunk in iter(lambda:handle.read(1024*1024),b""):
            digest.update(chunk)
    return digest.hexdigest()

with open("vocabulary.json",encoding="utf-8") as f:
    vocab=json.load(f)
with open("word-families.json",encoding="utf-8") as f:
    families=json.load(f)
TARGETS={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
TARGETS|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}

files=api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION,token=TOKEN)
table_names=("categories","category_antonyms","opposite_pairs")
results=[]
review_items=[]
metadata_fields={"scope","difficulty","sensitivity","rating","content_rating","verdict","type","subcategory","audience","audience_profile","sensitivity_topic","sensitivity_innuendo","cultural_scope"}
member_field_names={"members","members_core","members_loose","words","items","pool_a","pool_b","left_members","right_members","opposites","opposite_members","topic_a_members","topic_b_members","terms"}
endpoint_field_names={"word","left","right","word_a","word_b","term_a","term_b","source_word","target_word"}

for table in table_names:
    if table=="opposite_pairs":
        paths=sorted(p for p in files if "opposite" in p.casefold()
                     and "category_antonyms" not in p.casefold()
                     and p.casefold().endswith(".parquet"))
    else:
        paths=sorted(p for p in files if f"/{table}/" in p.casefold() and p.casefold().endswith(".parquet"))
        if not paths:
            paths=sorted(p for p in files if table in p.casefold() and p.casefold().endswith(".parquet"))
    for path in paths:
        local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
        pf=pq.ParquetFile(local)
        field_types={field.name:str(field.type) for field in pf.schema_arrow}
        field_stats={name:{
            "type":field_types[name],"null_rows":0,"unique_value_hashes":None,
            "list_rows":0,"list_items":0,"list_length_min":None,"list_length_max":None,
            "list_length_sum":0,"serialized_list_rows":0,"serialized_list_items":0,
            "serialized_list_parse_status":{},"target_member_occurrences":0,"unique_target_members":0,"target_member_rows":0
        } for name in field_types}
        value_hashes={name:set() for name in field_types if pa.types.is_string(pf.schema_arrow.field(name).type) or pa.types.is_large_string(pf.schema_arrow.field(name).type)}
        target_members={name:set() for name in field_types}
        metadata_counts={name:Counter() for name in field_types if name.casefold() in metadata_fields}
        rating_value_counts=Counter()
        row_hashes=set()
        table_metrics=Counter()
        subset_metrics=Counter()
        duplicate_rows=0
        row_no=0
        for batch in pf.iter_batches(batch_size=5000):
            cols=batch.to_pydict()
            for i in range(batch.num_rows):
                row_no+=1
                raw_row={name:cols[name][i] for name in field_types}
                rh=h(raw_row)
                if rh in row_hashes:
                    duplicate_rows+=1
                row_hashes.add(rh)
                row_target_fields=set()
                category_member_sets={}
                for name,value in raw_row.items():
                    stat=field_stats[name]
                    if value is None:
                        stat["null_rows"]+=1
                    if name in value_hashes and value is not None:
                        value_hashes[name].add(h(norm(value)))
                    if name in metadata_counts and value is not None:
                        label=norm(value)
                        metadata_counts[name][label or "[blank]"]+=1
                    if isinstance(value,list):
                        stat["list_rows"]+=1
                        stat["list_items"]+=len(value)
                        stat["list_length_sum"]+=len(value)
                        stat["list_length_min"]=len(value) if stat["list_length_min"] is None else min(stat["list_length_min"],len(value))
                        stat["list_length_max"]=len(value) if stat["list_length_max"] is None else max(stat["list_length_max"],len(value))
                        if table=="category_antonyms" and name in {"opposite_names","opposite_members"}:
                            for member_index,member in enumerate(value):
                                if not isinstance(member,str) or ":" not in member:
                                    stat["invalid_rating_tokens"]=stat.get("invalid_rating_tokens",0)+1
                                    review_items.append({"dataset_id":"linguabase","source_file":path,
                                      "source_record_locator":f"row:{row_no}","source_record_hash":rh,
                                      "reason":"Category-antonym token lacks the documented term:rating format.",
                                      "field":name,"item_index":member_index,"status":"needs_review"})
                                    continue
                                form,raw_rating=member.rsplit(":",1)
                                if not raw_rating.isdigit() or not 1<=int(raw_rating)<=7 or not form.strip():
                                    stat["invalid_rating_tokens"]=stat.get("invalid_rating_tokens",0)+1
                                    review_items.append({"dataset_id":"linguabase","source_file":path,
                                      "source_record_locator":f"row:{row_no}","source_record_hash":rh,
                                      "reason":"Category-antonym rating is not an integer from 1 through 7.",
                                      "field":name,"item_index":member_index,"status":"needs_review"})
                                    continue
                                rating_value_counts[raw_rating]+=1
                                stat["valid_rating_tokens"]=stat.get("valid_rating_tokens",0)+1
                                if name=="opposite_members":
                                    candidate=norm(form)
                                    if candidate and candidate in TARGETS:
                                        stat["target_member_occurrences"]+=1
                                        target_members[name].add(candidate)
                                        row_target_fields.add(name)
                        elif name.casefold() in member_field_names:
                            for member in value:
                                candidate=None
                                if isinstance(member,str):
                                    candidate=norm(member)
                                elif isinstance(member,dict):
                                    for k in ("word","form","lemma","member","text"):
                                        if member.get(k):
                                            candidate=norm(member[k]);break
                                if candidate and candidate in TARGETS:
                                    stat["target_member_occurrences"]+=1
                                    target_members[name].add(candidate)
                                    row_target_fields.add(name)
                    elif isinstance(value,str) and name.casefold() in member_field_names:
                        parsed,status=parse_serialized_members(value)
                        if table=="categories" and name=="members" and parsed is not None:
                            expected=raw_row.get("n_members")
                            if isinstance(expected,int) and len(parsed)!=expected:
                                status="count_mismatch"
                                stat["serialized_list_count_mismatch_rows"]=stat.get("serialized_list_count_mismatch_rows",0)+1
                                review_items.append({"dataset_id":"linguabase","source_file":path,
                                  "source_record_locator":f"row:{row_no}","source_record_hash":rh,
                                  "reason":"Comma-separated members count does not match n_members after CSV-aware parsing.",
                                  "field":name,"parsed_item_count":len(parsed),"expected_item_count":expected,
                                  "status":"needs_review"})
                                parsed=None
                        stat["serialized_list_parse_status"][status]=stat["serialized_list_parse_status"].get(status,0)+1
                        if parsed is not None:
                            stat["serialized_list_rows"]+=1
                            stat["serialized_list_items"]+=len(parsed)
                            if table=="categories" and name in {"members","members_core","members_loose"}:
                                category_member_sets[name]={norm(member) for member in parsed if norm(member)}
                            for member in parsed:
                                candidate=None
                                if isinstance(member,str):
                                    candidate=norm(member)
                                elif isinstance(member,dict):
                                    for k in ("word","form","lemma","member","text"):
                                        if member.get(k):
                                            candidate=norm(member[k]);break
                                if candidate and candidate in TARGETS:
                                    stat["target_member_occurrences"]+=1
                                    target_members[name].add(candidate)
                                    row_target_fields.add(name)
                        elif status not in {"not_string_or_blank","count_mismatch"}:
                            review_items.append({"dataset_id":"linguabase","source_file":path,
                              "source_record_locator":f"row:{row_no}","source_record_hash":rh,
                              "reason":"Serialized member field could not be parsed using the documented delimiter.",
                              "field":name,"parse_status":status,"status":"needs_review"})
                    elif isinstance(value,str) and name.casefold() in endpoint_field_names:
                        candidate=norm(value)
                        if candidate and candidate in TARGETS:
                            stat["target_member_occurrences"]+=1
                            target_members[name].add(candidate)
                            row_target_fields.add(name)
                if table=="categories":
                    full_members,full_status=parse_serialized_members(raw_row.get("members"))
                    expected=raw_row.get("n_members")
                    if full_members is not None and isinstance(expected,int) and len(full_members)!=expected:
                        full_members=None
                    if full_members is not None:
                        full_set={norm(x) for x in full_members}
                        for tier_name in ("members_core","members_loose"):
                            tier_members,tier_status=parse_serialized_members(raw_row.get(tier_name))
                            if tier_members is None:
                                continue
                            outside=[x for x in tier_members if norm(x) not in full_set]
                            if outside:
                                subset_metrics[f"{tier_name}_rows_not_subset"]+=1
                                subset_metrics[f"{tier_name}_members_not_in_full"]+=len(outside)
                                review_items.append({"dataset_id":"linguabase","source_file":path,
                                  "source_record_locator":f"row:{row_no}","source_record_hash":rh,
                                  "reason":f"{tier_name} contains members absent from the validated full members list.",
                                  "field":tier_name,"outside_member_count":len(outside),"status":"needs_review"})
                            else:
                                subset_metrics[f"{tier_name}_rows_validated"]+=1
                                stat=field_stats[tier_name]
                                for member in tier_members:
                                    candidate=norm(member)
                                    if candidate and candidate in TARGETS:
                                        stat["target_member_occurrences"]+=1
                                        target_members[tier_name].add(candidate)
                                        row_target_fields.add(tier_name)
                for field_name in row_target_fields:
                    field_stats[field_name]["target_member_rows"]+=1
                if table=="categories":
                    for field_name in ("members","members_core","members_loose"):
                        if field_name in category_member_sets:
                            table_metrics[f"rows_with_valid_{field_name}"]+=1
                    comparisons=(
                        ("members_core","members","core_not_in_full"),
                        ("members_loose","members","loose_not_in_full"),
                        ("members_core","members_loose","core_not_in_loose"),
                        ("members_loose","members_core","loose_not_in_core"),
                    )
                    for left_name,right_name,label in comparisons:
                        left=category_member_sets.get(left_name)
                        right=category_member_sets.get(right_name)
                        if left is not None and right is not None:
                            missing=left-right
                            table_metrics[f"{label}_rows"]+=int(bool(missing))
                            table_metrics[f"{label}_items"]+=len(missing)
                            table_metrics[f"{label}_fully_contained_rows"]+=int(not missing)
                if row_target_fields:
                    table_metrics["rows_with_target_members"]+=1
        for name,hashes in value_hashes.items():
            field_stats[name]["unique_value_hashes"]=len(hashes)
        for name,words in target_members.items():
            field_stats[name]["unique_target_members"]=len(words)
        for name,stat in field_stats.items():
            if stat["list_rows"]:
                stat["list_length_mean"]=round(stat["list_length_sum"]/stat["list_rows"],3)
            stat.pop("list_length_sum",None)
        results.append({
            "table":table,"path":path,"size_bytes":os.path.getsize(local),
            "sha256":file_sha(local),"rows":pf.metadata.num_rows,
            "columns":list(field_types),"field_stats":field_stats,
            "table_metrics":dict(table_metrics),"subset_metrics":dict(subset_metrics),
            "metadata_value_counts":{name:dict(counts) for name,counts in metadata_counts.items()},
            "rating_value_counts":dict(rating_value_counts),
            "duplicate_full_rows":duplicate_rows,
            "unique_full_row_hashes":len(row_hashes)
        })

report={
 "generated_at_utc":datetime.now(timezone.utc).isoformat(),
 "source_revision":REVISION,"target_word_count":len(TARGETS),
 "tables":results,
 "target_member_hash_algorithm":"sha256(normalized_form)",
 "target_member_hashes_union":sorted({h(word) for words in target_members.values() for word in words}),
 "target_member_hashes_by_field":{name:sorted(h(word) for word in words) for name,words in target_members.items() if words},
 "candidate_opposite_parquet_paths":[p for p in files if "opposite" in p.casefold() and p.casefold().endswith(".parquet")],
 "review_queue_items":len(review_items),
 "raw_category_labels_or_lexical_values_exported":False,
 "interpretation":"Categories full/core/loose member strings are parsed as documented comma-separated CSV. Full members are checked against n_members; core/loose are reconciled as observed sets without assuming a subset relationship. Target coverage is counted independently for all three fields. Rows whose full parsed count disagrees with n_members are withheld from target coverage and queued by locator/hash. Typed Parquet member arrays are counted directly. No raw category names, words or source rows are exported."
}
out=Path("linguabase-grouping-audit");out.mkdir(exist_ok=True)
(out/"grouping-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(out/"grouping-review-queue.json").write_text(json.dumps({"source_revision":REVISION,"items":review_items},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
lines=["# Linguabase grouping-table audit","",f"- Source revision: {REVISION}",f"- Boku target words: {len(TARGETS):,}",f"- Locator/hash-only member parse review rows: {len(review_items):,}",""]
for r in results:
    lines += [f"## {r['table']}",f"- File: {r['path']}",f"- Rows: {r['rows']:,}",f"- Duplicate full rows: {r['duplicate_full_rows']:,}","- Columns:"]
    for name,stat in r["field_stats"].items():
        lines.append(f"  - {name}: {stat}")
    if r.get("subset_metrics"):
        lines.append(f"- Subset reconciliation: {r['subset_metrics']}")
    if r["metadata_value_counts"]:
        compact={}
        for field,counts in r["metadata_value_counts"].items():
            compact[field]={"unique_values":len(counts),"top_values":dict(Counter(counts).most_common(15))}
        lines.append(f"- Metadata distributions (top 15): {compact}")
    lines.append("")
for r in results:
    if r["table"]=="categories":
        lines += ["### Core/loose/full member-set reconciliation"]
        for key,value in sorted(r["table_metrics"].items()):
            lines.append(f"- {key}: {value:,}")
        lines.append("")
lines += ["No raw category names, words or source rows are included."]
(out/"grouping-audit.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps({"tables":[{"table":r["table"],"rows":r["rows"],"columns":r["columns"],"duplicate_full_rows":r["duplicate_full_rows"]} for r in results]},indent=2))
