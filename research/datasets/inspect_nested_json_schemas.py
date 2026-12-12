#!/usr/bin/env python3
"""Inspect nested JSON object shapes without emitting lexical keys or record values."""
from __future__ import annotations
import json, os
from collections import Counter
from pathlib import Path
from huggingface_hub import hf_hub_download, HfApi

REPO="Gwizdo/Boku-Datasets"
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)
revision=REVISION

def local(path):
    return hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,
                           revision=revision,token=TOKEN)

def type_name(x):
    if x is None: return "null"
    if isinstance(x,bool): return "boolean"
    if isinstance(x,int): return "integer"
    if isinstance(x,float): return "number"
    if isinstance(x,str): return "string"
    if isinstance(x,list): return "array"
    if isinstance(x,dict): return "object"
    return type(x).__name__

def shape(value,depth=0):
    result={"type":type_name(value)}
    if isinstance(value,dict):
        result["key_count"]=len(value)
        result["value_type_counts"]=dict(Counter(type_name(v) for v in value.values()))
        if value and depth<5:
            child=next((v for v in value.values() if v is not None),None)
            if child is not None:
                result["representative_child_shape"]=shape(child,depth+1)
    elif isinstance(value,list):
        result["length"]=len(value)
        result["element_type_counts"]=dict(Counter(type_name(v) for v in value))
        if value and depth<5:
            result["representative_element_shape"]=shape(value[0],depth+1)
    return result

def inspect_lexicon(path):
    obj=json.load(open(local(path),encoding="utf-8"))
    out={"path":path,"top_level_keys":sorted(k for k in obj if k in {"m","w","k","x","v","version"}),
         "top_level_value_types":{k:type_name(v) for k,v in obj.items() if k in {"m","w","k","x","v","version"}}}
    for key in ("m","w"):
        value=obj.get(key)
        if isinstance(value,list):
            out[key]={"length":len(value),"record_shape":shape(value[0]) if value else None,
                   "record_field_types":[type_name(x) for x in value[0]] if value and isinstance(value[0],list) else []}
    if isinstance(obj.get("w"),dict):
        wv=next(iter(obj["w"].values()),None)
        out["w"]={"key_count":len(obj["w"]),"value_shape":shape(wv)}
    return out

def inspect_wordnet():
    root="Open-English-WordNet/"
    paths=list(api.list_repo_tree(repo_id=REPO,repo_type="dataset",revision=revision,recursive=True))
    entries=next((x.path for x in paths if x.path.startswith(root+"entries-") and x.path.endswith(".json")),None)
    category_paths=sorted(x.path for x in paths if x.path.startswith(root) and x.path.endswith(".json")
                   and not x.path.split("/")[-1].startswith("entries-")
                   and x.path.split("/")[-1] not in {"frames.json","metadata.json"})
    category=category_paths[0] if category_paths else None
    out={}
    if entries:
        obj=json.load(open(local(entries),encoding="utf-8"))
        first=next(iter(obj.values()),{})
        pos_data=next(iter(first.values()),{}) if isinstance(first,dict) else {}
        sense_list=pos_data.get("sense",[]) if isinstance(pos_data,dict) else []
        out["entries"]={"path":entries,"top_level_lemma_count":len(obj),
                        "representative_entry_shape":shape(first),
                        "representative_pos_keys":sorted(first.keys()) if isinstance(first,dict) else [],
                        "sense_record_field_names":sorted(sense_list[0].keys()) if sense_list and isinstance(sense_list[0],dict) else []}
    if category:
        obj=json.load(open(local(category),encoding="utf-8"))
        first=next(iter(obj.values()),{})
        field_counts=Counter()
        field_types={}
        synset_count=0
        for category_path in category_paths:
            category_obj=json.load(open(local(category_path),encoding="utf-8"))
            synset_count+=len(category_obj)
            for record in category_obj.values():
                if isinstance(record,dict):
                    for key,value in record.items():
                        field_counts[key]+=1
                        field_types.setdefault(key,Counter())[type_name(value)]+=1
        out["synsets"]={"representative_path":category,"category_file_count":len(category_paths),
                        "total_synset_records":synset_count,
                        "representative_synset_shape":shape(first),
                        "representative_synset_field_names":sorted(first.keys()) if isinstance(first,dict) else [],
                        "representative_synset_field_types":{k:type_name(v) for k,v in first.items()} if isinstance(first,dict) else {},
                        "field_presence_counts":dict(field_counts),
                        "field_value_type_counts":{k:dict(v) for k,v in field_types.items()}}
    return out

reports={
    "source_revision":revision,
    "fixie_lexicon":inspect_lexicon("English-Morpheme-Segmentation/English Morpheme Segmentation Dataset/morphology-lexicon.json"),
    "open_english_wordnet":inspect_wordnet(),
    "privacy":"No word forms, synset IDs, or record values are emitted; only structural types and field counts."
}
Path("dataset-audit").mkdir(exist_ok=True)
Path("dataset-audit/nested-json-schemas.json").write_text(json.dumps(reports,indent=2)+"\n",encoding="utf-8")
print("Inspected nested JSON schemas without exporting lexical record values.")
