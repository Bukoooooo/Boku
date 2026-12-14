"""Small pure helpers for MorphoSeg source audits."""


def source_row_number(batch_offset: int, row_index: int) -> int:
    """Return a one-based row number stable across Arrow record batches."""
    if batch_offset < 0 or row_index < 0:
        raise ValueError("Batch offset and row index must be non-negative.")
    return batch_offset + row_index + 1
