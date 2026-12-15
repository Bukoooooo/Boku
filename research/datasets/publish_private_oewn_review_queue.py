#!/usr/bin/env python3
"""Publish the human-readable Boku OEWN relation review packet to private HF only."""
from __future__ import annotations
import hashlib, io, json, os
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download
from compare_oewn_relation_graphs import (
    HF_REPO, TOKEN, download, load_archive, load_private
)
from oewn_relation_diff import build_private_boku_edge_review_queue, extract_graphs
from oewn_vocabulary_impact import load_boku_vocabulary_words

BRANCH="research-oewn-relation-review-2026-12-14"


def main():
    if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
    private_entries,private_synsets=load_private()
    official_entries,official_synsets=load_archive(download())
    before=extract_graphs(private_entries,private_synsets)
    after=extract_graphs(official_entries,official_synsets)
    vocabulary=json.loads(Path("vocabulary.json").read_text(encoding="utf-8"))
    words=load_boku_vocabulary_words(vocabulary)
    queue=build_private_boku_edge_review_queue(
        words,private_entries,official_entries,private_synsets,official_synsets,before,after
    )
    payload=(json.dumps(queue,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
    digest=hashlib.sha256(payload).hexdigest()
    api=HfApi(token=TOKEN)
    workflow_sha=os.environ.get("GITHUB_SHA","manual")
    path_in_repo=f"review-queues/oewn-relation-review-{workflow_sha}.json"
    api.create_branch(repo_id=HF_REPO,repo_type="dataset",branch=BRANCH,
                      revision="main",exist_ok=True)
    if api.file_exists(repo_id=HF_REPO,repo_type="dataset",filename=path_in_repo,revision=BRANCH):
        existing=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=path_in_repo,
                                 revision=BRANCH,token=TOKEN,force_download=True)
        if Path(existing).read_bytes()!=payload:
            raise RuntimeError("A different private OEWN review queue already exists at this versioned path.")
        status="already_published_identical"
        result=None
    else:
        result=api.upload_file(
          path_or_fileobj=io.BytesIO(payload),
          path_in_repo=path_in_repo,
          repo_id=HF_REPO,
          repo_type="dataset",
          revision=BRANCH,
          commit_message="Add private OEWN 2025-2026 Boku relation review queue",
          token=TOKEN,
        )
        status="published"
    verified=hf_hub_download(repo_id=HF_REPO,repo_type="dataset",filename=path_in_repo,
                             revision=BRANCH,token=TOKEN,force_download=True)
    if Path(verified).read_bytes()!=payload:
        raise RuntimeError("Private OEWN relation queue failed byte verification.")
    print(json.dumps({
      "status":status,
      "private_repository":HF_REPO,
      "private_branch":BRANCH,
      "private_path":path_in_repo,
      "review_queue_sha256":digest,
      "review_queue_summary":queue["summary"],
      "commit_url":getattr(result,"commit_url",None),
      "raw_queue_printed_to_logs":False,
      "public_repository_artifact_contains_raw_review_rows":False,
    },indent=2))

if __name__=="__main__": main()
