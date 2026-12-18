#!/usr/bin/env python3
"""Attach historical Princeton WordNet 3.0 semantic-concordance tag counts to OEWN 2025 Light senses."""
from __future__ import annotations
import hashlib,json,os,requests,tarfile,tempfile
from pathlib import Path
from huggingface_hub import hf_hub_download

HF_REPO="Gwizdo/Boku-Datasets"
HF_REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
ENTRIES_PATH="Open-English-WordNet/entries-l.json"
WN_URL="https://wordnetcode.princeton.edu/3.0/WNdb-3.0.tar.gz"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is required")

def load_light_senses():
 path=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=ENTRIES_PATH,revision=HF_REVISION,token=TOKEN)
 data=json.loads(Path(path).read_text(encoding="utf-8"))
 entry=data.get("light")
 if not isinstance(entry,dict): raise RuntimeError("Light entry missing from pinned OEWN 2025 entries-l.json")
 records=[]
 for pos,bucket in entry.items():
  if not isinstance(bucket,dict):continue
  for sense in bucket.get("sense",[]) or []:
   if isinstance(sense,dict) and sense.get("id"):
    records.append({"pos":str(pos),"sense_key":str(sense["id"]),"synset_id":sense.get("synset")})
 return records

def load_cntlist():
 with tempfile.NamedTemporaryFile(prefix="wordnet30-",suffix=".tar.gz",delete=False) as tmp:
  digest=hashlib.sha256();size=0
  with requests.get(WN_URL,stream=True,timeout=(30,180),headers={"User-Agent":"BokuDatasetResearch/1.0"}) as response:
   response.raise_for_status()
   for chunk in response.iter_content(chunk_size=1024*1024):
    if chunk:
     tmp.write(chunk);digest.update(chunk);size+=len(chunk)
  tmp.flush();archive_path=tmp.name
 sha=digest.hexdigest()
 with tarfile.open(archive_path,"r:gz") as tar:
  member=next((m for m in tar.getmembers() if m.name.endswith("/cntlist.rev") or m.name=="cntlist.rev"),None)
  if member is None:raise RuntimeError("cntlist.rev not found in official WNdb archive")
  extracted=tar.extractfile(member)
  if extracted is None:raise RuntimeError("Unable to read cntlist.rev")
  raw=extracted.read()
 lines=raw.decode("utf-8",errors="replace").splitlines()
 counts={}
 for line in lines:
  parts=line.split()
  if len(parts)>=3:
   try:
    counts[parts[0]]={"sense_number":int(parts[1]),"tag_count":int(parts[2])}
   except ValueError:continue
 return counts,{"url":WN_URL,"archive_size_bytes":size,"archive_sha256":sha,
                "cntlist_path":member.name,"cntlist_line_count":len(lines)}

def main():
 senses=load_light_senses()
 counts,archive=load_cntlist()
 for record in senses:
  row=counts.get(record["sense_key"])
  record["tag_count"]=row["tag_count"] if row else None
  record["wordnet_sense_number"]=row["sense_number"] if row else None
  record["count_status"]="tagged_in_semantic_concordance" if row else "not_in_cntlist"
 senses.sort(key=lambda x:(x["pos"],-(x["tag_count"] or 0),x["sense_key"]))
 by_pos={}
 for pos in sorted(set(x["pos"] for x in senses)):
  group=[x for x in senses if x["pos"]==pos]
  by_pos[pos]={
   "sense_count":len(group),
   "tagged_sense_count":sum(x["tag_count"] is not None for x in group),
   "untagged_or_absent_count":sum(x["tag_count"] is None for x in group),
   "ranked_senses":group,
  }
 report={
  "schema":"boku_light_wordnet30_tag_count_audit_v1",
  "lemma":"light",
  "oewn_source":{"edition":"2025","commit":"dc343f2683279ecbb13fab4e2fd778d7b162d287",
                 "private_mirror_revision":HF_REVISION,"license":"CC BY 4.0 plus underlying Princeton WordNet terms"},
  "wordnet_count_source":{**archive,
   "meaning":"Historical WordNet 3.0 cntlist.rev tag counts from semantic concordances, with underlying tagged data last updated in 2001.",
   "limitations":["Only senses with at least one semantic tag occur in cntlist.rev; absent senses are not proven unused.",
                 "Counts are not contemporary corpus frequencies and should not determine primary meanings alone.",
                 "Princeton's documentation warns that sense ordering is not an accurate indicator of current frequency."]},
  "sense_count":len(senses),
  "tagged_sense_count":sum(x["tag_count"] is not None for x in senses),
  "untagged_or_absent_count":sum(x["tag_count"] is None for x in senses),
  "counts_by_pos":by_pos,
  "all_senses":senses,
  "interpretation":"Use these counts only as one historical supporting signal alongside current learner-dictionary evidence, contemporary corpora, usage labels, and editorial review.",
  "production_import":False,
 }
 out=Path("light-wordnet-tag-counts");out.mkdir(exist_ok=True)
 (out/"light-wordnet30-tag-counts.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 print(json.dumps({"sense_count":len(senses),"tagged_sense_count":report["tagged_sense_count"],
                   "untagged_or_absent_count":report["untagged_or_absent_count"],
                   "counts_by_pos":{p:{k:v for k,v in x.items() if k!="ranked_senses"} for p,x in by_pos.items()},
                   "archive":archive,
                   "top_senses":[{"pos":x["pos"],"sense_key":x["sense_key"],"tag_count":x["tag_count"]} for x in sorted(senses,key=lambda x:-(x["tag_count"] or 0))[:15]]},indent=2))
if __name__=="__main__":main()

# Trigger the WordNet 3.0 Light tag-count audit.
