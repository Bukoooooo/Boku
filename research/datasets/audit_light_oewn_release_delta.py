#!/usr/bin/env python3
"""Compare the exact Light lemma entry between pinned OEWN 2025 and official OEWN 2026."""
from __future__ import annotations
import hashlib, json, os, tempfile, zipfile
from collections import Counter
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
if not TOKEN: raise SystemExit("HF_TOKEN is required")

def as_text_list(value):
    if value is None: return []
    if isinstance(value,str): return [value.strip()] if value.strip() else []
    if isinstance(value,dict): value=[value]
    out=[]
    if isinstance(value,list):
        for item in value:
            if isinstance(item,str): text=item.strip()
            elif isinstance(item,dict): text=str(item.get("text") or item.get("definition") or item.get("example") or "").strip()
            else: text=""
            if text and text not in out: out.append(text)
    return out

def merge_file_objects(items):
    entries={}
    synsets={}
    file_count=0
    for basename,obj in items:
        file_count+=1
        if not isinstance(obj,dict): continue
        if basename.startswith("entries-"):
            target=entries
        elif basename in {"frames.json","metadata.json"}:
            continue
        else:
            target=synsets
        overlap=set(target)&set(obj)
        if overlap:
            raise RuntimeError(f"Duplicate OEWN keys across shards: {basename}")
        target.update(obj)
    return entries,synsets,file_count

def load_2025_private():
    api=HfApi(token=TOKEN)
    paths=sorted(p for p in api.list_repo_files(repo_id=HF_REPO,repo_type="dataset",revision=HF_REVISION)
                 if p.startswith(HF_ROOT) and p.lower().endswith(".json"))
    if len(paths)!=73: raise RuntimeError(f"Expected 73 pinned 2025 JSON files, found {len(paths)}")
    items=[]
    for path in paths:
        local=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=path,revision=HF_REVISION,token=TOKEN)
        items.append((Path(path).name,strict_json_loads(Path(local).read_text(encoding="utf-8"))))
    entries,synsets,count=merge_file_objects(items)
    return entries,synsets,count

def load_2026_official():
    with tempfile.NamedTemporaryFile(prefix="oewn-2026-",suffix=".zip",delete=False) as tmp:
        digest=hashlib.sha256(); size=0
        with requests.get(URL,stream=True,timeout=(30,180),headers={"User-Agent":"BokuDatasetResearch/1.0"}) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=1024*1024):
                if chunk:
                    tmp.write(chunk); digest.update(chunk); size+=len(chunk)
        tmp.flush()
        if size!=EXPECTED_BYTES: raise RuntimeError(f"Unexpected OEWN 2026 archive size: {size}")
        if digest.hexdigest()!=EXPECTED_SHA256: raise RuntimeError("OEWN 2026 archive SHA-256 mismatch")
        archive_path=tmp.name
    items=[]
    with zipfile.ZipFile(archive_path) as zf:
        for member in sorted(zf.namelist()):
            base=Path(member).name
            if base.lower().endswith(".json") and not member.endswith("/"):
                items.append((base,strict_json_loads(zf.read(member).decode("utf-8"))))
    entries,synsets,count=merge_file_objects(items)
    return entries,synsets,count

def extract_light(entries,synsets,release):
    entry=entries.get("light")
    if not isinstance(entry,dict): raise RuntimeError(f"Missing exact Light entry in {release}")
    records=[]
    for pos,bucket in entry.items():
        if not isinstance(bucket,dict): continue
        for sense in bucket.get("sense",[]) or []:
            if not isinstance(sense,dict): continue
            synset_id=str(sense.get("synset") or "")
            synset=synsets.get(synset_id,{})
            records.append({
                "pos":str(pos),
                "sense_id":sense.get("id"),
                "synset_id":synset_id,
                "ili":synset.get("ili"),
                "source_glosses":as_text_list(synset.get("definition")),
                "source_examples":as_text_list(synset.get("example") or synset.get("examples")),
                "synset_members":synset.get("members",[]),
            })
    records.sort(key=lambda x:(x["pos"],str(x["sense_id"])))
    return records

def pos_counts(records):
    return dict(sorted(Counter(x["pos"] for x in records).items()))

def main():
    e25,s25,n25=load_2025_private()
    e26,s26,n26=load_2026_official()
    r25=extract_light(e25,s25,"OEWN 2025")
    r26=extract_light(e26,s26,"OEWN 2026")
    m25={x["sense_id"]:x for x in r25}
    m26={x["sense_id"]:x for x in r26}
    shared=set(m25)&set(m26)
    added=sorted(set(m26)-set(m25))
    removed=sorted(set(m25)-set(m26))
    changed=[]
    for sid in sorted(shared):
        a,b=m25[sid],m26[sid]
        fields=[]
        if a["synset_id"]!=b["synset_id"]: fields.append("synset_id")
        if a["pos"]!=b["pos"]: fields.append("pos")
        if a["source_glosses"]!=b["source_glosses"]: fields.append("glosses")
        if a["source_examples"]!=b["source_examples"]: fields.append("examples")
        if a["synset_members"]!=b["synset_members"]: fields.append("synset_members")
        if fields: changed.append({"sense_id":sid,"changed_fields":fields,"2025":a,"2026":b})
    report={
      "schema":"boku_light_oewn_2025_2026_delta_v1",
      "source":{
        "2025":{"release":"2025-edition","commit":"dc343f2683279ecbb13fab4e2fd778d7b162d287",
                "private_mirror_revision":HF_REVISION,"json_file_count":n25,
                "license":"CC BY 4.0 with underlying Princeton WordNet terms",
                "notice":"https://github.com/globalwordnet/english-wordnet/blob/dc343f2683279ecbb13fab4e2fd778d7b162d287/WNDB_License.txt"},
        "2026":{"release":"2026-edition","commit":"31eff7383c1e4e23e795047ee6ffa5299cc21155",
                "archive_sha256":EXPECTED_SHA256,"json_file_count":n26,
                "license":"CC BY 4.0 with underlying Princeton WordNet terms",
                "notice":"https://github.com/globalwordnet/english-wordnet/blob/31eff7383c1e4e23e795047ee6ffa5299cc21155/WNDB_License.txt"},
        "attribution":["Open English WordNet Community","Princeton WordNet"]
      },
      "lemma":"light",
      "2025":{"sense_count":len(r25),"counts_by_pos":pos_counts(r25),"senses":r25},
      "2026":{"sense_count":len(r26),"counts_by_pos":pos_counts(r26),"senses":r26},
      "delta":{
        "shared_sense_id_count":len(shared),
        "new_2026_sense_ids":added,
        "removed_after_2025_sense_ids":removed,
        "changed_shared_senses":changed,
        "unchanged_shared_sense_count":len(shared)-len(changed),
        "interpretation":"Sense IDs are compared as exact source identifiers. Synset payload changes do not automatically mean a Boku definition should change; every changed record needs semantic review."
      },
      "production_import":False,
      "upgrade_recommendation":"Keep Boku pinned to 2025 until the separate 2026 schema, relation, notice, and sense-level impact review is approved."
    }
    out=Path("light-oewn-release-delta");out.mkdir(exist_ok=True)
    (out/"light-oewn-2025-2026-delta.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({
      "2025":{"sense_count":len(r25),"counts_by_pos":pos_counts(r25)},
      "2026":{"sense_count":len(r26),"counts_by_pos":pos_counts(r26)},
      "delta":{k:v for k,v in report["delta"].items() if k not in {"changed_shared_senses"}},
      "changed_sense_ids":[x["sense_id"] for x in changed]
    },indent=2,ensure_ascii=False))

if __name__=="__main__": main()

# Trigger the isolated Light 2025/2026 comparison workflow.
