#!/usr/bin/env python3
"""Publish Etymology-DB source-bearing review CSVs to the private HF dataset only."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
SOURCE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
PRIVATE_BRANCH = "research-etymology-db-review-2026-12-15"
PRIVATE_ROOT = "review-queues/etymology-db-source-review-2026-12-15"
OUTPUT_DIR = Path("dataset-audit/etymology-db")
SOURCE_FILES = (
    "etymology-db-english-candidate-review-queue.csv",
    "etymology-db-lexeme-derivation-boku-crosscheck.csv",
    "morphynet-boku-lexeme-pair-crosscheck.csv",
    "etymology-db-only-pair-priority.csv",
    "morphynet-only-pair-priority.csv",
    "source-only-family-review-template.csv",
    "source-only-family-review-with-oewn.csv",
    "source-only-family-review-oewn-priority.csv",
    "source-only-family-review-evidence-packet.csv",
    "source-only-family-review-evidence-with-linguabase.csv",
    "top-oewn-family-review-pack.csv",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def csv_data_rows(path: Path) -> int:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader, None)
        return sum(1 for _ in reader)


def build_manifest(output_dir: Path = OUTPUT_DIR, filenames: tuple[str, ...] = SOURCE_FILES) -> dict:
    files = []
    for name in filenames:
        path = output_dir / name
        if not path.is_file():
            raise FileNotFoundError(f"Required private review file is missing: {path}")
        files.append({
            "filename": name,
            "bytes": path.stat().st_size,
            "sha256": sha256_file(path),
            "data_rows": csv_data_rows(path),
        })
    return {
        "schema_version": "1.0.0",
        "visibility": "private",
        "purpose": "Human review of Etymology-DB and MorphyNet candidate relations affecting Boku vocabulary.",
        "source_dataset_revision": SOURCE_REVISION,
        "upstream_etymology_db_commit": "35bf42b83b5911e7778e3ed0d0837dc9d12537f9",
        "review_policy": "All rows are unapproved candidates. No automatic acceptance, rejection, merge, or production import.",
        "files": files,
        "summary": {
            "file_count": len(files),
            "total_bytes": sum(item["bytes"] for item in files),
            "total_data_rows": sum(item["data_rows"] for item in files),
        },
    }


def upload_immutable(api: HfApi, token: str, path: Path, remote_path: str, payload: bytes | None = None) -> str:
    data = payload if payload is not None else path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if api.file_exists(repo_id=REPO, repo_type="dataset", filename=remote_path, revision=PRIVATE_BRANCH):
        existing = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=remote_path,
            revision=PRIVATE_BRANCH, token=token, force_download=True,
        )
        if sha256_file(Path(existing)) != digest:
            raise RuntimeError(f"Private review file already exists with different bytes: {remote_path}")
        return "already_published_identical"
    api.upload_file(
        path_or_fileobj=path if payload is None else __import__("io").BytesIO(payload),
        path_in_repo=remote_path,
        repo_id=REPO,
        repo_type="dataset",
        revision=PRIVATE_BRANCH,
        commit_message="Publish private Etymology-DB review materials",
        token=token,
    )
    existing = hf_hub_download(
        repo_id=REPO, repo_type="dataset", filename=remote_path,
        revision=PRIVATE_BRANCH, token=token, force_download=True,
    )
    if sha256_file(Path(existing)) != digest:
        raise RuntimeError(f"Private review upload verification failed: {remote_path}")
    return "published"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--files", nargs="*", default=list(SOURCE_FILES))
    parser.add_argument("--private-root", default=PRIVATE_ROOT)
    args = parser.parse_args()
    filenames = tuple(args.files)
    if not filenames or any(name not in SOURCE_FILES for name in filenames):
        raise SystemExit("--files must be a non-empty subset of the reviewed Etymology-DB CSV list.")
    if args.self_test:
        manifest = build_manifest(filenames=filenames)
        print(json.dumps({"self_test": "passed", "file_count": manifest["summary"]["file_count"]}))
        return
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is not configured.")
    manifest = build_manifest(filenames=filenames)
    private_root = args.private_root.strip('/')
    api = HfApi(token=token)
    api.create_branch(
        repo_id=REPO, repo_type="dataset",
        branch=PRIVATE_BRANCH, revision=SOURCE_REVISION, exist_ok=True,
    )
    statuses = {}
    for item in manifest["files"]:
        name = item["filename"]
        statuses[name] = upload_immutable(api, token, OUTPUT_DIR / name, f"{private_root}/{name}")
    readme = (
        "# Private Etymology-DB source review materials\n\n"
        "**Visibility:** private Hugging Face dataset repository only.\n\n"
        f"**Pinned source dataset revision:** `{SOURCE_REVISION}`  \n"
        "**Upstream Etymology-DB commit:** `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`\n\n"
        "This directory contains source-bearing candidate and evidence CSVs for controlled human review. "
        "The files are not approved dictionary content. Do not copy them to public GitHub artifacts, "
        "commit them to the Boku repository, or import them into production without separate linguistic, "
        "licensing, and product-owner approval.\n"
    ).encode("utf-8")
    statuses["README.md"] = upload_immutable(
        api, token, OUTPUT_DIR / SOURCE_FILES[0],
        f"{private_root}/README.md", payload=readme,
    )
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    statuses["manifest.json"] = upload_immutable(
        api, token, OUTPUT_DIR / SOURCE_FILES[0],
        f"{private_root}/manifest.json", payload=manifest_bytes,
    )
    print(json.dumps({
        "status": "private_etymology_review_materials_published",
        "private_branch": PRIVATE_BRANCH,
        "private_path": private_root,
        "file_count": manifest["summary"]["file_count"],
        "total_bytes": manifest["summary"]["total_bytes"],
        "total_data_rows": manifest["summary"]["total_data_rows"],
        "statuses": statuses,
        "public_artifact_contains_source_csvs": False,
        "automatic_decisions_made": False,
    }, indent=2))


if __name__ == "__main__":
    main()
