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
