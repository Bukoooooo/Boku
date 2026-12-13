"""Count-field policy for metadata-only private dataset audit summaries."""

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
