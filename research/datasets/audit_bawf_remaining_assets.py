#!/usr/bin/env python3
"""Pinned, aggregate-only schema audit for the three remaining BAWF assets."""
from __future__ import annotations

import csv
import gzip
import hashlib
from collections import defaultdict, Counter
import io
import json
import urllib.request
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

try:
    from research.datasets.audit_bawf_pinned import decode_csv_payload
except ModuleNotFoundError:
    from audit_bawf_pinned import decode_csv_payload

PIN = "be24901b2083e7662bef5a1e53588f5d5a12e24f"
BASE = f"https://raw.githubusercontent.com/CGG-PROJECTS/BAWF_V1/{PIN}/"
FILES = {
    "main_compounds": {
        "name": "BAWF_Compound_Words_FINAL__Main_Compound.csv.gz",
        "git_blob": "54d14fb7739c339b4bc8903b6f9dfd73603295d1",
        "bytes": 1798814,
        "gzip": True,
    },
    "word_family_size_stats": {
        "name": "BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz",
        "git_blob": "239858affbf116e1519fa0be0d61ad70d20ca70b",
        "bytes": 3155882,
        "gzip": True,
    },
    "alternative_basewords_etymology": {
        "name": "BAWF_alt_basewords_Wiktionary_etymology.csv",
        "git_blob": "a7b41255e84b84892461ca24f32c7c9d01ab0710",
        "bytes": 11569757,
        "gzip": False,
    },
}
OUT = Path("dataset-audit/bawf")
OUT.mkdir(parents=True, exist_ok=True)


def norm_word(value: str) -> str:
    return unicodedata.normalize("NFKC", value).strip().casefold()


def inspect_csv_payload(payload: bytes, filename: str, is_gzip: bool) -> dict:
    raw = gzip.decompress(payload) if is_gzip else payload
    decoded, encoding = decode_csv_payload(raw)
    reader = csv.reader(io.StringIO(decoded, newline=""))
    headers = next(reader, [])
    nonempty_by_column = [0] * len(headers)
    rows = 0
    blank_rows = 0
    word_key_field = next((header for header in headers if header.strip().casefold() == "word"), None)
    word_key_index = headers.index(word_key_field) if word_key_field is not None else None
    word_keys = set()
    payloads_by_word_key = defaultdict(Counter)
    rows_with_word_key = 0
    blank_word_key_rows = 0
    for row in reader:
        rows += 1
        if not any(cell.strip() for cell in row):
            blank_rows += 1
        for index, cell in enumerate(row[:len(headers)]):
            if cell.strip():
                nonempty_by_column[index] += 1
        if word_key_index is not None:
            value = row[word_key_index].strip() if word_key_index < len(row) else ""
            if value:
                rows_with_word_key += 1
                normalized_key = norm_word(value)
                word_keys.add(normalized_key)
                payload_hash = hashlib.sha256(json.dumps(row, ensure_ascii=True, separators=(",", ":")).encode("utf-8")).hexdigest()
                payloads_by_word_key[normalized_key][payload_hash] += 1
            else:
                blank_word_key_rows += 1
    duplicate_keys = {key: payloads for key, payloads in payloads_by_word_key.items() if sum(payloads.values()) > 1}
    identical_duplicate_keys = {key: payloads for key, payloads in duplicate_keys.items() if len(payloads) == 1}
    conflicting_duplicate_keys = {key: payloads for key, payloads in duplicate_keys.items() if len(payloads) > 1}
    identical_duplicate_rows = sum(sum(payloads.values()) - 1 for payloads in identical_duplicate_keys.values())
    conflicting_duplicate_rows = sum(sum(payloads.values()) - 1 for payloads in conflicting_duplicate_keys.values())
    return {
        "source_file": filename,
        "gzip": is_gzip,
        "compressed_or_source_bytes": len(payload),
        "uncompressed_bytes": len(raw),
        "text_encoding": encoding,
        "header_columns": headers,
        "column_count": len(headers),
        "row_count_excluding_header": rows,
        "blank_rows": blank_rows,
        "nonempty_cells_by_column": dict(zip(headers, nonempty_by_column)),
        "word_key_field": word_key_field,
        "rows_with_word_key": rows_with_word_key,
        "unique_word_key_values": len(word_keys),
        "duplicate_word_key_rows": rows_with_word_key - len(word_keys),
        "duplicate_word_keys": len(duplicate_keys),
        "duplicate_keys_with_identical_payload": len(identical_duplicate_keys),
        "duplicate_keys_with_conflicting_payload": len(conflicting_duplicate_keys),
        "identical_duplicate_rows": identical_duplicate_rows,
        "conflicting_duplicate_rows": conflicting_duplicate_rows,
        "blank_word_key_rows": blank_word_key_rows,
        "_word_keys": word_keys,
        "raw_source_rows_exported": False,
    }


def compare_word_key_sets(left: set[str], right: set[str], left_name: str, right_name: str) -> dict:
    overlap = left & right
    return {
        "left_asset": left_name,
        "right_asset": right_name,
        "left_unique_word_keys": len(left),
        "right_unique_word_keys": len(right),
        "overlapping_unique_word_keys": len(overlap),
        "left_only_unique_word_keys": len(left - right),
        "right_only_unique_word_keys": len(right - left),
        "exact_set_match": left == right,
        "raw_word_keys_exported": False,
    }


def fetch_and_inspect(key: str, meta: dict) -> dict:
    request = urllib.request.Request(
        BASE + meta["name"],
        headers={"User-Agent": "Boku-Dataset-Research/1.0"},
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        payload = response.read()
    if len(payload) != meta["bytes"]:
        raise ValueError(f"Unexpected byte length for {meta['name']}: {len(payload)}")
    blob_sha = hashlib.sha1(
        b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
    ).hexdigest()
    if blob_sha != meta["git_blob"]:
        raise ValueError(f"Git blob SHA mismatch for {meta['name']}: {blob_sha}")
    result = inspect_csv_payload(payload, meta["name"], meta["gzip"])
    result.update({
        "asset_key": key,
        "pinned_commit": PIN,
        "git_blob_sha1_verified": blob_sha,
        "source_sha256": hashlib.sha256(payload).hexdigest(),
    })
    return result


def main() -> None:
    files = {key: fetch_and_inspect(key, meta) for key, meta in FILES.items()}
    main_word_keys = files["main_compounds"].pop("_word_keys")
    stats_word_keys = files["word_family_size_stats"].pop("_word_keys")
    for result in files.values():
        result.pop("_word_keys", None)
    report = {
        "audit": "BAWF remaining-assets pinned schema-only audit",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source_commit": PIN,
        "source_license_declaration": "CC BY 4.0 stated in upstream README; third-party component rights require separate review",
        "audit_scope": "Three remaining assets; schema and aggregate counts only",
        "records_approved": 0,
        "raw_source_rows_exported": False,
        "files": files,
        "compound_and_family_stats_word_key_comparison": compare_word_key_sets(
            main_word_keys, stats_word_keys,
            FILES["main_compounds"]["name"], FILES["word_family_size_stats"]["name"],
        ),
    }
    target = OUT / "bawf_remaining_assets_schema_report.json"
    target.write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
