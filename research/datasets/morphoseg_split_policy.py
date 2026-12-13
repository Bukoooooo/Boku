"""Explicit separation of canonical and historical MorphoSeg evaluation splits."""

CURRENT_SPLITS = (
    "train-00000-of-00001.parquet",
    "validation-00000-of-00001.parquet",
    "test-00000-of-00001.parquet",
)
HISTORICAL_SPLITS = (
    "val-00000-of-00001.parquet",
)

def split_partition(filename: str) -> str | None:
    """Return the coverage bucket for a known split, or None for unknown files."""
    if filename in CURRENT_SPLITS:
        return "morphoseg_current"
    if filename in HISTORICAL_SPLITS:
        return "morphoseg_historical_val"
    return None
