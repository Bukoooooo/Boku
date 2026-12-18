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
  members=tar.getmembers()
  by_name={Path(m.name).name:m for m in members if m.isfile()}
  member=by_name.get("cntlist.rev") or by_name.get("cntlist") or by_name.get("index.sense")
  if member is None:
   nearby=[m.name for m in members if any(token in Path(m.name).name.lower() for token in ("cnt","sense"))]
   raise RuntimeError(f"No cntlist/cntlist.rev/index.sense in WNdb archive; nearby members={nearby[:30]}")
  extracted=tar.extractfile(member)
  if extracted is None:raise RuntimeError(f"Unable to read {member.name}")
  raw=extracted.read()
 lines=raw.decode("utf-8",errors="replace").splitlines()
 counts={}
 source_name=Path(member.name).name
 for line in lines:
  parts=line.split()
  if len(parts)<3:continue
  try:
   if source_name=="cntlist":
    tag_count,sense_key,sense_number=int(parts[0]),parts[1],int(parts[2])
   elif source_name=="index.sense":
    sense_key,sense_number,tag_count=parts[0],int(parts[2]),int(parts[3])
   else:
    sense_key,sense_number,tag_count=parts[0],int(parts[1]),int(parts[2])
   counts[sense_key]={"sense_number":sense_number,"tag_count":tag_count}
  except (ValueError,IndexError):
   continue
 return counts,{"url":WN_URL,"archive_size_bytes":size,"archive_sha256":sha,
                "count_file_path":member.name,"count_file_line_count":len(lines)}

def main():
 senses=load_light_senses()
 counts,archive=load_cntlist()
 for record in senses:
  row=counts.get(record["sense_key"])
  record["tag_count"]=row["tag_count"] if row else None
  record["wordnet_sense_number"]=row["sense_number"] if row else None
  record["count_status"]=("positive_semantic_concordance_tag_count" if row and row["tag_count"]>0
                          else "zero_semantic_concordance_tag_count" if row
                          else "absent_from_wordnet30_index_sense")
 senses.sort(key=lambda x:(x["pos"],-(x["tag_count"] or 0),x["sense_key"]))
 by_pos={}
 for pos in sorted(set(x["pos"] for x in senses)):
  group=[x for x in senses if x["pos"]==pos]
  by_pos[pos]={
   "sense_count":len(group),
   "positive_tag_count_sense_count":sum(x["tag_count"] is not None and x["tag_count"]>0 for x in group),
   "zero_tag_count_sense_count":sum(x["tag_count"]==0 for x in group),
   "absent_from_index_sense_count":sum(x["tag_count"] is None for x in group),
   "ranked_senses":group,
  }
 report={
  "schema":"boku_light_wordnet30_tag_count_audit_v1",
  "lemma":"light",
  "oewn_source":{"edition":"2025","commit":"dc343f2683279ecbb13fab4e2fd778d7b162d287",
                 "private_mirror_revision":HF_REVISION,"license":"CC BY 4.0 plus underlying Princeton WordNet terms"},
  "wordnet_count_source":{**archive,
   "meaning":"The tag_cnt field in WordNet 3.0 dict/index.sense, derived from historical semantic-concordance annotations; the underlying tagged data were last updated in 2001.",
   "limitations":["The index.sense file includes zero-tag senses; an absent sense key is not proof that a meaning is unused.",
                 "Counts are not contemporary corpus frequencies and should not determine primary meanings alone.",
                 "Princeton's documentation warns that sense ordering is not an accurate indicator of current frequency."]},
  "sense_count":len(senses),
  "positive_tag_count_sense_count":sum(x["tag_count"] is not None and x["tag_count"]>0 for x in senses),
  "zero_tag_count_sense_count":sum(x["tag_count"]==0 for x in senses),
  "absent_from_index_sense_count":sum(x["tag_count"] is None for x in senses),
  "counts_by_pos":by_pos,
  "all_senses":senses,
  "interpretation":"Use these counts only as one historical supporting signal alongside current learner-dictionary evidence, contemporary corpora, usage labels, and editorial review.",
  "production_import":False,
 }
 out=Path("light-wordnet-tag-counts");out.mkdir(exist_ok=True)
 (out/"light-wordnet30-tag-counts.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 print(json.dumps({"sense_count":len(senses),"tagged_sense_count":report["positive_tag_count_sense_count"],
                   "zero_tag_count_sense_count":report["zero_tag_count_sense_count"],
                   "absent_from_index_sense_count":report["absent_from_index_sense_count"],
                   "counts_by_pos":{p:{k:v for k,v in x.items() if k!="ranked_senses"} for p,x in by_pos.items()},
                   "archive":archive,
                   "top_senses":[{"pos":x["pos"],"sense_key":x["sense_key"],"tag_count":x["tag_count"]} for x in sorted(senses,key=lambda x:-(x["tag_count"] or 0))[:15]]},indent=2))
if __name__=="__main__":main()

# Trigger the WordNet 3.0 Light tag-count audit.

# Retry after adding count-file format fallbacks.

# Re-run after correcting zero-count interpretation and summary fields.
