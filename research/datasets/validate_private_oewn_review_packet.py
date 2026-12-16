#!/usr/bin/env python3
"""Validate human decisions in the private prioritized OEWN review packet."""
from __future__ import annotations
import json
import os
from collections import Counter
from pathlib import Path
from huggingface_hub import hf_hub_download
try:
    from research.datasets.oewn_private_review_triage import validate_review_decisions
except ModuleNotFoundError:
    from oewn_private_review_triage import validate_review_decisions

def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


REPO = "Gwizdo/Boku-Datasets"
REVISION = "research-oewn-relation-review-2026-12-14"
PRIVATE_PATH = "review-queues/oewn-priority-review-2026-12-14-v2.json"

def build_public_summary(packet):
    validation = validate_review_decisions(packet)
    items = packet.get("review_items", [])
    decisions = Counter(
        item.get("review_decision") if item.get("review_decision") is not None else "pending"
        for item in items
    )
    categories = Counter(item.get("review_category", "unknown") for item in items)
    return {
        "schema_version": 1,
        "visibility": "public_aggregate_only",
        "source": {"dataset": REPO, "private_revision": REVISION, "private_path": PRIVATE_PATH},
        "summary": {
            "total_items": len(items),
            "valid": validation["valid"],
            "issue_count": validation["issue_count"],
            "decisions": dict(sorted(decisions.items())),
            "categories": dict(sorted(categories.items())),
        },
        "privacy": {
            "contains_lexical_forms": False,
            "contains_record_ids": False,
            "contains_definitions": False,
            "contains_reviewer_names": False,
            "contains_row_samples": False,
        },
    }

def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is required")
    path = hf_hub_download(
        repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH,
        revision=REVISION, token=token, force_download=True,
    )
    packet = strict_json_loads(Path(path).read_text(encoding="utf-8"))
    report = build_public_summary(packet)
    out = Path("oewn-private-review-validation")
    out.mkdir(exist_ok=True)
    (out / "validation-summary.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "status": "review_validation_complete",
        "total_items": report["summary"]["total_items"],
        "valid": report["summary"]["valid"],
        "issue_count": report["summary"]["issue_count"],
        "decisions": report["summary"]["decisions"],
        "categories": report["summary"]["categories"],
        "raw_rows_printed": False,
        "reviewer_names_printed": False,
    }, indent=2))
    if not report["summary"]["valid"]:
        raise SystemExit("Review packet validation failed; inspect privately.")

if __name__ == "__main__":
    main()
