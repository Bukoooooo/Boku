#!/usr/bin/env python3
"""Assess PDF text/layout extraction and small OCR samples without exporting dictionary text."""
from __future__ import annotations
import hashlib, json, os, re, shutil, subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download
from pypdf import PdfReader

REPO = "Gwizdo/Boku-Datasets"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
OUT = Path("dictionary-pdf-extraction-probe")
OUT.mkdir(parents=True, exist_ok=True)
api = HfApi(token=TOKEN)
info = api.dataset_info(REPO, revision="main", files_metadata=True)
revision = info.sha
tree = list(api.list_repo_tree(repo_id=REPO, repo_type="dataset", revision=revision, recursive=True, expand=True))
pdfs = sorted([x.path for x in tree if getattr(x, "path", "").lower().endswith(".pdf")])
if not pdfs:
    raise SystemExit("No PDFs found.")

def sample_indices(total):
    if total <= 0: return []
    wanted = {0, min(1, total-1), min(4, total-1), total//4, total//2, (3*total)//4, total-1}
    return sorted(wanted)

def metric_for_text(text):
    lines = [re.sub(r"\s+", " ", x).strip() for x in (text or "").splitlines()]
    lines = [x for x in lines if x]
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", text or "")
    return {
        "characters": len(text or ""),
        "nonspace_characters": len(re.sub(r"\s+", "", text or "")),
        "line_count": len(lines),
        "word_count": len(words),
        "short_line_count": sum(1 for x in lines if len(x) <= 45),
        "long_line_count": sum(1 for x in lines if len(x) >= 120),
        "capitalized_short_line_count": sum(1 for x in lines if len(x) <= 45 and re.match(r"^[A-Z][A-Za-z'’-]+", x)),
        "pos_abbreviation_hits": len(re.findall(r"\b(n|v|adj|adv|prep|pron|conj|interj)\.", text or "", re.I)),
        "ipa_symbol_hits": len(re.findall(r"[ˈˌəɪʊɔæɑɛɜθðʃʒŋ]", text or "")),
        "etymology_label_hits": len(re.findall(r"\b(etymology|origin|from the|<.*?>)\b", text or "", re.I)),
    }

if not shutil.which("tesseract"):
    raise SystemExit("Tesseract is not installed; OCR probe cannot run.")
try:
    import fitz
except Exception as e:
    raise SystemExit("PyMuPDF is required for OCR page rendering.") from e

records = []
seen_hashes = {}
for path in pdfs:
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path, revision=revision, token=TOKEN)
    digest = hashlib.sha256(Path(local).read_bytes()).hexdigest()
    reader = PdfReader(local, strict=False)
    page_metrics = []
    for i, page in enumerate(reader.pages):
        try: txt = page.extract_text() or ""
        except Exception: txt = ""
        page_metrics.append(metric_for_text(txt))
    nonempty = [i for i,m in enumerate(page_metrics) if m["nonspace_characters"] > 20]
    empty = [i for i,m in enumerate(page_metrics) if m["nonspace_characters"] <= 20]
    selected = sorted(set(sample_indices(len(reader.pages)) + ([empty[len(empty)//2]] if empty else []) + ([nonempty[len(nonempty)//2]] if nonempty else [])))
    doc = fitz.open(local)
    ocr_samples = []
    for idx in selected[:9]:
        page = doc.load_page(idx)
        pix = page.get_pixmap(matrix=fitz.Matrix(2,2), alpha=False)
        png = OUT / f"sample-{len(records)}-{idx+1}.png"
        pix.save(png)
        try:
            proc = subprocess.run(["tesseract", str(png), "stdout", "-l", "eng", "tsv"], capture_output=True, text=True, timeout=90, check=False)
            rows = proc.stdout.splitlines()
            confidences, ocr_words = [], 0
            if len(rows) > 1:
                for row in rows[1:]:
                    cols = row.split("\t")
                    if len(cols) >= 12 and cols[11].strip():
                        ocr_words += 1
                        try:
                            c = float(cols[10])
                            if c >= 0: confidences.append(c)
                        except ValueError: pass
            ocr_samples.append({
                "page": idx+1,
                "source_text_nonspace_characters": page_metrics[idx]["nonspace_characters"],
                "ocr_word_count": ocr_words,
                "mean_word_confidence": round(sum(confidences)/len(confidences), 1) if confidences else None,
                "tesseract_exit_code": proc.returncode,
            })
        except Exception as e:
            ocr_samples.append({"page": idx+1, "error_type": type(e).__name__})
        finally:
            try: png.unlink()
            except FileNotFoundError: pass
    doc.close()
    aggregate = {}
    for key in page_metrics[0].keys() if page_metrics else []:
        vals = [m[key] for m in page_metrics]
        aggregate[key] = {
            "total": sum(vals),
            "median_per_page": sorted(vals)[len(vals)//2] if vals else 0,
            "pages_with_signal": sum(v > 0 for v in vals),
        }
    duplicate_of = seen_hashes.get(digest)
    seen_hashes.setdefault(digest, path)
    records.append({
        "path": path,
        "sha256": digest,
        "duplicate_of": duplicate_of,
        "page_count": len(reader.pages),
        "pages_with_extractable_text": len(nonempty),
        "pages_without_extractable_text": len(empty),
        "text_metrics": aggregate,
        "ocr_probe_pages": ocr_samples,
        "entry_structure_assessment": "Automated line metrics are diagnostic only; no headword/definition records were emitted or approved.",
    })

report = {
    "schema": "boku_dictionary_pdf_extraction_probe_v1",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "repository": REPO,
    "revision": revision,
    "pdf_count": len(pdfs),
    "unique_pdf_count": len(seen_hashes),
    "records": records,
    "privacy_and_copyright": [
        "Dictionary page text and OCR text are processed transiently and are not written to artifacts.",
        "The report contains only file metadata and aggregate extraction metrics.",
        "OCR samples do not establish permission to reproduce or publish source content.",
        "Automated structural metrics are not validated dictionary-entry extraction."
    ]
}
(OUT / "extraction-probe-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"revision": revision, "pdf_count": len(pdfs), "unique_pdf_count": len(seen_hashes), "report": str(OUT / "extraction-probe-report.json")}, indent=2))
