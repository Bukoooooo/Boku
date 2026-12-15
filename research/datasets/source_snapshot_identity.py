#!/usr/bin/env python3
"""Stable SHA-256 identities for pinned source-manifest snapshot descriptors.

The digest covers the top-level private snapshot pin and one complete source entry.
It is a manifest-descriptor hash, not a hash of the raw source file or a source row.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path


def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build_snapshot_digest_index(manifest):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("snapshot"), dict):
        raise ValueError("source manifest must contain its pinned snapshot descriptor")
    sources = manifest.get("sources")
    if not isinstance(sources, list):
        raise ValueError("source manifest sources must be an array")
    ids = []
    for source in sources:
        if not isinstance(source, dict) or not isinstance(source.get("id"), str) or not source["id"]:
            raise ValueError("source manifest entries must have dataset IDs")
        ids.append(source["id"])
    if len(ids) != len(set(ids)):
        raise ValueError("source manifest contains duplicate dataset IDs")

    result = {}
    for source in sources:
        descriptor = {
            "manifest_snapshot": manifest["snapshot"],
            "source": source,
        }
        result[source["id"]] = hashlib.sha256(
            canonical_json(descriptor).encode("utf-8")
        ).hexdigest()
    return result


def load_snapshot_digest_index(path="data/research/dataset_source_manifest_2026-12-12.json"):
    manifest = json.loads(Path(path).read_text(encoding="utf-8"))
    return build_snapshot_digest_index(manifest)
