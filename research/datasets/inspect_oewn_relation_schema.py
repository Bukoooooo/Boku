#!/usr/bin/env python3
"""Compare pinned OEWN 2025 and official 2026 core schemas; export field metadata only."""
from __future__ import annotations
import hashlib, json, os, tempfile, zipfile
from collections import Counter, defaultdict
from pathlib import Path
import requests
from huggingface_hub import HfApi, hf_hub_download
from oewn_strict_json import strict_json_loads

HF_REPO="Gwizdo/Boku-Datasets"
HF_REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
HF_ROOT="Open-English-WordNet/"
URL="https://github.com/globalwordnet/english-wordnet/releases/download/2026-edition/english-wordnet-2026-json.zip"
EXPECTED_BYTES=9392609
EXPECTED_SHA256="126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")

def download():
    with tempfile.NamedTemporaryFile(suffix=".zip",delete=False) as f:
        h=hashlib.sha256(); n=0
        with requests.get(URL,stream=True,timeout=(30,180)) as r:
            r.raise_for_status()
            for chunk in r.iter_content(1024*1024):
                if chunk: f.write(chunk); h.update(chunk); n+=len(chunk)
        f.flush()
        if n!=EXPECTED_BYTES or h.hexdigest()!=EXPECTED_SHA256:
            raise RuntimeError("Official OEWN archive pin verification failed")
        return f.name

def add_senses(profile, obj):
    if isinstance(obj,dict):
        senses=obj.get("sense")
        if isinstance(senses,list):
            for sense in senses: add_profile(profile,sense)
        for value in obj.values():
            if isinstance(value,dict): add_senses(profile,value)
            elif isinstance(value,list):
                for item in value:
                    if isinstance(item,dict): add_senses(profile,item)

def add_profile(profile, obj):
    if not isinstance(obj,dict): return
    profile["records"]+=1
    profile["record_keys"].update(obj.keys())
    for key,value in obj.items():
        profile["field_occurrences"][key]+=1
        profile["field_types"][key][type(value).__name__]+=1
        if isinstance(value,list):
            profile["list_lengths"][key].append(len(value))
            for item in value:
                profile["list_item_types"][key][type(item).__name__]+=1
                if isinstance(item,dict):
                    profile["nested_keys"][key].update(item.keys())

def serial(profile):
    return {
      "records":profile["records"],
      "record_key_occurrences":dict(sorted(profile["field_occurrences"].items())),
      "field_value_types":{k:dict(sorted(v.items())) for k,v in sorted(profile["field_types"].items())},
      "list_item_types":{k:dict(sorted(v.items())) for k,v in sorted(profile["list_item_types"].items())},
      "nested_object_keys":{k:sorted(v) for k,v in sorted(profile["nested_keys"].items())},
      "list_length_totals":{k:sum(v) for k,v in sorted(profile["list_lengths"].items())},
    }

def profile_new():
    return {"records":0,"record_keys":set(),"field_occurrences":Counter(),
      "field_types":defaultdict(Counter),"list_item_types":defaultdict(Counter),"nested_keys":defaultdict(set),"list_lengths":defaultdict(list)}

def main():
    api=HfApi(token=TOKEN)
    tree=list(api.list_repo_tree(repo_id=HF_REPO,repo_type="dataset",revision=HF_REVISION,recursive=True))
    private_paths=[x.path for x in tree if getattr(x,"path","").startswith(HF_ROOT) and x.path.lower().endswith(".json")]
    private_syn=profile_new(); private_sense=profile_new()
    for path in private_paths:
        base=Path(path).name
        if base.startswith(("frames","metadata")): continue
        local=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=path,revision=HF_REVISION,token=TOKEN)
        data=strict_json_loads(Path(local).read_text(encoding="utf-8"))
        if not isinstance(data,dict): continue
        if base.startswith("entries-"):
            for rec in data.values(): add_senses(private_sense,rec)
        else:
            for rec in data.values(): add_profile(private_syn,rec)
    official_syn=profile_new(); official_sense=profile_new()
    archive=download()
    with zipfile.ZipFile(archive) as zf:
        for name in zf.namelist():
            if not name.lower().endswith(".json") or name.endswith("/") or Path(name).name.startswith(("frames","metadata")): continue
            data=strict_json_loads(zf.read(name).decode("utf-8"))
            if not isinstance(data,dict): continue
            if Path(name).name.startswith("entries-"):
                for rec in data.values(): add_senses(official_sense,rec)
            else:
                for rec in data.values(): add_profile(official_syn,rec)
    report={
      "policy":"aggregate_schema_only_no_lexical_forms_or_identifiers_or_relation_values",
      "private_snapshot":{"revision":HF_REVISION,"synset_record_schema":serial(private_syn),"sense_record_schema":serial(private_sense)},
      "official_2026":{"archive_sha256":EXPECTED_SHA256,"synset_record_schema":serial(official_syn),"sense_record_schema":serial(official_sense)},
      "interpretation":"Field names, value types, nested key names and aggregate list lengths only; no record values or identifiers are emitted."
    }
    out=Path("oewn-relation-schema"); out.mkdir(exist_ok=True)
    (out/"schema-profile.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()
