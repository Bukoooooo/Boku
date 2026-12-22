#!/usr/bin/env python3
"""Validate private MorphoSeg/Fixie reviewer submissions and publish aggregates only."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

from huggingface_hub import HfApi, hf_hub_download

from research.datasets.validate_morphoseg_fixie_human_decisions import validate_all

REPO = "Gwizdo/Boku-Datasets"
PACKET_PREFIX = "morphoseg-fixie-private-review/"
PACKET_FILES = (
    "integrity-review.json",
    "priority-2-review.json",
    "priority-3-review.json",
    "priority-4-review.json",
)
DECISION_FILES = ("P1-decisions.jsonl", "P2-decisions.jsonl", "P3-decisions.jsonl", "P4-decisions.jsonl")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_extract_packet(archive_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        expected = {PACKET_PREFIX + name for name in PACKET_FILES}
        if not expected.issubset(set(names)):
            raise ValueError("Pinned private packet is missing one or more required tier files.")
        for member in names:
            relative = PurePosixPath(member)
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError("Private packet contains an unsafe archive path.")
            if member in expected:
                target = output_dir / Path(*relative.parts[1:])
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(member) as source, target.open("wb") as destination:
                    shutil.copyfileobj(source, destination)


def aggregate_only_summary(validation: dict, packet_sha256: str, decision_files_present: list[str]) -> dict:
    if not validation.get("valid"):
        raise ValueError("Reviewer submission failed validation; no summary may be published.")
    priorities = validation["priorities"]
    return {
        "summary_type": "morphoseg_fixie_human_review_progress",
        "schema_version": 1,
        "valid": True,
        "packet_sha256": packet_sha256,
        "review_queue_items": validation["review_queue_items"],
        "decisions_submitted": validation["decisions_submitted"],
        "valid_decisions": validation["valid_decisions"],
        "pending": validation["pending"],
        "decision_files_present": sorted(decision_files_present),
        "priorities": {
            prefix: {
                "packet_items": values["packet_items"],
                "decisions_submitted": values["decisions_submitted"],
                "valid_decisions": values["valid_decisions"],
                "pending": values["pending"],
                "decision_counts": values["decision_counts"],
            }
            for prefix, values in sorted(priorities.items())
        },
        "automatic_approval": False,
        "production_import_authorized": False,
        "rights_cleared": False,
    }


def main() -> None:
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is required.")
    packet_branch = os.environ["PACKET_BRANCH"]
    packet_archive = os.environ["PACKET_ARCHIVE"]
    decisions_branch = os.environ["DECISIONS_BRANCH"]
    decisions_path = os.environ["DECISIONS_PATH"].strip("/")
    run_id = os.environ["GITHUB_RUN_ID"]
    api = HfApi(token=token)

    with tempfile.TemporaryDirectory(prefix="boku-private-intake-") as tmp:
        root = Path(tmp)
        archive_path = Path(hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=packet_archive,
            revision=packet_branch, token=token, force_download=True,
        ))
        packet_hash = sha256_file(archive_path)
        packet_dir = root / "packet"
        safe_extract_packet(archive_path, packet_dir)
        decisions_dir = root / "decisions"
        decisions_dir.mkdir()
        present = []
        for filename in DECISION_FILES:
            remote_path = f"{decisions_path}/{filename}"
            if api.file_exists(repo_id=REPO, repo_type="dataset",
                               filename=remote_path, revision=decisions_branch):
                downloaded = Path(hf_hub_download(
                    repo_id=REPO, repo_type="dataset", filename=remote_path,
                    revision=decisions_branch, token=token, force_download=True,
                ))
                shutil.copyfile(downloaded, decisions_dir / filename)
                present.append(filename)

        validation = validate_all(packet_dir, decisions_dir)
        if not validation["valid"]:
            print(json.dumps({
                "intake_valid": False,
                "validation_error_count": len(validation["errors"]),
                "aggregate_published": False,
                "private_decisions_retained_in_private_repository": True,
            }, sort_keys=True))
            raise SystemExit("Decision intake failed validation. Correct the private files and rerun.")

        summary = aggregate_only_summary(validation, packet_hash, present)
        output = root / "aggregate-summary.json"
        output.write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        branch = f"review/morphoseg-fixie-progress-run-{run_id}"
        api.create_branch(repo_id=REPO, repo_type="dataset", branch=branch,
                          revision="main", exist_ok=True)
        path_in_repo = f"review-progress/morphoseg-fixie/run-{run_id}/aggregate-summary.json"
        api.upload_file(
            path_or_fileobj=str(output), path_in_repo=path_in_repo,
            repo_id=REPO, repo_type="dataset", revision=branch,
            commit_message="Publish aggregate-only MorphoSeg/Fixie review progress",
            token=token,
        )
        published = Path(hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=path_in_repo,
            revision=branch, token=token, force_download=True,
        ))
        if sha256_file(output) != sha256_file(published):
            raise SystemExit("Aggregate summary remote byte verification failed.")
        print(json.dumps({
            "intake_valid": True,
            "aggregate_published": True,
            "private_repository": REPO,
            "summary_branch": branch,
            "summary_path": path_in_repo,
            "review_queue_items": summary["review_queue_items"],
            "valid_decisions": summary["valid_decisions"],
            "pending": summary["pending"],
            "decision_files_present": present,
            "raw_decisions_published": False,
            "reviewer_notes_published": False,
            "lexical_records_published": False,
            "automatic_approval": False,
            "production_import_authorized": False,
            "remote_byte_verified": True,
        }, sort_keys=True))


if __name__ == "__main__":
    main()
