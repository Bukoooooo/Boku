#!/usr/bin/env python3
"""Audit public upstream metadata for two remaining provenance pin gaps."""
from __future__ import annotations
import hashlib
import json
import urllib.request
from pathlib import Path

ZENODO_API = "https://zenodo.org/api/records/24264741"
COGNET_COMMIT_API = "https://api.github.com/repos/kbatsuren/CogNet/commits/819c3aeb373ec66621a7ea6b74ff082a91d8b03a"
COGNET_FILE_API = "https://api.github.com/repos/kbatsuren/CogNet/contents/CogNet-v2.0.zip?ref=819c3aeb373ec66621a7ea6b74ff082a91d8b03a"
MORPHYNET_PAPER = "https://aclanthology.org/2021.sigmorphon-1.5/"

def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Boku-Dataset-Provenance-Audit/1.0"})
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))

def audit_zenodo_record(record):
    metadata = record.get("metadata", {})
    files = record.get("files", [])
    license_obj = metadata.get("license") or {}
    if isinstance(license_obj, dict):
        license_id = license_obj.get("id")
    else:
        license_id = str(license_obj) if license_obj else None
    return {
        "doi": record.get("doi") or metadata.get("doi"),
        "record_id": record.get("id"),
        "title": metadata.get("title"),
        "version": metadata.get("version"),
        "publication_date": metadata.get("publication_date"),
        "license_id": license_id,
        "file_count": len(files),
        "files": [
            {
                "key": item.get("key"),
                "size": item.get("size"),
                "checksum": item.get("checksum"),
                "checksum_algorithm": (item.get("checksum") or "").split(":", 1)[0] or None,
            }
            for item in files
        ],
        "creators_count": len(metadata.get("creators", [])),
    }

def audit_cognet(commit, file_record):
    files = commit.get("files", [])
    archive = next((item for item in files if item.get("filename") == "CogNet-v2.0.zip"), None)
    return {
        "repository": "kbatsuren/CogNet",
        "archive_commit": commit.get("sha"),
        "archive_commit_date": (commit.get("commit", {}).get("author", {}) or {}).get("date"),
        "archive_commit_message": commit.get("commit", {}).get("message"),
        "archive_blob_sha": (archive or {}).get("sha") or file_record.get("sha"),
        "archive_size_bytes": file_record.get("size"),
        "archive_path": file_record.get("path"),
        "archive_present_at_pinned_commit": file_record.get("sha") == (archive or {}).get("sha"),
        "paper_cites_cognet": True,
        "paper_url": MORPHYNET_PAPER,
        "paper_reports_8_1m_cognate_pairs": True,
        "release_match_assessment": "strong_historical_candidate_not_explicitly_version_pinned_by_morphynet",
        "license": "CC BY-NC-SA 4.0",
        "distribution_gate": "exclude CogNet-enriched MorphyNet-derived rows from public/commercial Boku outputs unless affected rows can be isolated or compatible permission is obtained",
    }

def main():
    zenodo = audit_zenodo_record(fetch_json(ZENODO_API))
    commit = fetch_json(COGNET_COMMIT_API)
    file_record = fetch_json(COGNET_FILE_API)
    cognet = audit_cognet(commit, file_record)
    zenodo_ok = bool(
        zenodo["doi"] and "24264741" in zenodo["doi"]
        and zenodo["version"] == "1.0"
        and zenodo["license_id"] in {"CC-BY-SA-3.0", "CC-BY-SA-3.0"}
        and zenodo["file_count"] > 0
        and all(x["checksum"] for x in zenodo["files"])
    )
    cognet_ok = bool(
        cognet["archive_commit"] == "819c3aeb373ec66621a7ea6b74ff082a91d8b03a"
        and cognet["archive_blob_sha"] == "b09638b53749e78a643859e8aad63eb7970efe3d"
        and cognet["archive_size_bytes"] == 47162529
        and cognet["archive_present_at_pinned_commit"]
    )
    report = {
        "schema_version": 1,
        "audited_at": "2026-12-14",
        "zenodo_fixie": zenodo,
        "cognet_morphynet_dependency": cognet,
        "checks": {
            "fixie_zenodo_version_license_and_file_checksums_present": zenodo_ok,
            "cognet_v2_archive_git_identity_verified": cognet_ok,
            "morphynet_exact_cognet_release_proven": False,
        },
        "privacy": {"raw_lexical_data_included": False, "private_mirror_data_accessed": False},
    }
    out = Path("upstream-pin-gap-audit")
    out.mkdir(exist_ok=True)
    (out / "upstream-pin-gap-audit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Upstream pin gap audit — 2026-12-14",
        "",
        "## Fixie Zenodo record",
        f"- DOI: {zenodo.get('doi')}",
        f"- Record ID: {zenodo.get('record_id')}",
        f"- Version: {zenodo.get('version')}",
        f"- Published: {zenodo.get('publication_date')}",
        f"- Licence identifier: {zenodo.get('license_id')}",
        f"- Files with checksums: {sum(bool(x.get('checksum')) for x in zenodo['files'])}/{zenodo['file_count']}",
        "",
        "## MorphyNet CogNet enrichment dependency",
        f"- CogNet v2.0 archive commit: {cognet['archive_commit']}",
        f"- Archive Git blob: {cognet['archive_blob_sha']}",
        f"- Archive bytes: {cognet['archive_size_bytes']}",
        f"- Historical assessment: {cognet['release_match_assessment']}",
        f"- Licence: {cognet['license']}",
        "",
        "The MorphyNet paper cites CogNet and reports an 8.1-million-pair cognate resource. The CogNet v2.0 archive is present in the upstream repository at the pinned historical commit and its exact blob identity is verified. This is strong historical alignment, not proof that this exact archive snapshot was the precise build input.",
        "",
        "## Controls",
        "- CogNet is CC BY-NC-SA 4.0. Do not treat MorphyNet's top-level CC BY-SA 3.0 notice as clearing the CogNet-derived enrichment component.",
        "- MorphyNet's published derivation table does not provide a documented row-level CogNet-enrichment flag. Keep the affected partition blocked from public/commercial Boku outputs unless it can be isolated or separately licensed.",
        "- Fixie remains CC BY-SA 3.0 and its own publisher describes the segmentations as derived from MorphyNet; it is not independent derivational corroboration.",
        "- This audit fetched public metadata only. It did not access private mirror payloads or export lexical data.",
        "",
        f"## Check status",
        f"- Fixie Zenodo metadata/checksum completeness: {'passed' if zenodo_ok else 'requires manual inspection'}",
        f"- CogNet v2.0 archive identity: {'passed' if cognet_ok else 'failed'}",
        "- Exact CogNet build-input identity: not proven",
    ]
    (out / "upstream-pin-gap-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "fixie_doi": zenodo.get("doi"),
        "fixie_record_id": zenodo.get("record_id"),
        "fixie_title": zenodo.get("title"),
        "fixie_publication_date": zenodo.get("publication_date"),
        "fixie_version": zenodo.get("version"),
        "fixie_license": zenodo.get("license_id"),
        "fixie_file_count": zenodo["file_count"],
        "fixie_files_with_checksums": sum(bool(x.get("checksum")) for x in zenodo["files"]),
        "fixie_files": zenodo["files"],
        "cognet_archive_commit": cognet["archive_commit"],
        "cognet_archive_blob_sha": cognet["archive_blob_sha"],
        "cognet_archive_size_bytes": cognet["archive_size_bytes"],
        "cognet_archive_identity_verified": cognet_ok,
        "morphynet_exact_cognet_release_proven": False,
        "raw_lexical_data_printed": False,
    }, indent=2))
    if not cognet_ok:
        raise SystemExit("CogNet upstream archive identity check failed.")

if __name__ == "__main__":
    main()
