#!/usr/bin/env python3
"""Scan a proposed public package for private review identifiers and source-row locators."""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from pathlib import Path

def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


TEXT_EXTENSIONS = {".json", ".jsonl", ".md", ".txt", ".csv", ".tsv", ".yaml", ".yml"}
FORBIDDEN_KEYS = {
    "source_record_locator", "source_record_hash", "row_hash", "pair_hash",
    "reviewer_ref", "evidence_ref", "evidence_refs", "private_huggingface_repository",
    "assertion_content_sha256", "mapping_id", "approval_id", "owner_approval_id", "rights_decision_id",
    "attestation_id", "private_review_locator", "private_decision_id", "decision_id",
    "assertion_id", "dataset_version", "source_snapshot_sha256", "transformation_id",
    "linguistic_decision_sha256", "audience_decision_sha256", "review_group_hash",
    "reason_bucket", "batch_id", "notice_id",
}
PATTERNS = {
    "private_dataset_repository": re.compile(r"(?i)Gwizdo\s*/\s*Boku-Datasets"),
    "row_locator": re.compile(r"(?i)\brow\s*[:#=]\s*\d+\b"),
    "sha256_labelled_digest": re.compile(r"(?i)\bsha256\s*[:=]\s*[0-9a-f]{64}\b"),
    "bare_64_hex_digest": re.compile(r"(?i)\b[0-9a-f]{64}\b"),
}


def inspect_json(value, findings):
    if isinstance(value, dict):
        if str(value.get("package_type", "")).casefold() == "sanitized_public_export_draft":
            scope = value.get("package_scope")
            if isinstance(scope, dict) and any(key in scope for key in ("package_id", "package_version")):
                findings["private_package_scope_identifiers"] += 1
        for key, child in value.items():
            if str(key).casefold() in FORBIDDEN_KEYS:
                findings["forbidden_private_field"] += 1
            inspect_json(child, findings)
    elif isinstance(value, list):
        for child in value:
            inspect_json(child, findings)


def scan_tree(root):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("scan root must be a directory")
    findings = Counter()
    files_scanned = 0
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            findings["symlink_entry"] += 1
            continue
        relative_parts = path.relative_to(root).parts
        if any(part in {".git", "node_modules", "__pycache__"} for part in relative_parts):
            continue
        if not path.is_file():
            continue
        if path.suffix.casefold() not in TEXT_EXTENSIONS:
            findings["unsupported_file_type"] += 1
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            findings["unreadable_text_file"] += 1
            continue
        files_scanned += 1
        if path.suffix.casefold() in {".json", ".jsonl"}:
            if path.suffix.casefold() == ".json":
                try:
                    inspect_json(strict_json_loads(text), findings)
                except (json.JSONDecodeError, ValueError):
                    findings["invalid_json"] += 1
            else:
                for line in text.splitlines():
                    if not line.strip():
                        continue
                    try:
                        inspect_json(strict_json_loads(line), findings)
                    except (json.JSONDecodeError, ValueError):
                        findings["invalid_jsonl_line"] += 1
        for category, pattern in PATTERNS.items():
            matches = len(pattern.findall(text))
            if matches:
                findings[category] += matches
    return {
        "files_scanned": files_scanned,
        "finding_count": sum(findings.values()),
        "finding_categories": dict(sorted(findings.items())),
        "public_package_privacy_pass": not findings,
        "file_paths_exported": False,
        "matched_values_exported": False,
        "private_identifiers_exported": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Directory containing the proposed public package")
    args = parser.parse_args()
    try:
        summary = scan_tree(args.root)
        print(json.dumps(summary, indent=2))
        return 1 if summary["finding_count"] else 0
    except (OSError, ValueError) as exc:
        parser.error(f"privacy scan failed: {type(exc).__name__}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
