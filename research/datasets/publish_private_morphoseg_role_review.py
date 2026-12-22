#!/usr/bin/env python3
"""Publish source-bearing Fixie/MorphoSeg review rows to the private HF mirror only."""
from __future__ import annotations
import hashlib
import io
import json
import os
import zipfile
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
BRANCH = "research-morphoseg-fixie-role-review-2026-12-14"
REVISION_TAG = os.environ.get("GITHUB_SHA", "local")[:12]
PRIVATE_PATH = f"review-queues/morphoseg-fixie-role-review-2026-12-14-{REVISION_TAG}.zip"
FILES = ["morphoseg-fixie-private-review/role-review.json",
         "morphoseg-fixie-private-review/integrity-review.json",
         "morphoseg-fixie-private-review/priority-2-review.json",
         "morphoseg-fixie-private-review/priority-3-review.json",
         "morphoseg-fixie-private-review/priority-4-review.json",
         "morphoseg-fixie-private-review/decision-templates/P1-decisions-template.jsonl",
         "morphoseg-fixie-private-review/decision-templates/P2-decisions-template.jsonl",
         "morphoseg-fixie-private-review/decision-templates/P3-decisions-template.jsonl",
         "morphoseg-fixie-private-review/decision-templates/P4-decisions-template.jsonl",
         "morphoseg-fixie-private-review/README.md",
         "research/datasets/morphoseg_role_review_decision_schema.json",
         "research/datasets/morphoseg_fixie_human_decision_schema.json",
         "research/datasets/validate_morphoseg_fixie_human_decisions.py"]


def validate_priority_coverage(root: Path) -> dict:
    report = json.loads((root / "morphoseg-fixie-role-audit/role-audit.json").read_text(encoding="utf-8"))
    packets = {
        "P1_integrity_or_role_label_problem": json.loads((root / "morphoseg-fixie-private-review/integrity-review.json").read_text(encoding="utf-8")),
        "P2_role_conflict_or_unresolved_alignment": json.loads((root / "morphoseg-fixie-private-review/priority-2-review.json").read_text(encoding="utf-8")),
        "P3_multiple_analyses": json.loads((root / "morphoseg-fixie-private-review/priority-3-review.json").read_text(encoding="utf-8")),
        "P4_surface_segmentation_disagreement": json.loads((root / "morphoseg-fixie-private-review/priority-4-review.json").read_text(encoding="utf-8")),
    }
    expected = report.get("review_priority_counts_exclusive")
    if not isinstance(expected, dict):
        raise ValueError("Aggregate audit is missing exclusive priority counts.")
    words_by_priority = {}
    for priority, packet in packets.items():
        if packet.get("priority") != priority or not isinstance(packet.get("items"), list):
            raise ValueError(f"{priority} packet is missing or malformed.")
        words = []
        for item in packet["items"]:
            if not isinstance(item, dict) or not isinstance(item.get("word"), str) or not item["word"]:
                raise ValueError(f"{priority} packet contains an item without a word.")
            words.append(item["word"])
        if len(words) != len(set(words)):
            raise ValueError(f"{priority} packet contains duplicate words.")
        words_by_priority[priority] = set(words)
        if len(words) != expected.get(priority):
            raise ValueError(f"{priority} packet count does not match the aggregate audit.")
    priorities = list(words_by_priority)
    for index, priority in enumerate(priorities):
        for other in priorities[index + 1:]:
            if words_by_priority[priority] & words_by_priority[other]:
                raise ValueError(f"Priority packets overlap: {priority} and {other}.")
    total = sum(len(words) for words in words_by_priority.values())
    if total != report.get("review_queue_items"):
        raise ValueError("Priority packets do not cover the complete review queue.")
    return {
        "review_queue_words": total,
        "priority_word_counts": {key: len(value) for key, value in words_by_priority.items()},
        "priorities_are_disjoint": True,
        "complete_queue_coverage": True,
    }


def build_private_zip(root: Path) -> bytes:
    validate_priority_coverage(root)
    role_packet = json.loads((root / "morphoseg-fixie-private-review/role-review.json").read_text(encoding="utf-8"))
    integrity_packet = json.loads((root / "morphoseg-fixie-private-review/integrity-review.json").read_text(encoding="utf-8"))
    if not isinstance(role_packet.get("items"), list):
        raise ValueError("Private role-review packet must contain an items array.")
    integrity_items = integrity_packet.get("items")
    if (integrity_packet.get("priority") != "P1_integrity_or_role_label_problem"
            or integrity_packet.get("automatic_repair") is not False
            or not isinstance(integrity_items, list)):
        raise ValueError("Private P1 integrity packet has an invalid shape or unsafe repair flag.")
    item_ids = [item.get("item_id") for item in integrity_items if isinstance(item, dict)]
    if len(item_ids) != len(integrity_items) or len(set(item_ids)) != len(item_ids):
        raise ValueError("Private P1 integrity packet contains invalid or duplicate item identifiers.")
    p2_packet = json.loads((root / "morphoseg-fixie-private-review/priority-2-review.json").read_text(encoding="utf-8"))
    p2_items = p2_packet.get("items")
    if (p2_packet.get("priority") != "P2_role_conflict_or_unresolved_alignment"
            or p2_packet.get("automatic_role_resolution") is not False
            or not isinstance(p2_items, list)):
        raise ValueError("Private P2 role-review packet has an invalid shape or unsafe resolution flag.")
    p2_pair_ids = [item.get("pair_id") for item in p2_items if isinstance(item, dict)]
    if len(p2_pair_ids) != len(p2_items) or len(set(p2_pair_ids)) != len(p2_pair_ids):
        raise ValueError("Private P2 role-review packet contains invalid or duplicate pair identifiers.")
    p3_packet = json.loads((root / "morphoseg-fixie-private-review/priority-3-review.json").read_text(encoding="utf-8"))
    p3_items = p3_packet.get("items")
    if (p3_packet.get("priority") != "P3_multiple_analyses"
            or p3_packet.get("automatic_analysis_selection") is not False
            or not isinstance(p3_items, list)):
        raise ValueError("Private P3 multiple-analysis packet has an invalid shape or unsafe selection flag.")
    p3_item_ids = [item.get("item_id") for item in p3_items if isinstance(item, dict)]
    if len(p3_item_ids) != len(p3_items) or len(set(p3_item_ids)) != len(p3_item_ids):
        raise ValueError("Private P3 multiple-analysis packet contains invalid or duplicate item identifiers.")
    p4_packet = json.loads((root / "morphoseg-fixie-private-review/priority-4-review.json").read_text(encoding="utf-8"))
    p4_items = p4_packet.get("items")
    if (p4_packet.get("priority") != "P4_surface_segmentation_disagreement"
            or p4_packet.get("automatic_segmentation_selection") is not False
            or not isinstance(p4_items, list)):
        raise ValueError("Private P4 segmentation-disagreement packet has an invalid shape or unsafe selection flag.")
    p4_item_ids = [item.get("item_id") for item in p4_items if isinstance(item, dict)]
    if len(p4_item_ids) != len(p4_items) or len(set(p4_item_ids)) != len(p4_item_ids):
        raise ValueError("Private P4 segmentation-disagreement packet contains invalid or duplicate item identifiers.")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in FILES:
            source = root / relative
            if not source.is_file():
                raise FileNotFoundError(f"Required private review material is missing: {relative}")
            info = zipfile.ZipInfo(relative, date_time=(2026, 12, 14, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return buffer.getvalue()


def publish(payload: bytes, token: str) -> tuple[str, str | None]:
    api = HfApi(token=token)
    api.create_branch(repo_id=REPO, repo_type="dataset", branch=BRANCH,
                      revision="main", exist_ok=True)
    if api.file_exists(repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH, revision=BRANCH):
        existing_path = hf_hub_download(repo_id=REPO, repo_type="dataset",
            filename=PRIVATE_PATH, revision=BRANCH, token=token, force_download=True)
        if Path(existing_path).read_bytes() != payload:
            raise RuntimeError("A different private role-review packet already exists; refusing to overwrite.")
        return "already_published_identical", None
    result = api.upload_file(path_or_fileobj=io.BytesIO(payload), path_in_repo=PRIVATE_PATH,
        repo_id=REPO, repo_type="dataset", revision=BRANCH,
        commit_message="Publish private MorphoSeg and Fixie role-review packet", token=token)
    return "published", getattr(result, "commit_url", None)


def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is required")
    packet_path = Path("morphoseg-fixie-private-review/role-review.json")
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    payload = build_private_zip(Path("."))
    status, commit_url = publish(payload, token)
    print(json.dumps({
        "status": status, "private_repository": REPO, "private_branch": BRANCH,
        "private_path": PRIVATE_PATH, "review_items": len(packet.get("items", [])),
        "p1_integrity_review_items": len(json.loads(Path("morphoseg-fixie-private-review/integrity-review.json").read_text(encoding="utf-8")).get("items", [])),
        "p2_role_review_pairs": len(json.loads(Path("morphoseg-fixie-private-review/priority-2-review.json").read_text(encoding="utf-8")).get("items", [])),
        "p3_multiple_analysis_words": len(json.loads(Path("morphoseg-fixie-private-review/priority-3-review.json").read_text(encoding="utf-8")).get("items", [])),
        "p4_surface_disagreement_words": len(json.loads(Path("morphoseg-fixie-private-review/priority-4-review.json").read_text(encoding="utf-8")).get("items", [])),
        "priority_coverage": validate_priority_coverage(Path(".")),
        "archive_bytes": len(payload), "archive_sha256": hashlib.sha256(payload).hexdigest(),
        "commit_url": commit_url, "public_artifact_contains_raw_review_rows": False
    }, indent=2))


if __name__ == "__main__":
    main()
