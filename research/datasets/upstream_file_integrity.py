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

def compare_upstream_file(path, *, lfs_sha256: str | None = None,
                          blob_id: str | None = None, chunk_size: int = 8 * 1024 * 1024) -> dict:
    """Stream a local file and compare it to an upstream LFS SHA-256 or Git blob ID."""
    from pathlib import Path
    file_path = Path(path)
    size = file_path.stat().st_size
    if lfs_sha256:
        expected = str(lfs_sha256).removeprefix("sha256:").lower()
        digest = hashlib.sha256()
        method = "git-lfs-sha256"
    elif blob_id:
        expected = str(blob_id).lower()
        digest = hashlib.sha1()
        digest.update(b"blob " + str(size).encode("ascii") + b"\0")
        method = "git-blob-sha1"
    else:
        return {"method": None, "expected": None, "actual": None,
                "matches": None, "status": "missing_upstream_digest"}
    with file_path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            digest.update(chunk)
    actual = digest.hexdigest()
    return {"method": method, "expected": expected, "actual": actual,
            "matches": expected == actual,
            "status": "match" if expected == actual else "mismatch"}

def compute_file_digests(path, *, chunk_size: int = 8 * 1024 * 1024) -> dict:
    """Compute both LFS SHA-256 and Git blob SHA-1 in one streaming pass."""
    from pathlib import Path
    file_path = Path(path)
    size = file_path.stat().st_size
    sha256 = hashlib.sha256()
    git_sha1 = hashlib.sha1()
    git_sha1.update(b"blob " + str(size).encode("ascii") + b"\0")
    with file_path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            sha256.update(chunk)
            git_sha1.update(chunk)
    return {"size_bytes": size, "sha256": sha256.hexdigest(),
            "git_blob_sha1": git_sha1.hexdigest()}

def gzip_content_sha256(path, *, chunk_size: int = 8 * 1024 * 1024) -> dict:
    """Hash decompressed gzip content, independent of gzip container metadata/compression."""
    import gzip
    from pathlib import Path
    digest = hashlib.sha256()
    total = 0
    with gzip.open(Path(path), "rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            total += len(chunk)
            digest.update(chunk)
    return {"uncompressed_size_bytes": total, "uncompressed_sha256": digest.hexdigest()}
