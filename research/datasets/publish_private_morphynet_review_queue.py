#!/usr/bin/env python3
"""Publish raw MorphyNet review materials to the private Hugging Face mirror only."""
from __future__ import annotations
import hashlib
import io
import json
import os
import zipfile
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
BRANCH = "research-morphynet-family-review-2026-12-14"
REVISION_TAG = os.environ.get("GITHUB_SHA", "local")[:12]
PRIVATE_PATH = f"review-queues/morphynet-family-review-queue-2026-12-14-{REVISION_TAG}.zip"
FILES = [
    "dataset-audit/morphynet-family-review-queue.csv",
    "dataset-audit/morphynet-family-review-summary.json",
    "dataset-audit/morphynet-unique-candidate-index.csv",
    "dataset-audit/morphynet-curated-family-review-index.csv",
    "dataset-audit/morphynet-prioritized-candidates.csv",
    "dataset-audit/morphynet-priority-summary.json",
    "dataset-audit/morphynet-oewn-derivation-crosscheck.csv",
    "dataset-audit/family-review-decisions-template.csv",
    "dataset-audit/family-review-template-summary.json",
    "dataset-audit/family-review-priority-shortlist.csv",
    "dataset-audit/family-review-priority-shortlist-summary.json",
    "dataset-audit/family-review-priority-shortlist-with-definitions.csv",
    "dataset-audit/family-review-priority-shortlist-definitions-summary.json",
    "research/datasets/family_review_decision_schema.json",
    "dataset-audit/oewn-sense-pos-private-review-queue.csv",
    "research/datasets/oewn_sense_pos_review_decision_schema.json",
    "dataset-audit/family-review-sense-pos-annotated.csv",
    "dataset-audit/family-review-sense-pos-clean.csv",
    "dataset-audit/family-review-sense-pos-hold.csv",
]

def build_private_zip(root: Path) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in FILES:
            source = root / relative
            if not source.is_file():
                raise FileNotFoundError(f"Required review material is missing: {relative}")
            info = zipfile.ZipInfo(relative, date_time=(2026, 12, 14, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return buffer.getvalue()

def publish(payload: bytes, token: str) -> tuple[str, str | None]:
    api = HfApi(token=token)
    api.create_branch(repo_id=REPO, repo_type="dataset", branch=BRANCH, revision="main", exist_ok=True)
    if api.file_exists(repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH, revision=BRANCH):
        existing_path = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH,
            revision=BRANCH, token=token, force_download=True,
        )
        if Path(existing_path).read_bytes() != payload:
            raise RuntimeError("A different private MorphyNet review packet already exists; refusing to overwrite.")
        return "already_published_identical", None
    result = api.upload_file(
        path_or_fileobj=io.BytesIO(payload),
        path_in_repo=PRIVATE_PATH,
        repo_id=REPO,
        repo_type="dataset",
        revision=BRANCH,
        commit_message="Publish private MorphyNet family review packet",
        token=token,
    )
    return "published", getattr(result, "commit_url", None)

def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is required")
    payload = build_private_zip(Path("."))
    digest = hashlib.sha256(payload).hexdigest()
    status, commit_url = publish(payload, token)
    print(json.dumps({
        "status": status,
        "private_repository": REPO,
        "private_branch": BRANCH,
        "private_path": PRIVATE_PATH,
        "file_count": len(FILES),
        "archive_bytes": len(payload),
        "archive_sha256": digest,
        "commit_url": commit_url,
        "raw_rows_printed": False,
        "public_artifact_contains_raw_review_rows": False,
    }, indent=2))

if __name__ == "__main__":
    main()
