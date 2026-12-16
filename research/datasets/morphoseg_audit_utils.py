"""Small pure helpers for MorphoSeg source audits."""
import hashlib
import json


def source_row_number(batch_offset: int, row_index: int) -> int:
    """Return a one-based row number stable across Arrow record batches."""
    if batch_offset < 0 or row_index < 0:
        raise ValueError("Batch offset and row index must be non-negative.")
    return batch_offset + row_index + 1


def review_pair_id(source_revision: str, word: str, fixie_row: int, fixie_hash: str,
                   morphoseg_split: str, morphoseg_row: int, morphoseg_hash: str) -> str:
    """Identify one source-row pair, including locators so duplicate payload rows stay distinct."""
    parts = (source_revision, word, str(fixie_row), fixie_hash,
             morphoseg_split, str(morphoseg_row), morphoseg_hash)
    payload = json.dumps(parts, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
