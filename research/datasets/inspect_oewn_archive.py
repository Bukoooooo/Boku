#!/usr/bin/env python3
"""Inspect the pinned private OEWN 2025 JSON archive without exporting lexical content."""
import json
import os
import zipfile
from collections import Counter
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download

PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TARGET = "english-wordnet-2025-json.zip"

def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is required")
    api = HfApi(token=token)
    files = api.list_repo_files(repo_id=PRIVATE_REPO, repo_type="dataset", revision=PRIVATE_REVISION)
    matches = [name for name in files if name.rsplit("/", 1)[-1] == TARGET]
    related_files = [name for name in files if "wordnet" in name.lower() or "oewn" in name.lower()]
    if len(matches) != 1:
        diagnostic = {
            "source": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION},
            "expected_archive": TARGET,
            "exact_match_count": len(matches),
            "related_file_paths": related_files,
            "all_repo_file_count": len(files),
            "note": "Only dataset file paths are listed; no lexical records or definitions."
        }
        Path("oewn-audit").mkdir(exist_ok=True)
        Path("oewn-audit/oewn-schema-inspection.json").write_text(
            json.dumps(diagnostic, indent=2), encoding="utf-8")
        print(json.dumps(diagnostic, indent=2))
        raise RuntimeError(f"Expected exactly one {TARGET}; found {len(matches)}. Related file paths recorded in artifact.")
    archive_path = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=matches[0],
                                   revision=PRIVATE_REVISION, token=token)
    member_names = []
    json_members = 0
    root_shapes = Counter()
    object_keys = Counter()
    list_object_keys = Counter()
    sample_types = Counter()
    sample_top_keys = set()
    with zipfile.ZipFile(archive_path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            member_names.append(info.filename)
            if not info.filename.lower().endswith(".json"):
                continue
            json_members += 1
            try:
                data = json.loads(archive.read(info).decode("utf-8"))
            except Exception as exc:
                raise RuntimeError(f"Cannot parse JSON member {info.filename}") from exc
            root_shapes[type(data).__name__] += 1
            if isinstance(data, dict):
                sample_top_keys.update(str(k) for k in data.keys())
                for key, value in data.items():
                    object_keys[str(key)] += 1
                    sample_types[type(value).__name__] += 1
                    if isinstance(value, dict):
                        for child in value.keys():
                            list_object_keys[str(child)] += 1
                    elif isinstance(value, list):
                        for item in value[:3]:
                            if isinstance(item, dict):
                                for child in item.keys():
                                    list_object_keys[str(child)] += 1
    report = {
        "source": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION,
                   "archive_path_in_mirror": matches[0], "archive_name": TARGET},
        "archive": {"member_count": len(member_names), "json_member_count": json_members,
                    "member_name_examples": member_names[:20]},
        "json_root_types": dict(root_shapes),
        "top_level_key_frequency": dict(object_keys.most_common(80)),
        "nested_object_key_frequency": dict(list_object_keys.most_common(100)),
        "top_level_value_types": dict(sample_types),
        "observed_top_level_keys": sorted(sample_top_keys),
        "privacy_note": "No headwords, definitions, examples, or lexical records are included."
    }
    Path("oewn-audit").mkdir(exist_ok=True)
    Path("oewn-audit/oewn-schema-inspection.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"archive_path": matches[0], "member_count": len(member_names),
                      "json_member_count": json_members, "root_types": dict(root_shapes),
                      "top_level_keys": sorted(sample_top_keys)}, indent=2))

if __name__ == "__main__":
    main()
