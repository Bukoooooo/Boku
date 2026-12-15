#!/usr/bin/env python3
"""Inspect Linguabase semantic-source documentation without exporting lexical data."""
from __future__ import annotations
import hashlib, json, os, re
from datetime import datetime, timezone
from pathlib import Path
from huggingface_hub import hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
revision = REVISION
DOCS = [
    "Linguabase/antonyms/README.md",
    "Linguabase/associations/README.md",
    "Linguabase/sense_associations/README.md",
    "Linguabase/senses/README.md",
    "Linguabase/topics/README.md",
    "Linguabase/category_antonyms/README.md",
    "Linguabase/opposite_pairs/README.md",
    "Linguabase/categories/README.md",
    "Linguabase/scores_labels/README.md",
    "Linguabase/vocabulary/README.md",
    "Linguabase/word_families/README.md",
    "Linguabase/definitions/README.md",
]
SKIP = {"example", "examples", "load"}
def inspect(path):
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=revision, token=TOKEN)
    raw = Path(local).read_bytes()
    text = raw.decode("utf-8", errors="replace")
    sections, current, buf = [], None, []
    in_fence = False
    def flush():
        if current and current.casefold() not in SKIP:
            body = "\n".join(buf).strip()
            if body:
                sections.append({"heading": current, "text_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(), "character_count": len(body)})
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^#{1,4}\s+(.+?)\s*$", line)
        if match:
            flush()
            current = match.group(1).strip()
            buf = []
        elif current:
            buf.append(line)
    flush()
    return {"path": path, "sha256": hashlib.sha256(raw).hexdigest(),
            "sections": sections}

docs = [inspect(path) for path in DOCS]
report = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "repository": REPO, "source_revision": revision,
    "scope": "README section headings and content fingerprints only; no documentation text, lexical records or examples exported",
    "documents": docs
}
out = Path("linguabase-doc-audit")
out.mkdir(exist_ok=True)
(out / "linguabase-semantic-docs.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
lines = ["# Linguabase semantic-source documentation audit", "",
         f"- Source revision: {revision}",
         "- Scope: README headings and content fingerprints only; no documentation text or lexical records exported.", ""]
for doc in docs:
    lines += [f"## {doc['path']}", f"- README SHA-256: {doc['sha256']}", ""]
    for section in doc["sections"]:
        lines += [f"### {section['heading']}", f"- Section characters: {section['character_count']:,}", f"- Section SHA-256: {section['text_sha256']}", ""]
(out / "linguabase-semantic-docs.md").write_text("\n".join(lines), encoding="utf-8")
print(json.dumps({"source_revision": revision, "documents_inspected": len(docs),
                  "sections": {d["path"]: [s["heading"] for s in d["sections"]] for d in docs},
                  "raw_records_exported": False}, indent=2))
