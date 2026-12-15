#!/usr/bin/env python3
"""Compare OEWN 2025/2026 relation graphs; export aggregate counts only."""
from __future__ import annotations
import hashlib, json, os, tempfile, zipfile
from collections import Counter, defaultdict
from pathlib import Path
import requests
from huggingface_hub import HfApi, hf_hub_download
from oewn_relation_diff import build_boku_edge_review_queue, compare_graphs, extract_graphs, relation_source_overlap, sense_target_resolution, summarize_boku_scope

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
        digest=hashlib.sha256(); size=0
        with requests.get(URL,stream=True,timeout=(30,180)) as response:
            response.raise_for_status()
            for chunk in response.iter_content(1024*1024):
                if chunk: f.write(chunk); digest.update(chunk); size+=len(chunk)
        f.flush()
        if size!=EXPECTED_BYTES or digest.hexdigest()!=EXPECTED_SHA256:
            raise RuntimeError("Official OEWN archive pin verification failed")
        return f.name

def load_archive(path):
    entries={}; synsets={}
    with zipfile.ZipFile(path) as zf:
        for name in zf.namelist():
            base=Path(name).name
            if not base.endswith(".json") or base in {"frames.json","metadata.json"}: continue
            obj=json.loads(zf.read(name).decode("utf-8"))
            if not isinstance(obj,dict): continue
            target=entries if base.startswith("entries-") else synsets
            overlap=set(target)&set(obj)
            if overlap: raise RuntimeError("Duplicate record identifiers across archive shards")
            target.update(obj)
    return entries,synsets

def load_private():
    api=HfApi(token=TOKEN)
    tree=list(api.list_repo_tree(repo_id=HF_REPO,repo_type="dataset",revision=HF_REVISION,recursive=True))
    paths=sorted(x.path for x in tree if getattr(x,"path","").startswith(HF_ROOT) and x.path.lower().endswith(".json"))
    entries={}; synsets={}
    for path in paths:
        base=Path(path).name
        if base in {"frames.json","metadata.json"}: continue
        local=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=path,revision=HF_REVISION,token=TOKEN)
        obj=json.loads(Path(local).read_text(encoding="utf-8"))
        target=entries if base.startswith("entries-") else synsets
        overlap=set(target)&set(obj)
        if overlap: raise RuntimeError("Duplicate record identifiers across private shards")
        target.update(obj)
    return entries,synsets

def main():
    private_entries,private_synsets=load_private()
    official_entries,official_synsets=load_archive(download())
    private=extract_graphs(private_entries,private_synsets)
    official=extract_graphs(official_entries,official_synsets)
    diff=compare_graphs(private,official)
    expected_before,expected_after=355064,348517
    if diff["combined_before_edge_count"]!=expected_before or diff["combined_after_edge_count"]!=expected_after:
        raise RuntimeError(
          "Expanded relation totals do not reconcile with OEWN release metadata: "
          f"{diff['combined_before_edge_count']} / {diff['combined_after_edge_count']}"
        )
    vocab=json.loads(Path("vocabulary.json").read_text(encoding="utf-8"))
    words={" ".join(row[0].casefold().replace("_"," ").split()) for row in vocab}
    scope=summarize_boku_scope(words,private_entries,official_entries,private,official)
    edge_queue=build_boku_edge_review_queue(words,private_entries,official_entries,private,official)
    # Hash samples are linkage identifiers, not anonymization. Keep them out of public reports.
    for level_report in diff.get("levels", {}).values():
        level_report.pop("sample_removed_edge_hashes", None)
        level_report.pop("sample_added_edge_hashes", None)
    for overlap_report in (
        relation_source_overlap(private_entries,official_entries,"exemplifies"),
        relation_source_overlap(private_entries,official_entries,"exemplifies",words),
    ):
        overlap_report.pop("sample_changed_source_locator_hashes", None)
    all_overlap = relation_source_overlap(private_entries,official_entries,"exemplifies")
    boku_overlap = relation_source_overlap(private_entries,official_entries,"exemplifies",words)
    all_overlap.pop("sample_changed_source_locator_hashes", None)
    boku_overlap.pop("sample_changed_source_locator_hashes", None)
    report={
      "policy":"aggregate_counts_only_no_words_record_ids_or_linkage_hash_arrays",
      "private_release":{"revision":HF_REVISION,"entry_records":len(private_entries),"synset_records":len(private_synsets)},
      "official_release":{"tag":"2026-edition","commit":"31eff7383c1e4e23e795047ee6ffa5299cc21155","archive_sha256":EXPECTED_SHA256,"entry_records":len(official_entries),"synset_records":len(official_synsets)},
      "official_metadata_relation_totals":{"2025":expected_before,"2026":expected_after},
      "relation_graph_diff":diff,
      "sense_relation_target_resolution":{
        "private_2025":sense_target_resolution(private_entries,private_synsets),
        "official_2026":sense_target_resolution(official_entries,official_synsets)
      },
      "exemplifies_source_overlap":{
        "all_vocabulary":all_overlap,
        "boku_vocabulary":boku_overlap
      },
      "boku_scoped_relation_impact":scope,
      "boku_relation_edge_review_queue_summary":edge_queue["summary"],
      "raw_lexical_forms_or_record_identifiers_exported":False,
      "interpretation":"A relation edge is a directed (record ID, relation field, target ID) triple. Synset and sense edges are counted separately. Inverse relation directions are retained, not collapsed."
    }
    out=Path("oewn-relation-diff");out.mkdir(exist_ok=True)
    (out/"relation-diff.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"boku-relation-edge-review-queue.json").write_text(json.dumps(edge_queue,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
    print(json.dumps({"boku_relation_edge_review_queue_summary":edge_queue["summary"]},indent=2))
if __name__=="__main__": main()
