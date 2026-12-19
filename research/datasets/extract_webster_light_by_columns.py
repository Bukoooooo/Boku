#!/usr/bin/env python3
"""Extract Light entries from Webster pages using fixed column bins and OCR fallback."""
from __future__ import annotations
import hashlib,json,os,re,statistics
from pathlib import Path
import fitz,pytesseract
from PIL import Image
from huggingface_hub import HfApi,hf_hub_download
from detect_dictionary_columns import detect_column_bands

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:raise SystemExit("HF_TOKEN is required")
SOURCES={
 "websters_complete_1886":{"path":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf","pages":[850,851,852,958],"columns":3},
 "websters_international_1907":{"path":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf","pages":[957,958],"columns":3},
 "websters_reliable_1911":{"path":"Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf","pages":[286],"columns":2},
}

# Accept explicit dictionary POS labels, or a clean standalone heading.
# Deliberately reject lowercase prose such as "light, and anchored..." and
# fragments such as "light." which were false positives in earlier runs.
EXPLICIT_ENTRY = re.compile(
    r"^Light(?:\s*\(lit\))?\s*,\s*"
    r"(?:n\.?|a\.?|adj\.?|adv\.?|"
    r"v\.?\s*(?:t\.?|i\.?|t\.?\s*i\.?|i\.?\s*t\.?)?)"
    r"(?:\s|$)"
)
ISOLATED_SMALLCAPS = re.compile(r"^LIGHT$")

def classify_headword_line(line):
    """Return a reviewable candidate class, never an approval decision."""
    value=" ".join(line.strip().split())
    if EXPLICIT_ENTRY.match(value):
        return "explicit_pos_entry"
    if ISOLATED_SMALLCAPS.match(value):
        return "standalone_small_caps_heading"
    return None

def _test_headword_classifier():
    positives={
        "LIGHT":"standalone_small_caps_heading",
        "Light (lit), n. [A S. leoht":"explicit_pos_entry",
        "Light, a. not heavy":"explicit_pos_entry",
        "Light, adv. lightly":"explicit_pos_entry",
        "Light, v. t. to set fire":"explicit_pos_entry",
        "Light, v. i. to descend":"explicit_pos_entry",
    }
    negatives=[
        "light, and anchored off shore, to guide seamen; —",
        "light.",
        "light a fire, to kindle the material of a fire.",
        "Light-hearted",
        "Light-handed",
        "Light, and the surrounding text",
        "light, n. a source of illumination",
        "Light",
        "Light (lit)",
    ]
    for line,expected in positives.items():
        assert classify_headword_line(line)==expected,(line,classify_headword_line(line))
    for line in negatives:
        assert classify_headword_line(line) is None,(line,classify_headword_line(line))

_test_headword_classifier()

