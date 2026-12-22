#!/usr/bin/env python3
"""Prepare a reviewer kit containing blank P1-P4 JSONL templates only."""
from __future__ import annotations
import hashlib, json, os, shutil, tempfile, zipfile
from pathlib import Path, PurePosixPath
from huggingface_hub import hf_hub_download
try:
    from research.datasets.validate_morphoseg_fixie_human_decisions import build_templates, packet_items
except ModuleNotFoundError:
    from validate_morphoseg_fixie_human_decisions import build_templates, packet_items

REPO = "Gwizdo/Boku-Datasets"
PACKET_PREFIX = "morphoseg-fixie-private-review/"
PACKET_FILES = ("integrity-review.json", "priority-2-review.json", "priority-3-review.json", "priority-4-review.json")

def extract_review_packet(archive_path: Path, packet_dir: Path) -> None:
    packet_dir.mkdir(parents=True, exist_ok=True)
    expected = {PACKET_PREFIX + name for name in PACKET_FILES}
    with zipfile.ZipFile(archive_path) as archive:
        if not expected.issubset(set(archive.namelist())):
            raise ValueError("Private packet is missing one or more P1-P4 review files.")
        for member in expected:
            path = PurePosixPath(member)
            if path.is_absolute() or ".." in path.parts:
                raise ValueError("Unsafe path in private review archive.")
            with archive.open(member) as source, (packet_dir / path.name).open("wb") as destination:
                shutil.copyfileobj(source, destination)

def write_guide(output_dir: Path, packet_sha256: str) -> None:
    guide = """# Boku MorphoSeg/Fixie reviewer kit

This kit contains four blank JSONL decision templates. It intentionally excludes
all words, segmentations, source rows, and reviewer packet contents.

## How to complete it
1. Open the JSONL file for the priority tier you are reviewing.
2. Each line is one JSON object. Keep one object per line.
3. Fill in the blank fields. Do not change review_item_id or priority.
4. Use a pseudonymous value for reviewed_by.
5. Use a UTC timestamp such as 2026-12-22T12:30:00Z.
6. Use only a decision choice allowed for that tier. See the private packet README
   and decision schema for the full definitions.
7. For source-selection decisions, copy exact source-record SHA-256 values from
   the private review packet into selected_source_record_hashes.
8. Save completed files as P1-decisions.jsonl, P2-decisions.jsonl,
   P3-decisions.jsonl, and P4-decisions.jsonl.
9. Upload completed files to a new private branch in Gwizdo/Boku-Datasets,
   under review-decisions/morphoseg-fixie/.
10. Run the private decision-intake workflow and provide that branch name.

Partial submissions are allowed. Leave unreviewed rows blank, but do not submit
partially filled decision objects. Invalid or duplicate decisions stop publication.

## Privacy and release safeguards
- Keep completed JSONL files in the private Hugging Face dataset repository.
- Do not paste reviewer notes or source records into public GitHub issues or PRs.
- The intake workflow publishes aggregate counts only.
- A validated decision is a review record, not automatic approval for Boku.
- No production import or release is authorized by this kit.

Pinned private packet SHA-256: """ + packet_sha256 + """
"""
    (output_dir / "README.md").write_text(guide, encoding="utf-8")

def create_kit_zip(output_dir: Path, zip_path: Path) -> list[str]:
    files = sorted(p for p in output_dir.iterdir() if p.is_file())
    expected = {"P1-decisions-template.jsonl", "P2-decisions-template.jsonl",
                "P3-decisions-template.jsonl", "P4-decisions-template.jsonl", "README.md"}
    if {p.name for p in files} != expected:
        raise ValueError("Reviewer kit must contain exactly four templates and README.")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, arcname=path.name)
    return [p.name for p in files]

def main() -> None:
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is required.")
    with tempfile.TemporaryDirectory(prefix="boku-reviewer-kit-") as tmp:
        root = Path(tmp)
        archive_path = Path(hf_hub_download(repo_id=REPO, repo_type="dataset",
            filename=os.environ["PACKET_ARCHIVE"], revision=os.environ["PACKET_BRANCH"],
            token=token, force_download=True))
        packet_hash = hashlib.sha256(archive_path.read_bytes()).hexdigest()
        packet_dir, output_dir = root / "packet", root / "kit"
        extract_review_packet(archive_path, packet_dir)
        indexed = packet_items(packet_dir)
        output_dir.mkdir()
        counts = build_templates(indexed, output_dir)
        write_guide(output_dir, packet_hash)
        kit_zip = Path("morphoseg-fixie-reviewer-kit.zip")
        files = create_kit_zip(output_dir, kit_zip)
        print(json.dumps({"kit_created": True, "files": files,
            "template_counts": {key.split("_")[0]: value["template_rows"] for key, value in sorted(counts.items())},
            "total_template_rows": sum(value["template_rows"] for value in counts.values()),
            "packet_sha256": packet_hash, "contains_lexical_words": False,
            "contains_source_rows": False, "contains_completed_decisions": False}, sort_keys=True))

if __name__ == "__main__":
    main()
