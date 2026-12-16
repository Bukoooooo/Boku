#!/usr/bin/env python3
"""Refresh aggregate-only Boku impact comparison: pinned OEWN 2025 snapshot vs official 2026 core release."""
from __future__ import annotations
import hashlib, json, os, tempfile, zipfile, io
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import requests
from huggingface_hub import HfApi, hf_hub_download
from oewn_strict_json import strict_json_loads

from oewn_vocabulary_impact import (build_boku_impact_review_queue, compare_boku_entries, compare_boku_synsets, load_boku_vocabulary_words)

HF_REPO="Gwizdo/Boku-Datasets"
HF_REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
HF_ROOT="Open-English-WordNet/"
UPSTREAM_REPOSITORY="https://github.com/globalwordnet/english-wordnet"
UPSTREAM_TAG="2026-edition"
UPSTREAM_COMMIT="31eff7383c1e4e23e795047ee6ffa5299cc21155"
UPSTREAM_URL="https://github.com/globalwordnet/english-wordnet/releases/download/2026-edition/english-wordnet-2026-json.zip"
EXPECTED_BYTES=9392609
EXPECTED_SHA256="126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)

def sha_bytes(data): return hashlib.sha256(data).hexdigest()
def canonical_hash(value):
    data=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),default=str).encode("utf-8")
    return hashlib.sha256(data).hexdigest()

def download_release():
    with tempfile.NamedTemporaryFile(prefix="oewn-2026-",suffix=".zip",delete=False) as tmp:
        digest=hashlib.sha256(); size=0
        with requests.get(UPSTREAM_URL,stream=True,timeout=(30,180),
                          headers={"User-Agent":"BokuDatasetResearch/1.0"}) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=1024*1024):
                if chunk:
                    tmp.write(chunk); digest.update(chunk); size+=len(chunk)
        tmp.flush()
        if size!=EXPECTED_BYTES: raise RuntimeError(f"Unexpected OEWN release size: {size}")
        if digest.hexdigest()!=EXPECTED_SHA256: raise RuntimeError("Official OEWN release SHA-256 mismatch.")
        return tmp.name,size,digest.hexdigest()

def read_json_bytes(data):
    return strict_json_loads(data.decode("utf-8"))

def compare_json(official, private):
    if isinstance(official,dict) and isinstance(private,dict):
        ok=set(official); pk=set(private); shared=ok&pk
        matches=sum(canonical_hash(official[k])==canonical_hash(private[k]) for k in shared)
        return {
          "official_top_level_keys":len(ok),"private_top_level_keys":len(pk),
          "shared_key_count":len(shared),"official_only_key_count":len(ok-pk),
          "private_only_key_count":len(pk-ok),
          "shared_record_payload_matches":matches,
          "shared_record_payload_differences":len(shared)-matches,
          "key_hashes_exported":False
        }
    return {"comparable_top_level_dicts":False,
            "official_type":type(official).__name__,"private_type":type(private).__name__}

def main():
    zip_path,byte_count,archive_hash=download_release()
    tree=list(api.list_repo_tree(repo_id=HF_REPO,repo_type="dataset",revision=HF_REVISION,recursive=True))
    private_paths=sorted(x.path for x in tree if getattr(x,"path","").startswith(HF_ROOT)
                         and x.path.lower().endswith(".json"))
    private_by_name={}
    for private_path in private_paths:
        basename=Path(private_path).name
        if basename in private_by_name:
            raise RuntimeError(f"Ambiguous private OEWN JSON basename: {basename}")
        private_by_name[basename]=private_path
    private_objects={}
    for private_path in private_paths:
        local=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=private_path,
            revision=HF_REVISION,token=TOKEN)
        private_objects[Path(private_path).name]=strict_json_loads(Path(local).read_text(encoding="utf-8"))
    report_files=[]
    official_entry_keys=0; official_synset_keys=0
    exact_file_matches=0
    official_entries={}; official_synsets={}
    official_entry_duplicate_keys=0; official_synset_duplicate_keys=0
    with zipfile.ZipFile(zip_path) as zf:
        official_paths=sorted(n for n in zf.namelist() if n.lower().endswith(".json") and not n.endswith("/"))
        for member in official_paths:
            base=Path(member).name
            official_bytes=zf.read(member)
            official_obj=read_json_bytes(official_bytes)
            kind="entries" if base.startswith("entries-") else ("synsets" if base not in {"frames.json","metadata.json"} else "metadata")
            if kind=="entries" and isinstance(official_obj,dict):
                official_entry_keys+=len(official_obj)
                for key,value in official_obj.items():
                    if key in official_entries: official_entry_duplicate_keys+=1
                    official_entries[key]=value
            if kind=="synsets" and isinstance(official_obj,dict):
                official_synset_keys+=len(official_obj)
                for key,value in official_obj.items():
                    if key in official_synsets: official_synset_duplicate_keys+=1
                    official_synsets[key]=value
            private_path=private_by_name.get(base)
            item={"basename":base,"kind":kind,"official_sha256":sha_bytes(official_bytes),
                  "official_bytes":len(official_bytes),"official_record_count":len(official_obj) if isinstance(official_obj,(dict,list)) else None,
                  "private_match_found":private_path is not None}
            if private_path:
                private_obj=private_objects[base]
                private_file=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=private_path,
                    revision=HF_REVISION,token=TOKEN)
                private_bytes=Path(private_file).read_bytes()
                item["private_path"]=private_path
                item["private_sha256"]=sha_bytes(private_bytes)
                item["private_bytes"]=len(private_bytes)
                item["exact_file_match"]=item["private_sha256"]==item["official_sha256"]
                if item["exact_file_match"]: exact_file_matches+=1
                item["record_comparison"]=compare_json(official_obj,private_obj)
            report_files.append(item)
    private_entries={}; private_synsets={}
    private_entry_duplicate_keys=0; private_synset_duplicate_keys=0
    for base,obj in private_objects.items():
        if base.startswith("entries-") and isinstance(obj,dict):
            for key,value in obj.items():
                if key in private_entries: private_entry_duplicate_keys+=1
                private_entries[key]=value
        elif base not in {"frames.json","metadata.json"} and isinstance(obj,dict):
            for key,value in obj.items():
                if key in private_synsets: private_synset_duplicate_keys+=1
                private_synsets[key]=value
    def compare_maps(official_map,private_map):
        ok=set(official_map); pk=set(private_map); shared=ok&pk
        matches=sum(canonical_hash(official_map[k])==canonical_hash(private_map[k]) for k in shared)
        return {"official_unique_keys":len(ok),"private_unique_keys":len(pk),
          "shared_keys":len(shared),"official_only_keys":len(ok-pk),"private_only_keys":len(pk-ok),
          "shared_record_payload_matches":matches,"shared_record_payload_differences":len(shared)-matches}
    global_entry_comparison=compare_maps(official_entries,private_entries)
    global_synset_comparison=compare_maps(official_synsets,private_synsets)
    vocabulary_data=strict_json_loads(Path("vocabulary.json").read_text(encoding="utf-8"))
    boku_words=load_boku_vocabulary_words(vocabulary_data)
    boku_vocabulary_impact=compare_boku_entries(boku_words,official_entries,private_entries)
    boku_synset_impact=compare_boku_synsets(boku_words,official_entries,private_entries,official_synsets,private_synsets)
    boku_review_queue=build_boku_impact_review_queue(boku_words,official_entries,private_entries,official_synsets,private_synsets)
    boku_review_queue["official_release"]={"tag":UPSTREAM_TAG,"commit":UPSTREAM_COMMIT}
    boku_review_queue["private_snapshot"]={"revision":HF_REVISION}
    matched=sum(x["private_match_found"] for x in report_files)
    official_names={Path(n).name for n in official_paths}
    private_names=set(private_by_name)
    report={
      "generated_at_utc":datetime.now(timezone.utc).isoformat(),
      "official_release":{"repository":UPSTREAM_REPOSITORY,"tag":UPSTREAM_TAG,"commit":UPSTREAM_COMMIT,
        "archive_url":UPSTREAM_URL,"archive_bytes":byte_count,"archive_sha256":archive_hash,
        "documented_core_counts":{"words":136018,"synsets":107535,"relations":348517}},
      "private_snapshot":{"repository":HF_REPO,"revision":HF_REVISION,"json_file_count":len(private_paths),
        "entries_top_level_keys":len(private_entries),"synset_top_level_keys":len(private_synsets),
        "entry_duplicate_keys_across_files":private_entry_duplicate_keys,
        "synset_duplicate_keys_across_files":private_synset_duplicate_keys},
      "official_archive":{"json_file_count":len(report_files),"matched_private_basenames":matched,
        "private_only_basenames":sorted(private_names-official_names),
        "official_only_basenames":sorted(official_names-private_names),
        "exact_file_hash_matches":exact_file_matches,"entries_top_level_keys":official_entry_keys,
        "synset_top_level_keys":official_synset_keys,
        "entry_duplicate_keys_across_files":official_entry_duplicate_keys,
        "synset_duplicate_keys_across_files":official_synset_duplicate_keys},
      "global_entry_comparison":global_entry_comparison,
      "global_synset_comparison":global_synset_comparison,
      "boku_vocabulary_entry_impact":boku_vocabulary_impact,
      "boku_vocabulary_synset_impact":boku_synset_impact,
      "boku_vocabulary_review_queue_summary":boku_review_queue["summary"],
      "file_comparisons":report_files,
      "raw_lexical_forms_or_synset_identifiers_exported":False,
      "interpretation":"Exact file hashes and in-memory top-level key/canonical record comparisons are used to assess release identity. No lexical forms or synset identifiers are emitted."
    }
    out=Path("oewn-release-comparison");out.mkdir(exist_ok=True)
    (out/"release-comparison.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    # Locator hashes are linkage identifiers, not anonymization. Keep the Boku review queue private.
    private_branch = "research-oewn-release-review-2026-12-15"
    workflow_sha = os.environ.get("GITHUB_SHA", "manual")
    private_path = f"review-queues/oewn-release-impact-{workflow_sha}.json"
    private_payload = (json.dumps(boku_review_queue, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    private_digest = hashlib.sha256(private_payload).hexdigest()
    api.create_branch(repo_id=HF_REPO, repo_type="dataset", branch=private_branch,
                      revision=HF_REVISION, exist_ok=True)
    if api.file_exists(repo_id=HF_REPO, repo_type="dataset", filename=private_path, revision=private_branch):
        existing = hf_hub_download(repo_id=HF_REPO, repo_type="dataset", filename=private_path,
                                   revision=private_branch, token=TOKEN, force_download=True)
        if Path(existing).read_bytes() != private_payload:
            raise RuntimeError("A different private OEWN impact queue already exists at this versioned path.")
        private_status = "already_published_identical"
    else:
        api.upload_file(path_or_fileobj=io.BytesIO(private_payload), path_in_repo=private_path,
                        repo_id=HF_REPO, repo_type="dataset", revision=private_branch,
                        commit_message="Publish private OEWN release impact review queue", token=TOKEN)
        private_status = "published"
    published = hf_hub_download(repo_id=HF_REPO, repo_type="dataset", filename=private_path,
                                revision=private_branch, token=TOKEN, force_download=True)
    published_queue = strict_json_loads(Path(published).read_text(encoding="utf-8"))
    if published_queue.get("summary") != boku_review_queue.get("summary"):
        raise RuntimeError("Private OEWN impact queue failed post-upload summary verification.")
    print(json.dumps({"private_review_queue_path": private_path,
                      "private_review_queue_status": private_status,
                      "private_review_queue_sha256": private_digest,
                      "private_review_queue_summary": published_queue["summary"]}, indent=2))
    lines=["# Open English WordNet release comparison","",
      f"- Official release: {UPSTREAM_TAG} ({UPSTREAM_COMMIT})",
      f"- Private snapshot revision: {HF_REVISION}",
      f"- Official JSON files: {len(report_files):,}",
      f"- Matching basenames: {matched:,}",
      f"- Exact file hash matches: {exact_file_matches:,}",
      f"- Official/private entries keys: {official_entry_keys:,} / {len(private_entries):,}",
      f"- Official/private synset keys: {official_synset_keys:,} / {len(private_synsets):,}",
      f"- Global entry comparison: {json.dumps(global_entry_comparison,sort_keys=True)}",
      f"- Global synset comparison: {json.dumps(global_synset_comparison,sort_keys=True)}",
      f"- Boku vocabulary entry impact: {json.dumps(boku_vocabulary_impact,sort_keys=True)}",
      f"- Boku vocabulary synset impact: {json.dumps(boku_synset_impact,sort_keys=True)}",
      f"- Boku hash-only review queue: {json.dumps(boku_review_queue["summary"],sort_keys=True)}","","## Per-file comparison","",
      "| File | Type | Exact hash | Official keys | Private keys | Shared keys | Payload matches | Payload differences |",
      "|---|---|---:|---:|---:|---:|---:|---:|"]
    for x in report_files:
        comp=x.get("record_comparison",{})
        lines.append(f"| {x['basename']} | {x['kind']} | {str(x.get('exact_file_match',False))} | "
          f"{comp.get('official_top_level_keys',0):,} | {comp.get('private_top_level_keys',0):,} | "
          f"{comp.get('shared_key_count',0):,} | {comp.get('shared_record_payload_matches',0):,} | "
          f"{comp.get('shared_record_payload_differences',0):,} |")
    lines += ["","No raw records, words or synset identifiers are included."]
    (out/"release-comparison.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()
