"""Byte-level integrity checks for immutable upstream repository snapshots."""
from __future__ import annotations
import hashlib

def git_blob_sha1(data: bytes) -> str:
    """Return Git's SHA-1 object ID for a blob, including its canonical header."""
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()

def compare_upstream_digest(data: bytes, *, lfs_sha256: str | None = None,
                            blob_id: str | None = None) -> dict:
    """Compare bytes against an upstream Git LFS SHA-256 or ordinary Git blob ID."""
    if lfs_sha256:
        expected = str(lfs_sha256).removeprefix("sha256:").lower()
        actual = hashlib.sha256(data).hexdigest()
        method = "git-lfs-sha256"
    elif blob_id:
        expected = str(blob_id).lower()
        actual = git_blob_sha1(data)
        method = "git-blob-sha1"
    else:
        return {"method": None, "expected": None, "actual": None,
                "matches": None, "status": "missing_upstream_digest"}
    return {"method": method, "expected": expected, "actual": actual,
            "matches": expected == actual,
            "status": "match" if expected == actual else "mismatch"}
