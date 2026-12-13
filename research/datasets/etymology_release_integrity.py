"""Pinned Etymology-DB release metadata and fail-closed integrity check."""

EXPECTED_SHA256 = "8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1"
EXPECTED_BYTES = 140335454


def verify_download(size, sha256):
    """Reject mutable or unexpected upstream release bytes before parsing."""
    if size != EXPECTED_BYTES:
        raise RuntimeError(
            f"Unexpected Etymology-DB size: {size} bytes (expected {EXPECTED_BYTES})."
        )
    if sha256 != EXPECTED_SHA256:
        raise RuntimeError(f"Etymology-DB SHA-256 mismatch: {sha256}")
    return True


def normalize_label(value):
    """Canonicalize a label for aggregate counting without changing source assertions."""
    return " ".join(str(value or "").strip().casefold().split())
