#!/usr/bin/env python3
"""Extract only the Light headword entry blocks from the three Webster PDFs.

The output contains the Light entry text only, never whole-book text. The source
books are old editions with public-domain evidence recorded in the Boku research
source review. This remains a research packet; no production vocabulary is edited.
"""
from __future__ import annotations
import hashlib
import json
import os
import re
from pathlib import Path
import fitz
from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
REVISION = "c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is required")

PDFS = {
    "websters_complete_1886": {
        "path": "Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf",
        "title": "Webster's Complete Dictionary of the English Language",
        "edition": "1886",
        "publisher": "George Bell & Sons, London",
    },
    "websters_international_1907": {
        "path": "Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf",
        "title": "Webster's International Dictionary of the English Language, Volume I",
        "edition": "1907",
        "publisher": "George Bell & Sons, London",
    },
    "websters_reliable_1911": {
        "path": "Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf",
        "title": "Webster's Reliable Dictionary for Home, School and Office",
        "edition": "1911",
        "publisher": "Saalfield Publishing Company, Akron, Ohio",
    },
}

def line_is_bold(spans):
    first = next((s for s in spans if str(s.get("text", "")).strip()), {})
    return bool(int(first.get("flags", 0)) & 16) or "bold" in str(first.get("font", "")).lower()

def token_at_start(text):
    m = re.match(r"^\s*([A-Za-z][A-Za-z'’-]*)", text or "")
    return m.group(1).casefold() if m else ""

def extract_light(pdf_path):
    doc = fitz.open(pdf_path)
    found = []
    page_text_count = 0
    for page_index in range(len(doc)):
        page = doc.load_page(page_index)
        page_text = page.get_text("text")
        if page_text.strip():
            page_text_count += 1
        if not re.search(r"\\blight\\b", page_text, re.I):
            continue
        data = page.get_text("dict", sort=True)
        columns = {0: [], 1: []}
        midpoint = page.rect.width / 2
        for block in data.get("blocks", []):
            if "lines" not in block:
                continue
            for line in block.get("lines", []):
                spans = line.get("spans", [])
                text = re.sub(r"\s+", " ", "".join(s.get("text", "") for s in spans)).strip()
                if not text:
                    continue
                bbox = line.get("bbox", block.get("bbox", [0,0,0,0]))
                col = 0 if (bbox[0] + bbox[2]) / 2 < midpoint else 1
                columns[col].append({
                    "text": text,
                    "bold": line_is_bold(spans),
                    "y": float(bbox[1]),
                    "x": float(bbox[0]),
                    "font": str(next((s.get("font","") for s in spans if str(s.get("text","")).strip()), "")),
                    "size": float(next((s.get("size",0) for s in spans if str(s.get("text","")).strip()), 0)),
                })
        for col, lines in columns.items():
            lines.sort(key=lambda x:(x["y"],x["x"]))
            starts = [i for i,x in enumerate(lines)
                      if x["bold"] and token_at_start(x["text"]) == "light"]
            if not starts:
                starts = [i for i,x in enumerate(lines) if token_at_start(x["text"]) == "light"]
            for start in starts:
                excerpt = []
                for item in lines[start:]:
                    token = token_at_start(item["text"])
                    if excerpt and item["bold"] and token and token != "light":
                        break
                    excerpt.append(item)
                text = "\n".join(x["text"] for x in excerpt).strip()
                if text:
                    found.append({
                        "page": page_index + 1,
                        "column": "left" if col == 0 else "right",
                        "start_line": lines[start]["text"],
                        "line_count": len(excerpt),
                        "bold_line_count": sum(x["bold"] for x in excerpt),
                        "text": text,
                    })
    page_count = len(doc)
    doc.close()
    # De-duplicate exact page/column/text matches caused by repeated text blocks.
    unique = {}
    for item in found:
        unique[(item["page"], item["column"], item["text"])] = item
    return {
        "page_count": page_count,
        "pages_with_extractable_text": page_text_count,
        "light_entry_blocks": sorted(unique.values(), key=lambda x:(x["page"],x["column"])),
    }

api = HfApi(token=TOKEN)
repo_files = set(api.list_repo_files(repo_id=REPO, repo_type="dataset", revision=REVISION))
results = {}
for key, meta in PDFS.items():
    path = meta["path"]
    if path not in repo_files:
        raise RuntimeError(f"Expected PDF missing from pinned HF revision: {path}")
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=REVISION, token=TOKEN)
    raw = Path(local).read_bytes()
    extracted = extract_light(local)
    results[key] = {
        **meta,
        "source_path": path,
        "sha256": hashlib.sha256(raw).hexdigest(),
        **extracted,
        "candidate_block_count": len(extracted["light_entry_blocks"]),
        "source_rights_note": "Historical edition; see the Boku source review for public-domain evidence and source-specific citations.",
    }

report = {
    "schema": "boku_webster_light_entry_extraction_v1",
    "repository": REPO,
    "private_mirror_revision": REVISION,
    "source_rights": {
        "complete": "Wikimedia Commons marks the 1886 work public domain in the United States and source country.",
        "international": "Wikimedia Commons marks the 1907 work public domain in the United States and source country.",
        "reliable": "Library of Congress states the 1911 book is public domain and free to use and reuse.",
    },
    "dictionaries": results,
    "limitations": [
        "Bold-headword and column grouping are layout heuristics; a human must verify every extracted boundary.",
        "Compound headwords beginning with Light may be included when they are bold subentries before the next bold non-Light headword.",
        "No automatic import or production file changes are performed.",
    ],
    "production_import": False,
}
out = Path("light-webster-entries")
out.mkdir(exist_ok=True)
(out / "light-webster-entries.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(json.dumps({
    "revision": REVISION,
    "dictionaries": {
        key: {
            "pages": value["page_count"],
            "pages_with_text": value["pages_with_extractable_text"],
            "candidate_block_count": value["candidate_block_count"],
            "candidate_pages": sorted({x["page"] for x in value["light_entry_blocks"]}),
            "sha256": value["sha256"],
        }
        for key, value in results.items()
    },
    "report": "light-webster-entries/light-webster-entries.json",
}, indent=2))

# Triggered through the isolated Webster Light audit workflow.
