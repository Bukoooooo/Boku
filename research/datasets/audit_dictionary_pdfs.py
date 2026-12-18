#!/usr/bin/env python3
"""Metadata-only inventory of dictionary PDFs in the private Boku Hugging Face mirror."""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download
from pypdf import PdfReader

REPO = "Gwizdo/Boku-Datasets"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")

OUT = Path("dictionary-pdf-audit")
OUT.mkdir(parents=True, exist_ok=True)
api = HfApi(token=TOKEN)
info = api.dataset_info(REPO, revision="main", files_metadata=True)
revision = info.sha
tree = list(api.list_repo_tree(
    repo_id=REPO, repo_type="dataset", revision=revision,
    recursive=True, expand=True
))
files = []
for item in tree:
    path = getattr(item, "path", "")
    if path and not path.endswith("/") and getattr(item, "type", "file") != "directory":
        files.append({
            "path": path,
            "size_bytes": getattr(item, "size", None),
            "type": getattr(item, "type", None),
        })
files.sort(key=lambda x: x["path"].lower())
pdfs = [x for x in files if x["path"].lower().endswith(".pdf")]

doc_names = re.compile(r"(^|/)(readme|license|licence|copying|copyright|citation|about)(\\.[^/]*)?$", re.I)
docs = [x for x in files if doc_names.search(x["path"])]
doc_evidence = []
for item in docs:
    try:
        local = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=item["path"],
            revision=revision, token=TOKEN
        )
        raw = Path(local).read_text(encoding="utf-8", errors="replace")
        matches = [
            line.strip()[:500] for line in raw.splitlines()
            if re.search(r"licen[cs]e|copyright|public domain|all rights reserved|creative commons|permission|publisher|edition|author|editor|isbn", line, re.I)
        ][:80]
        if matches:
            doc_evidence.append({"path": item["path"], "matching_lines": matches})
    except Exception as exc:
        doc_evidence.append({"path": item["path"], "read_error": type(exc).__name__})

def pdf_date(value):
    if not value:
        return None
    value = str(value)
    m = re.match(r"D:(\\d{4})(\\d{2})?(\\d{2})?", value)
    if not m:
        return value
    return "-".join(x for x in m.groups() if x) if any(m.groups()) else value

results = []
for item in pdfs:
    record = {"path": item["path"], "filename": Path(item["path"]).name,
              "size_bytes": item["size_bytes"]}
    try:
        local = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=item["path"],
            revision=revision, token=TOKEN
        )
        reader = PdfReader(local, strict=False)
        metadata = reader.metadata or {}
        page_stats = []
        for index, page in enumerate(reader.pages):
            try:
                extracted = page.extract_text() or ""
            except Exception:
                extracted = ""
            text_chars = len(re.sub(r"\\s+", "", extracted))
            try:
                image_count = len(page.images)
            except Exception:
                image_count = None
            page_stats.append({
                "page": index + 1,
                "extractable_text_characters": text_chars,
                "embedded_image_count": image_count,
                "has_text_layer": text_chars > 20,
            })
        text_pages = sum(x["has_text_layer"] for x in page_stats)
        empty_pages = len(page_stats) - text_pages
        producer = str(metadata.get("/Producer") or "")
        creator = str(metadata.get("/Creator") or "")
        ocr_hint = bool(re.search(r"ocr|tesseract|abbyy|finereader|omnipage|readiris", producer + " " + creator, re.I))
        if text_pages == len(page_stats) and page_stats:
            text_status = "text_layer_on_all_pages"
        elif text_pages == 0:
            text_status = "no_extractable_text_scanned_or_image_only"
        else:
            text_status = "mixed_text_and_image_or_scanned_pages"
        record.update({
            "status": "inspected",
            "page_count": len(reader.pages),
            "pdf_title": str(metadata.get("/Title") or "").strip() or None,
            "pdf_author": str(metadata.get("/Author") or "").strip() or None,
            "pdf_subject": str(metadata.get("/Subject") or "").strip() or None,
            "pdf_creator": creator or None,
            "pdf_producer": producer or None,
            "creation_date": pdf_date(metadata.get("/CreationDate")),
            "modification_date": pdf_date(metadata.get("/ModDate")),
            "text_layer_status": text_status,
            "pages_with_extractable_text": text_pages,
            "pages_without_extractable_text": empty_pages,
            "ocr_software_metadata_hint": ocr_hint,
            "ocr_status_note": "OCR software metadata is only a clue; text-layer presence alone cannot prove whether text originated from OCR.",
            "page_details": page_stats,
        })
    except Exception as exc:
        record.update({"status": "inspection_error", "error_type": type(exc).__name__, "error": str(exc)[:500]})
    results.append(record)

report = {
    "report_schema": "boku_dictionary_pdf_inventory_v1",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "huggingface_repository": REPO,
    "resolved_branch": "main",
    "resolved_revision": revision,
    "total_repository_files": len(files),
    "pdf_count": len(pdfs),
    "pdfs": results,
    "potential_licensing_and_metadata_documents": doc_evidence,
    "limitations": [
        "PDF metadata is publisher-supplied and may be missing or inaccurate.",
        "Text-layer detection does not establish whether text is manually embedded or OCR-generated.",
        "No dictionary definitions or page text are exported by this metadata-only inventory.",
        "A downloadable PDF is not evidence that its contents may be republished.",
        "Licensing evidence must be reviewed per dictionary and edition, including publisher and jurisdictional terms."
    ],
}
(OUT / "dictionary-pdf-inventory.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8"
)
print(json.dumps({
    "repository": REPO,
    "revision": revision,
    "repository_files": len(files),
    "pdf_count": len(pdfs),
    "pdfs_inspected": sum(x.get("status") == "inspected" for x in results),
    "inspection_errors": sum(x.get("status") != "inspected" for x in results),
    "report": str(OUT / "dictionary-pdf-inventory.json"),
}, indent=2))
