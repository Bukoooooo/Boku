#!/usr/bin/env python3
"""Publish hash/locator-only Linguabase review queues to private HF storage."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
SOURCE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
PRIVATE_BRANCH = "research-linguabase-review-queues-2026-12-15"
ALLOWED_ITEM_KEYS = {
    "dataset_id", "source_file", "source_record_locator", "source_record_hash",
    "duplicate_group_hash", "duplicate_key_hash", "duplicate_payload_class",
    "differing_payload_fields", "reason", "status", "tier",
}
FORBIDDEN_ITEM_KEYS = {
    "word", "lemma", "form", "definition", "clue", "clue_text", "text",
    "example", "payload", "headword", "meaning", "synset_id", "sense_id",
}


def validate_queue(payload: dict) -> int:
    if payload.get("source_revision") != SOURCE_REVISION:
        raise ValueError("Review queue source revision does not match the pinned Linguabase snapshot.")
    items = payload.get("items")
    if not isinstance(items, list):
        raise ValueError("Review queue must contain an items array.")
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"Review item {index} is not an object.")
        keys = set(item)
        forbidden = keys & FORBIDDEN_ITEM_KEYS
        unexpected = keys - ALLOWED_ITEM_KEYS
        if forbidden:
            raise ValueError(f"Review item {index} contains raw lexical/payload fields: {sorted(forbidden)}")
        if unexpected:
            raise ValueError(f"Review item {index} contains unapproved fields: {sorted(unexpected)}")
        if not item.get("source_file") or not item.get("source_record_locator") or not item.get("source_record_hash"):
            raise ValueError(f"Review item {index} lacks a source locator/hash.")
    return len(items)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--queue-path", required=True)
    parser.add_argument("--queue-name", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9-]{1,80}", args.queue_name):
        raise SystemExit("--queue-name must be a lowercase slug.")
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is not configured.")
    path = Path(args.queue_path)
    payload_bytes = path.read_bytes()
    payload = json.loads(payload_bytes)
    item_count = validate_queue(payload)
    digest = hashlib.sha256(payload_bytes).hexdigest()
    workflow_sha = os.environ.get("GITHUB_SHA", "manual")
    remote_path = f"review-queues/{args.queue_name}-{workflow_sha}.json"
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
            raise RuntimeError("A different private Linguabase queue already exists at this versioned path.")
        status = "already_published_identical"
    else:
        api.upload_file(
            path_or_fileobj=path,
            path_in_repo=remote_path,
            repo_id=REPO,
            repo_type="dataset",
            revision=PRIVATE_BRANCH,
            commit_message="Publish private Linguabase locator/hash review queue",
            token=token,
        )
        status = "published"
    verified = hf_hub_download(
        repo_id=REPO, repo_type="dataset", filename=remote_path,
        revision=PRIVATE_BRANCH, token=token, force_download=True,
    )
    if Path(verified).read_bytes() != payload_bytes:
        raise RuntimeError("Private Linguabase queue failed byte verification.")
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
