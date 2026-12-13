"""Pure release gates for local graph-eligible assertion JSONL generation."""

GRAPH_ASSERTION_KINDS={
    "derivation","inflection","family_candidate","etymology","semantic_relation",
}

def jsonl_export_allowed(dataset_id, assertion_kind, allow_osl_catvar=False):
    """Only graph edge kinds are written; CatVar remains blocked pending OSL-1.1 review."""
    if assertion_kind not in GRAPH_ASSERTION_KINDS:
        return False
    return dataset_id != "catvar" or allow_osl_catvar
