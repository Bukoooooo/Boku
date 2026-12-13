"""Count-field policy for metadata-only private dataset audit summaries."""

COUNT_FIELDS = ("rows", "records", "data_rows", "top_level_keys", "collection_lengths")

def has_record_count(record: dict) -> bool:
    """Whether an inspection contains a usable structural record/cardinality count."""
    return any(field in record for field in COUNT_FIELDS)
