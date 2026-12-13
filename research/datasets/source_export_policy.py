"""Explicit source/relation gates for local graph export and fingerprints."""

# These gates apply only to normalize_dataset_assertions.py. Dedicated
# normalizers (notably Etymology-DB) retain separate release policies.
GRAPH_ASSERTION_KINDS = {
    "derivation", "inflection", "family_candidate", "semantic_relation",
}

ALLOWED_DATASET_ASSERTIONS = {
    "morphynet": frozenset({"derivation"}),
    "unimorph": frozenset({"derivation", "inflection"}),
    "linguabase": frozenset({"family_candidate"}),
    "open_english_wordnet": frozenset({"semantic_relation"}),
}


def jsonl_export_allowed(dataset_id, assertion_kind):
    """Allow only audited dataset/kind pairs; deny unknown and malformed inputs."""
    if not isinstance(dataset_id, str) or not isinstance(assertion_kind, str):
        return False
    if assertion_kind not in GRAPH_ASSERTION_KINDS:
        return False
    return assertion_kind in ALLOWED_DATASET_ASSERTIONS.get(dataset_id, ())


def aggregate_fingerprint_allowed(dataset_id, assertion_kind):
    """Allow fingerprints only for the same audited pairs as graph JSONL."""
    return jsonl_export_allowed(dataset_id, assertion_kind)
