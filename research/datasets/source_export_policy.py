"""Pure release gates for private assertion JSONL generation."""

def jsonl_export_allowed(dataset_id, allow_osl_catvar=False):
    """CatVar JSONL is blocked until OSL-1.1 release review is explicitly approved."""
    return dataset_id != "catvar" or allow_osl_catvar
