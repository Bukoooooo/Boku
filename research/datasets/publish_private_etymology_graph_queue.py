#!/usr/bin/env python3
"""Publish Etymology-DB graph locator/hash review rows to private HF storage."""
from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
SOURCE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
PRIVATE_BRANCH = "research-etymology-db-review-2026-12-15"
ALLOWED_ITEM_KEYS = {
    "source_file", "source_record_locator", "source_record_hash", "reason", "status",
}
FORBIDDEN_ITEM_KEYS = {
    "word", "lemma", "form", "definition", "text", "example", "payload",
    "term", "related_term", "term_id", "related_term_id", "synset_id",
}


def validate_queue(payload: dict) -> int:
    source_sha = payload.get("source_sha256")
    if not isinstance(source_sha, str) or not re.fullmatch(r"[0-9a-f]{64}", source_sha):
        raise ValueError("Queue must identify the pinned source archive by SHA-256.")
    items = payload.get("items")
    if not isinstance(items, list):
        raise ValueError("Queue must contain an items array.")
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"Review item {index} is not an object.")
        keys = set(item)
        forbidden = keys & FORBIDDEN_ITEM_KEYS
        unexpected = keys - ALLOWED_ITEM_KEYS
        if forbidden:
            raise ValueError(f"Review item {index} contains raw lexical/record fields: {sorted(forbidden)}")
        if unexpected:
            raise ValueError(f"Review item {index} contains unapproved fields: {sorted(unexpected)}")
        if not all(item.get(k) for k in ("source_file", "source_record_locator", "source_record_hash")):
            raise ValueError(f"Review item {index} lacks a source locator/hash.")
    return len(items)


def main() -> None:
    queue_path = Path("etymology-db-release-audit/etymology-db-graph-review-queue.json")
    payload_bytes = queue_path.read_bytes()
    payload = json.loads(payload_bytes)
    item_count = validate_queue(payload)
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is not configured.")
    workflow_sha = os.environ.get("GITHUB_SHA", "manual")
    remote_path = f"review-queues/etymology-db-graph-review-{workflow_sha}.json"
    digest = hashlib.sha256(payload_bytes).hexdigest()
    api = HfApi(token=token)
    api.create_branch(
        repo_id=REPO, repo_type="dataset",
        branch=PRIVATE_BRANCH, revision=SOURCE_REVISION, exist_ok=True,
    )
    if api.file_exists(repo_id=REPO, repo_type="dataset", filename=remote_path, revision=PRIVATE_BRANCH):
        existing = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=remote_path,
            revision=PRIVATE_BRANCH, token=token, force_download=True,
        )
        if Path(existing).read_bytes() != payload_bytes:
            raise RuntimeError("A different private Etymology graph queue exists at this versioned path.")
        status = "already_published_identical"
    else:
        api.upload_file(
            path_or_fileobj=queue_path,
            path_in_repo=remote_path,
            repo_id=REPO,
            repo_type="dataset",
            revision=PRIVATE_BRANCH,
            commit_message="Publish private Etymology-DB graph review queue",
            token=token,
        )
        status = "published"
    verified = hf_hub_download(
        repo_id=REPO, repo_type="dataset", filename=remote_path,
        revision=PRIVATE_BRANCH, token=token, force_download=True,
    )
    if Path(verified).read_bytes() != payload_bytes:
        raise RuntimeError("Private Etymology graph queue failed byte verification.")
    print(json.dumps({
        "status": status,
        "private_repository": REPO,
        "private_branch": PRIVATE_BRANCH,
        "private_path": remote_path,
        "review_items": item_count,
        "queue_sha256": digest,
        "raw_lexical_fields_present": False,
        "public_artifact_contains_review_queue": False,
    }, indent=2))


if __name__ == "__main__":
    main()
