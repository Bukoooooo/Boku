"""Pure, hash-only classification of Linguabase duplicate payload groups."""
from __future__ import annotations
import hashlib,json
from collections import Counter

def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))

def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()

def analyze_duplicate_group(name,path,key_columns,key,rows,value_columns):
    """Return classification, aggregate field metrics and locator/hash-only queue rows."""
    differing_fields=[]
    list_metrics=Counter()
    scalar_metrics=Counter()
    for field in value_columns:
        if len({digest(row["payload"].get(field)) for row in rows})<=1:
            continue
        differing_fields.append(field)
        values=[row["payload"].get(field) for row in rows]
        if all(isinstance(value,list) for value in values):
            normalized=[{canonical(item) for item in value} for value in values]
            shared=set.intersection(*normalized) if normalized else set()
            union=set.union(*normalized) if normalized else set()
            list_metrics[field+"_groups_differ"]+=1
            list_metrics[field+"_groups_with_intersection"]+=bool(shared)
            list_metrics[field+"_shared_items_total"]+=len(shared)
            list_metrics[field+"_union_items_total"]+=len(union)
        else:
            scalar_metrics[field+"_groups_differ"]+=1
    if not differing_fields:
        classification="identical_payload"
    else:
        # Classify across every row, not only the first row. Mixed list/scalar
        # representations of one field must never be mistaken for list-only.
        differing_values = {
            field: [row["payload"].get(field) for row in rows]
            for field in differing_fields
        }
        all_list_fields = all(
            all(isinstance(value,list) for value in values)
            for values in differing_values.values()
        )
        no_list_fields = all(
            all(not isinstance(value,list) for value in values)
            for values in differing_values.values()
        )
        if all_list_fields:
            classification="list_only_conflict"
        elif no_list_fields:
            classification="scalar_only_conflict"
        else:
            classification="mixed_conflict"
    group_hash=digest({"table":name,"key_columns":key_columns,"key":key,
                       "row_hashes":sorted(row["row_hash"] for row in rows)})
    reason=("Multiple topic-group records share a headword/sense key; preserve each source row as a separate group candidate and do not collapse by headword/sense."
            if name=="topics" else
            "Duplicate payload group retained; inspect private source rows before reconciliation.")
    queue=[{"dataset_id":"linguabase","source_file":path,
            "source_record_locator":f"row:{row['row']}",
            "source_record_hash":row["row_hash"],
            "duplicate_group_hash":group_hash,
            "duplicate_key_hash":digest({"key_columns":key_columns,"key":key}),
            "duplicate_payload_class":classification,
            "differing_payload_fields":differing_fields,
            "reason":reason,"status":"needs_review"} for row in rows]
    return {"classification":classification,"differing_fields":differing_fields,
            "list_metrics":dict(list_metrics),"scalar_metrics":dict(scalar_metrics),
            "queue":queue}
