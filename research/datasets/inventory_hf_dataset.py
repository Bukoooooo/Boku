#!/usr/bin/env python3
"""Inventory the private Boku linguistic dataset repository without downloading its files."""
from __future__ import annotations

import csv
import json
import os
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import HfApi

REPO_ID = "Gwizdo/Boku-Datasets"
OUT = Path("dataset-audit")
OUT.mkdir(exist_ok=True)

token = os.environ.get("HF_TOKEN")
if not token:
    raise SystemExit("HF_TOKEN is not configured.")

api = HfApi(token=token)
entries = list(api.list_repo_tree(
    repo_id=REPO_ID,
    repo_type="dataset",
    recursive=True,
    expand=True,
))

files = []
for item in entries:
    path = getattr(item, "path", "")
    if not path or path.endswith("/"):
        continue
    size = getattr(item, "size", None)
    lfs = getattr(item, "lfs", None)
    files.append({
        "path": path,
        "size_bytes": size,
        "extension": Path(path).suffix.lower() or "[no extension]",
        "top_level_folder": path.split("/", 1)[0] if "/" in path else "[root]",
        "is_metadata_or_license": Path(path).name.lower() in {
            "readme", "readme.md", "license", "license.txt", "copying",
            "citation.cff", "dataset_card.md"
        },
        "lfs": str(lfs) if lfs else None,
    })

files.sort(key=lambda x: x["path"].lower())
by_folder = defaultdict(list)
for item in files:
    by_folder[item["top_level_folder"]].append(item)

folder_summary = []
for folder, items in sorted(by_folder.items()):
    sizes = [x["size_bytes"] for x in items if isinstance(x["size_bytes"], (int, float))]
    folder_summary.append({
        "folder": folder,
        "file_count": len(items),
        "known_size_bytes": sum(sizes),
        "files_with_unknown_size": sum(x["size_bytes"] is None for x in items),
        "extensions": dict(sorted(Counter(x["extension"] for x in items).items())),
        "documentation_files": [x["path"] for x in items if x["is_metadata_or_license"]],
    })

total_known = sum(x["size_bytes"] for x in files if isinstance(x["size_bytes"], (int, float)))
report = {
    "repository": REPO_ID,
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "file_count": len(files),
    "known_total_size_bytes": total_known,
    "folders": folder_summary,
    "files": files,
}

(OUT / "inventory.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

with (OUT / "inventory.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["path", "size_bytes", "extension", "top_level_folder", "is_metadata_or_license", "lfs"])
    writer.writeheader()
    writer.writerows(files)

lines = [
    "# Boku linguistic dataset inventory",
    "",
    f"- Repository: `{REPO_ID}` (private; contents not copied into Boku)",
    f"- Generated: {report['generated_at_utc']}",
    f"- Files indexed: {len(files):,}",
    f"- Known total size: {total_known / (1024 ** 3):.3f} GiB",
    "",
    "## Dataset folders",
    "",
    "| Folder | Files | Known size (GiB) | Documentation files |",
    "|---|---:|---:|---|",
]
for item in folder_summary:
    docs = ", ".join(f"`{Path(p).name}`" for p in item["documentation_files"]) or "Not found at indexed paths"
    lines.append(f"| `{item['folder']}` | {item['file_count']:,} | {item['known_size_bytes'] / (1024 ** 3):.3f} | {docs} |")
lines += [
    "",
    "## Important handling rules",
    "",
    "- This job lists repository metadata only. It does not download dataset payloads.",
    "- Raw datasets remain in the private Hugging Face repository.",
    "- No source data is published to the Boku website or copied into the public Boku repository.",
    "- Dataset licences and attribution must be reviewed before any derived data is redistributed.",
    "- Derivational families, inflectional forms, segmentation, semantic relations, and historical etymology must remain distinct.",
    "- Ambiguous or conflicting analyses must be flagged for review rather than silently accepted.",
    "",
]
(OUT / "inventory.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Indexed {len(files):,} files across {len(folder_summary)} top-level folders.")
print(f"Known total size: {total_known / (1024 ** 3):.3f} GiB.")
print("Reports written to dataset-audit/.")
