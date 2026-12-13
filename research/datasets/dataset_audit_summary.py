"""Count-field policy for metadata-only private dataset audit summaries."""

from collections import Counter

COUNT_FIELDS = ("rows", "records", "data_rows", "top_level_keys", "collection_lengths")


def _valid_count(value):
    """Accept non-negative integer cardinalities, excluding booleans."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def has_record_count(record: dict) -> bool:
    """Whether an inspection contains a usable structural record/cardinality count.

    A present-but-null field, empty collection-length mapping, or malformed value
    is not evidence that a file's cardinality was inspected successfully.
    Zero is a valid count for an actually empty dataset/file.
    """
    for field in COUNT_FIELDS:
        value = record.get(field)
        if _valid_count(value):
            return True
        if (field == "collection_lengths" and isinstance(value, dict) and value
                and all(_valid_count(count) for count in value.values())):
            return True
    return False


def count_delimited_rows(first_row, reader, header_present):
    """Count data rows, including the first row only when it is not a header."""
    remaining = sum(1 for _ in reader)
    return remaining if header_present or not first_row else remaining + 1

 
def summarize_categorical_values(values, max_unique=20, max_label_chars=80):
    """Return counts for low-cardinality string labels, never raw data rows.

    Values with too many distinct labels, non-string values, or unusually long
    labels are suppressed so this helper cannot accidentally publish lexical
    payloads from a field that was not actually categorical metadata.
    """
    counts = Counter()
    null_count = 0
    for value in values:
        if value is None:
            null_count += 1
            continue
        if not isinstance(value, str) or len(value) > max_label_chars:
            return None
        counts[value] += 1
        if len(counts) > max_unique:
            return None
    return {
        "distinct_values": len(counts),
        "non_null_count": sum(counts.values()),
        "null_count": null_count,
        "value_counts": dict(sorted(counts.items())),
    }
