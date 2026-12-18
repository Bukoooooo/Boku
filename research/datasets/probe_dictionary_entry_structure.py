#!/usr/bin/env python3
"""Measure dictionary headword-entry structure and typography against a stratified Boku sample.

Dictionary text is processed in memory only. The artifact contains Boku headwords,
page references, and aggregate structural counts, never source definitions or OCR text.
"""
from __future__ import annotations

import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import HfApi, hf_hub_download
import fitz

REPO = "Gwizdo/Boku-Datasets"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")

PDFS = {
    "websters_complete": "Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf",
    "websters_international": "Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf",
}
OUT = Path("dictionary-entry-structure")
OUT.mkdir(parents=True, exist_ok=True)

def load_sample():
    rows = json.loads(Path("vocabulary.json").read_text(encoding="utf-8"))
    buckets = defaultdict(list)
    for row in rows:
        if not isinstance(row, list) or len(row) < 2:
            continue
        word = str(row[0]).strip().lower()
        if re.fullmatch(r"[a-z][a-z'’-]*", word):
            buckets[str(row[1])].append(word)
    selected = []
    # 100 evenly spaced entries from each of the five existing Boku rank buckets.
    for rank in sorted(buckets, key=lambda x: int(x) if x.isdigit() else 999):
        values = sorted(set(buckets[rank]))
        take = min(100, len(values))
        if take == len(values):
            chosen = values
        else:
            indices = sorted({round(i * (len(values) - 1) / (take - 1)) for i in range(take)})
            chosen = [values[i] for i in indices]
        selected.extend(chosen)
    selected = sorted(set(selected))
    if "light" not in selected:
        selected.append("light")
    return selected, rows

def normalise_line(s):
    return re.sub(r"\s+", " ", s or "").strip()

def inspect_pdf(path, words):
    doc = fitz.open(path)
    word_stats = {
        w: {"line_start_candidates": 0, "bold_headword_candidates": 0,
            "pages": set(), "pos_label_hits": 0, "numbered_sense_marker_hits": 0,
            "etymology_marker_hits": 0}
        for w in words
    }
    total_pages = len(doc)
    pages_with_text = 0
    total_lines = 0
    bold_lines = 0
    body_font_sizes = Counter()
    body_fonts = Counter()
    candidate_font_sizes = Counter()
    candidate_fonts = Counter()
    candidate_x_bins = Counter()
    candidate_span_counts = Counter()
    for page_index in range(total_pages):
        page = doc.load_page(page_index)
        data = page.get_text("dict", sort=True)
        lines = []
        for block in data.get("blocks", []):
            for line in block.get("lines", []):
                spans = line.get("spans", [])
                text = normalise_line("".join(x.get("text", "") for x in spans))
                if text:
                    first = next((x for x in spans if x.get("text", "").strip()), {})
                    is_bold = bool(int(first.get("flags", 0)) & 16) or "bold" in str(first.get("font", "")).lower()
                    size = round(float(first.get("size", 0)), 1)
                    font = str(first.get("font", "unknown"))
                    x0 = round(float(first.get("bbox", [0])[0]) / 20) * 20
                    body_font_sizes[str(size)] += 1
                    body_fonts[font] += 1
                    lines.append((text, is_bold, size, font, x0, len(spans)))
                    total_lines += 1
                    bold_lines += int(is_bold)
        if lines:
            pages_with_text += 1
        texts = [x[0] for x in lines]
        for i, (line, is_bold, size, font, x0, span_count) in enumerate(lines):
            # Inspect only the first token, avoiding a full 500-word regex scan per line.
            first_token = re.match(r"^([A-Za-z][A-Za-z'’-]*)", line)
            if not first_token:
                continue
            word = first_token.group(1).lower()
            if word not in word_stats:
                continue
            st = word_stats[word]
            st["line_start_candidates"] += 1
            st["pages"].add(page_index + 1)
            st["bold_headword_candidates"] += int(is_bold)
            candidate_font_sizes[str(size)] += 1
            candidate_fonts[font] += 1
            candidate_x_bins[str(x0)] += 1
            candidate_span_counts[str(span_count)] += 1
            st.setdefault("font_sizes", Counter())[str(size)] += 1
            st.setdefault("fonts", Counter())[font] += 1
            st.setdefault("x_bins", Counter())[str(x0)] += 1
            context = " ".join(texts[i:min(i + 12, len(texts))])
            st["pos_label_hits"] += len(re.findall(
                r"\b(?:n|v|adj|adv|prep|pron|conj|interj|vt|vi)\.", context, re.I
            ))
            st["numbered_sense_marker_hits"] += len(re.findall(
                r"(?:^|\s)(?:\(?\d{1,2}[.)]|[ivx]{1,5}[.)])\s", context, re.I
            ))
            st["etymology_marker_hits"] += len(re.findall(
                r"\b(?:etymology|origin|from the|<latin>|<greek>)\b", context, re.I
            ))
    doc.close()
    result = {}
    for word, st in word_stats.items():
        result[word] = {
            **{k: v for k, v in st.items() if k != "pages"},
            "pages": sorted(st["pages"])[:20],
            "page_count": len(st["pages"]),
            "candidate_font_sizes": dict(st.get("font_sizes", {})),
            "candidate_fonts": dict(st.get("fonts", {})),
            "candidate_x_bins": dict(st.get("x_bins", {})),
        }
    matched = [v for v in result.values() if v["line_start_candidates"]]
    bold = [v for v in result.values() if v["bold_headword_candidates"]]
    return {
        "page_count": total_pages,
        "pages_with_extractable_layout_text": pages_with_text,
        "extracted_line_count": total_lines,
        "bold_line_count": bold_lines,
        "sample_word_count": len(words),
        "words_with_entry_line_candidates": len(matched),
        "words_with_bold_entry_line_candidates": len(bold),
        "total_entry_line_candidates": sum(x["line_start_candidates"] for x in result.values()),
        "total_bold_headword_candidates": sum(x["bold_headword_candidates"] for x in result.values()),
        "body_font_size_distribution": dict(body_font_sizes.most_common(20)),
        "candidate_font_size_distribution": dict(candidate_font_sizes.most_common(20)),
        "candidate_font_distribution": dict(candidate_fonts.most_common(20)),
        "candidate_x_position_bins": dict(candidate_x_bins.most_common(20)),
        "candidate_line_span_count_distribution": dict(candidate_span_counts.most_common(10)),
        "words_with_pos_labels_near_candidate": sum(x["pos_label_hits"] > 0 for x in result.values()),
        "words_with_numbered_sense_markers_near_candidate": sum(x["numbered_sense_marker_hits"] > 0 for x in result.values()),
        "words_with_etymology_markers_near_candidate": sum(x["etymology_marker_hits"] > 0 for x in result.values()),
        "per_word": result,
    }

api = HfApi(token=TOKEN)
info = api.dataset_info(REPO, revision="main")
revision = info.sha
words, rows = load_sample()
results = {}
for key, filename in PDFS.items():
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=filename,
                            revision=revision, token=TOKEN)
    results[key] = {
        "source_path": filename,
        "sha256": __import__("hashlib").sha256(Path(local).read_bytes()).hexdigest(),
        **inspect_pdf(local, words),
    }

report = {
    "schema": "boku_dictionary_entry_structure_probe_v2_typography",
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "repository": REPO,
    "revision": revision,
    "boku_vocabulary_entries": len(rows),
    "boku_unique_headwords": len({str(x[0]).lower() for x in rows if isinstance(x, list) and x}),
    "sample_method": "100 evenly spaced alphabetic headwords from each of the five Boku second-field buckets, plus Light if absent; deterministic",
    "added_measurements": "Aggregate font sizes, font families, x-position bins, and span counts for candidate lines versus all lines; no source text is retained.",
    "sample_word_count": len(words),
    "sample_headwords": words,
    "dictionaries": results,
    "limitations": [
        "A line beginning with a Boku headword is only an entry-line candidate, not a validated dictionary entry.",
        "Bold styling, POS labels, numbered-sense markers, and typography are structural signals and require manual validation.",
        "The first probe found no bold spans; v2 records typography distributions to determine whether another layout signal distinguishes headwords.",
        "No dictionary page text, definitions, examples, or OCR text are stored in the report.",
        "This probe does not determine republication rights or approve any source content for import."
    ]
}
(OUT / "entry-structure-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "revision": revision,
    "sample_word_count": len(words),
    "dictionaries": {
        k: {name: value for name, value in v.items() if name != "per_word"}
        for k, v in results.items()
    },
    "report": str(OUT / "entry-structure-report.json")
}, indent=2))

# Triggered after the workflow registered this probe path.

# Run this probe in the dedicated entry-structure workflow job.

# Retry after routing the dedicated entry-structure job via head_commit paths.

# Dedicated entry-structure audit trigger.

# Trigger dedicated 500-word entry probe after PDF extraction feasibility audit.

# Trigger dedicated 500-word entry probe: typography follow-up.
