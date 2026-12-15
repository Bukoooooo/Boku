#!/usr/bin/env python3
"""Stable SHA-256 identities for pinned source-manifest snapshot descriptors.

The digest covers the top-level private snapshot pin and one complete source entry.
It is a manifest-descriptor hash, not a hash of the raw source file or a source row.
"""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

TRANSFORMATION_ID = "boku-dataset-assertion-normalization-v1"


def canonical_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build_snapshot_digest_index(manifest):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("snapshot"), dict):
        raise ValueError("source manifest must contain its pinned snapshot descriptor")
    revision = manifest["snapshot"].get("revision")
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("source manifest snapshot revision must be a lowercase 40-character Git SHA")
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


def build_dataset_version_index(manifest):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("snapshot"), dict):
        raise ValueError("source manifest must contain its pinned snapshot descriptor")
    revision = manifest["snapshot"].get("revision")
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("pinned source manifest revision must be a lowercase 40-character Git SHA")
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
        dataset_id = source["id"]
        if dataset_id == "etymology_db":
            version = source.get("upstream_commit")
            if version is None:
                raise ValueError("Etymology-DB dataset version is missing")
            if not isinstance(version, str) or not re.fullmatch(r"[0-9a-f]{40}", version):
                raise ValueError("Etymology-DB upstream commit is malformed; expected a lowercase 40-character Git SHA")
        elif dataset_id == "open_english_wordnet":
            version = source.get("version")
        else:
            version = revision
        if not isinstance(version, str) or not version.strip() or version != version.strip():
            raise ValueError("source manifest dataset version is missing or malformed")
        result[dataset_id] = version
    return result


def load_snapshot_digest_index(path="data/research/dataset_source_manifest_2026-12-12.json"):
    manifest = json.loads(Path(path).read_text(encoding="utf-8"))
    return build_snapshot_digest_index(manifest)
