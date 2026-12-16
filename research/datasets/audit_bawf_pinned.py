#!/usr/bin/env python3
"""Metadata-only, commit-pinned BAWF comparison. Never exports source rows."""
from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import urllib.request
from collections import Counter
from pathlib import Path

PIN = "be24901b2083e7662bef5a1e53588f5d5a12e24f"
BASE = f"https://raw.githubusercontent.com/CGG-PROJECTS/BAWF_V1/{PIN}/"
FILES = {
    "curated_familiar_families": {
        "name": "BAWF__freq_and_familair_families.csv.gz",
        "git_blob": "90524e1e15b90e109c7660db300d0878fbb0a678",
        "compressed_bytes": 3024345,
    },
    "full_word_families": {
        "name": "BAWF_FINAL.csv.gz",
        "git_blob": "6e7e14916a908f6a338166a5bc257309b6acddd4",
        "compressed_bytes": 15156179,
    },
}
ROOT = Path(".")
OUT = ROOT / "dataset-audit" / "bawf"
OUT.mkdir(parents=True, exist_ok=True)


def decode_csv_payload(raw: bytes) -> tuple[str, str]:
    """Decode UTF-8 or legacy BAWF bytes while preserving undefined CP1252 bytes."""
    try:
        return raw.decode("utf-8-sig"), "utf-8-sig"
    except UnicodeDecodeError:
        # Pinned BAWF exports use Windows-1252. A few bytes are undefined in
        # CP1252; surrogateescape preserves those bytes losslessly instead of
        # replacing or discarding them. Aggregate output never exports row text.
        try:
            return raw.decode("cp1252"), "cp1252"
        except UnicodeDecodeError:
            return raw.decode("cp1252", errors="surrogateescape"), "cp1252-surrogateescape"


def norm(value: object) -> str:
    return str(value or "").strip().casefold()


def load_boku() -> tuple[set[str], set[str]]:
    vocabulary = json.loads((ROOT / "vocabulary.json").read_text(encoding="utf-8"))
    words = {norm(row[0]) for row in vocabulary if isinstance(row, list) and row}
    family_data = json.loads((ROOT / "word-families.json").read_text(encoding="utf-8"))
    family_words = set()
    for group in family_data.get("groups", []):
        family_words.add(norm(group.get("base")))
        family_words.update(norm(w) for w in group.get("words", []))
    return words - {""}, family_words - {""}


def fetch_pinned(meta: dict) -> bytes:
    request = urllib.request.Request(
        BASE + meta["name"],
        headers={"User-Agent": "Boku-Dataset-Research/1.0"},
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        payload = response.read()
    if len(payload) != meta["compressed_bytes"]:
        raise ValueError(f"Unexpected byte length for {meta['name']}: {len(payload)}")
    git_sha = hashlib.sha1(b"blob " + str(len(payload)).encode() + b"\\0" + payload).hexdigest()
    if git_sha != meta["git_blob"]:
        raise ValueError(f"Git blob SHA mismatch for {meta['name']}: {git_sha}")
    return payload


def inspect_file(key: str, meta: dict, boku_vocab: set[str], boku_families: set[str]) -> dict:
    payload = fetch_pinned(meta)
    sha256 = hashlib.sha256(payload).hexdigest()
    raw = gzip.decompress(payload)
    text, text_encoding = decode_csv_payload(raw)
    reader = csv.DictReader(io.StringIO(text, newline=""))
    headers = reader.fieldnames or []
    lowered = {h.casefold(): h for h in headers}
    word_col = next((lowered[k] for k in ("word", "wordform", "surface") if k in lowered), None)
    base_col = next((lowered[k] for k in ("baseword", "base_word", "base") if k in lowered), None)
    if not word_col:
        raise ValueError(f"No recognized word column in {meta['name']}; headers={headers}")
    rows = 0
    words = set()
    bases = set()
    blank = 0
    for row in reader:
        rows += 1
        word = norm(row.get(word_col))
        if not word:
            blank += 1
            continue
        words.add(word)
        if base_col:
            base = norm(row.get(base_col))
            if base:
                bases.add(base)
    return {
        "source_file": meta["name"],
        "pinned_commit": PIN,
        "compressed_bytes": len(payload),
        "compressed_sha256": sha256,
        "git_blob_sha1_verified": meta["git_blob"],
        "uncompressed_bytes": len(raw),
        "text_encoding": text_encoding,
        "row_count_excluding_header": rows,
        "header_columns": headers,
        "word_column": word_col,
        "baseword_column": base_col,
        "unique_casefolded_nonblank_words": len(words),
        "blank_word_rows": blank,
        "multiword_or_underscore_word_rows_unique": sum(1 for w in words if " " in w or "_" in w),
        "boku_vocabulary_intersection": len(words & boku_vocab),
        "new_vs_boku_vocabulary": len(words - boku_vocab),
        "boku_existing_family_word_intersection": len(words & boku_families),
        "unique_nonblank_basewords": len(bases),
        "basewords_in_boku_vocabulary": len(bases & boku_vocab),
        "basewords_not_in_boku_vocabulary": len(bases - boku_vocab),
    }


def main() -> None:
    boku_vocab, boku_families = load_boku()
    report = {
        "audit": "BAWF pinned-source metadata and Boku coverage comparison",
        "generated_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
        "boku_baseline": {
            "vocabulary_casefolded_words": len(boku_vocab),
            "family_file_casefolded_words_and_bases": len(boku_families),
        },
        "source_license_declaration": "CC BY 4.0 stated in upstream repository README; upstream component rights remain separately reviewable",
        "source_commit": PIN,
        "records_approved": 0,
        "raw_source_rows_exported": False,
        "files": {},
    }
    for key, meta in FILES.items():
        report["files"][key] = inspect_file(key, meta, boku_vocab, boku_families)
    target = OUT / "bawf_pinned_aggregate_report.json"
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
