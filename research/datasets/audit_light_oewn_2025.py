#!/usr/bin/env python3
"""Extract the exact Light senses from the pinned OEWN 2025 mirror.

This is a source-specific research packet. It preserves OEWN synset/sense IDs,
POS, source glosses and examples under CC BY 4.0 attribution. It never edits Boku
production vocabulary or application files.
"""
from __future__ import annotations
import hashlib
import json
import os
from collections import Counter
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
ROOT = "Open-English-WordNet/"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is required")

def as_text_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [value.strip()] if value.strip() else []
    if isinstance(value, dict):
        value = [value]
    result = []
    if isinstance(value, list):
        for item in value:
            if isinstance(item, str):
                text = item.strip()
            elif isinstance(item, dict):
                text = str(item.get("text") or item.get("definition") or item.get("example") or "").strip()
            else:
                text = ""
            if text and text not in result:
                result.append(text)
    return result

api = HfApi(token=TOKEN)
paths = sorted(p for p in api.list_repo_files(repo_id=REPO, repo_type="dataset", revision=REVISION)
               if p.startswith(ROOT) and p.lower().endswith(".json"))
if len(paths) != 73:
    raise RuntimeError(f"Expected 73 pinned OEWN 2025 JSON files, found {len(paths)}")

objects = {}
file_hashes = {}
for path in paths:
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=REVISION, token=TOKEN)
    raw = Path(local).read_bytes()
    objects[Path(path).name] = json.loads(raw.decode("utf-8"))
    file_hashes[Path(path).name] = hashlib.sha256(raw).hexdigest()

entry_shards = {k:v for k,v in objects.items() if k.startswith("entries-")}
synset_shards = {k:v for k,v in objects.items()
                 if k.startswith(("noun.", "verb.", "adj.", "adv."))}
entries = {}
for shard in entry_shards.values():
    for lemma, payload in shard.items():
        if lemma in entries:
            raise RuntimeError(f"Duplicate OEWN entry key: {lemma}")
        entries[lemma] = payload
synsets = {}
for shard in synset_shards.values():
    for synset_id, payload in shard.items():
        if synset_id in synsets:
            raise RuntimeError(f"Duplicate OEWN synset key: {synset_id}")
        synsets[synset_id] = payload

lemma = entries.get("light")
if not isinstance(lemma, dict):
    raise RuntimeError("The pinned OEWN 2025 archive has no exact 'light' entry")

records = []
for pos, entry in lemma.items():
    if not isinstance(entry, dict):
        continue
    for sense in entry.get("sense", []) or []:
        if not isinstance(sense, dict):
            continue
        synset_id = str(sense.get("synset") or "")
        synset = synsets.get(synset_id, {})
        records.append({
            "lemma": "light",
            "pos": str(pos),
            "sense_id": sense.get("id"),
            "synset_id": synset_id,
            "ili": synset.get("ili"),
            "source_glosses": as_text_list(synset.get("definition")),
            "source_examples": as_text_list(synset.get("example") or synset.get("examples")),
            "synset_members": synset.get("members", []),
            "source_attributes": synset.get("attribute", []),
            "source_sense_keys": sense.get("key"),
        })

records.sort(key=lambda x:(x["pos"], str(x["sense_id"])))
pos_counts = Counter(x["pos"] for x in records)
missing_synsets = [x["sense_id"] for x in records if not x["synset_id"] or x["synset_id"] not in synsets]
missing_glosses = [x["sense_id"] for x in records if not x["source_glosses"]]
report = {
    "schema": "boku_light_oewn_2025_sense_audit_v1",
    "source": {
        "name": "Open English WordNet 2025 Edition",
        "repository": REPO,
        "private_mirror_revision": REVISION,
        "upstream_repository": "https://github.com/globalwordnet/english-wordnet",
        "upstream_release_tag": "2025-edition",
        "upstream_commit": "dc343f2683279ecbb13fab4e2fd778d7b162d287",
        "license": "CC BY 4.0, with underlying Princeton WordNet license terms",
        "attribution": "Open English WordNet Community and Princeton WordNet",
        "notice_url": "https://github.com/globalwordnet/english-wordnet/blob/dc343f2683279ecbb13fab4e2fd778d7b162d287/WNDB_License.txt",
        "source_archive_sha256": "7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51",
        "private_json_files_verified": len(file_hashes),
        "private_entry_keys": len(entries),
        "private_synset_keys": len(synsets),
    },
    "lemma": "light",
    "sense_count": len(records),
    "counts_by_pos": dict(sorted(pos_counts.items())),
    "unresolved_synset_references": missing_synsets,
    "senses_without_glosses": missing_glosses,
    "senses": records,
    "comparison_note": "This is the exact pinned 2025 mirror. Do not substitute the current live OEWN page or the 2026 release without a separately versioned comparison.",
    "production_import": False,
    "review_status": "source_extracted_needs_semantic_and_boku_review",
}
out = Path("light-oewn-2025")
out.mkdir(exist_ok=True)
(out / "light-oewn-2025-senses.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
summary = {k:report[k] for k in ("source","lemma","sense_count","counts_by_pos","unresolved_synset_references","senses_without_glosses","production_import","review_status")}
print(json.dumps(summary, indent=2, ensure_ascii=False))

# Run through the isolated Light OEWN audit workflow.

# Light-only job is enabled in dataset-inventory.yml.
