#!/usr/bin/env python3
"""Inspect the pinned private OEWN 2025 JSON mirror without exporting lexical content."""
import json
import os
import zipfile
from collections import Counter
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download

PRIVATE_REPO = "Gwizdo/Boku-Datasets"
PRIVATE_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TARGET = "english-wordnet-2025-json.zip"
DATASET_DIR = "Open-English-WordNet/"

def inspect_json_payload(data, root_shapes, top_keys, nested_keys, value_types):
    root_shapes[type(data).__name__] += 1
    if isinstance(data, dict):
        for key, value in data.items():
            top_keys[str(key)] += 1
            value_types[type(value).__name__] += 1
            if isinstance(value, dict):
                for child in value.keys():
                    nested_keys[str(child)] += 1
                for child_value in value.values():
                    if isinstance(child_value, dict):
                        for grandchild in child_value.keys():
                            nested_keys[str(grandchild)] += 1
                    elif isinstance(child_value, list):
                        for item in child_value[:3]:
                            if isinstance(item, dict):
                                for grandchild in item.keys():
                                    nested_keys[str(grandchild)] += 1
            elif isinstance(value, list):
                for item in value[:3]:
                    if isinstance(item, dict):
                        for child in item.keys():
                            nested_keys[str(child)] += 1

def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is required")
    api = HfApi(token=token)
    files = api.list_repo_files(repo_id=PRIVATE_REPO, repo_type="dataset", revision=PRIVATE_REVISION)
    exact = [name for name in files if name.rsplit("/", 1)[-1] == TARGET]
    json_paths = [name for name in files if name.startswith(DATASET_DIR) and name.lower().endswith(".json")]
    if len(exact) == 1:
        archive_path = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=exact[0],
                                       revision=PRIVATE_REVISION, token=token)
        sources = []
        with zipfile.ZipFile(archive_path) as archive:
            for member in archive.namelist():
                if member.lower().endswith(".json") and not member.endswith("/"):
                    sources.append((member, json.loads(archive.read(member).decode("utf-8"))))
        source_mode = "zip_archive"
    elif json_paths:
        sources = []
        for filename in json_paths:
            local_path = hf_hub_download(repo_id=PRIVATE_REPO, repo_type="dataset", filename=filename,
                                         revision=PRIVATE_REVISION, token=token)
            with open(local_path, "r", encoding="utf-8") as handle:
                sources.append((filename, json.load(handle)))
        source_mode = "individual_json_files"
    else:
        raise RuntimeError("No OEWN JSON archive or JSON shards found in the pinned mirror")

    root_shapes, top_keys, nested_keys, value_types = Counter(), Counter(), Counter(), Counter()
    file_categories = Counter()
    structure_samples = {}
    for filename, data in sources:
        inspect_json_payload(data, root_shapes, top_keys, nested_keys, value_types)
        if filename.rsplit("/", 1)[-1].startswith("entries-") or filename.rsplit("/", 1)[-1] in ("noun.Tops.json", "verb.body.json", "adj.all.json"):
            if isinstance(data, dict) and data:
                first_value = next(iter(data.values()))
                structure_samples[filename.rsplit("/", 1)[-1]] = {
                    "root_value_type": type(first_value).__name__,
                    "root_value_keys": sorted(first_value.keys()) if isinstance(first_value, dict) else [],
                    "nested_value_types": {key: type(value).__name__ for key, value in first_value.items()} if isinstance(first_value, dict) else {},
                    "list_item_keys": {
                        key: sorted(value[0].keys())
                        for key, value in first_value.items()
                        if isinstance(value, list) and value and isinstance(value[0], dict)
                    } if isinstance(first_value, dict) else {},
                    "second_level_shapes": {
                        key: {
                            "type": type(value).__name__,
                            "keys": sorted(value.keys()) if isinstance(value, dict) else [],
                            "value_types": {child: type(item).__name__ for child, item in value.items()} if isinstance(value, dict) else {},
                            "list_item_keys": {
                                child: sorted(item[0].keys())
                                for child, item in value.items()
                                if isinstance(item, list) and item and isinstance(item[0], dict)
                            } if isinstance(value, dict) else {}
                        }
                        for key, value in first_value.items()
                    } if isinstance(first_value, dict) else {}
                }
        basename = filename.rsplit("/", 1)[-1]
        if basename.startswith("entries-"):
            file_categories["lexical_entry_shards"] += 1
        elif basename.startswith("noun.") or basename.startswith("verb.") or basename.startswith("adj.") or basename.startswith("adv."):
            file_categories["synset_or_pos_shards"] += 1
        else:
            file_categories["other_json_files"] += 1

    report = {
        "source": {"repository": PRIVATE_REPO, "revision": PRIVATE_REVISION,
                   "dataset_directory": DATASET_DIR, "archive_name_expected": TARGET},
        "storage": {"mode": source_mode, "exact_archive_match_count": len(exact),
                    "json_file_count": len(sources), "file_categories": dict(file_categories),
                    "json_file_name_examples": [name for name, _ in sources[:12]]},
        "json_root_types": dict(root_shapes),
        "top_level_key_frequency": dict(top_keys.most_common(100)),
        "nested_object_key_frequency": dict(nested_keys.most_common(120)),
        "top_level_value_types": dict(value_types),
        "structural_samples_by_file": structure_samples,
        "privacy_note": "No headwords, definitions, examples, or lexical records are included."
    }
    Path("oewn-audit").mkdir(exist_ok=True)
    Path("oewn-audit/oewn-schema-inspection.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("storage", "json_root_types", "top_level_key_frequency", "nested_object_key_frequency", "top_level_value_types")}, indent=2))

if __name__ == "__main__":
    main()
