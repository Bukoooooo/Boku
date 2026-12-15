"""Explicit source/relation gates for local graph export and fingerprints."""

# These gates apply only to normalize_dataset_assertions.py. Dedicated
# normalizers (notably Etymology-DB) retain separate release policies.
GRAPH_ASSERTION_KINDS = {
    "derivation", "inflection", "family_candidate", "semantic_relation",
}

CATVAR_FAMILY_CANDIDATE_FILES = frozenset({
    "CatVar/catvar-master/catvar21.signed",
})
CATVAR_PREPOSITION_SUPPLEMENT_FILE = "CatVar/catvar-master/catvar2.prep.signed"


def catvar_family_candidate_allowed(source_file):
    """Only the main CatVar clusters may enter family-candidate accounting."""
    return isinstance(source_file, str) and source_file in CATVAR_FAMILY_CANDIDATE_FILES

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


COGNET_TAINTED_DERIVATION_PAIRS = frozenset({
    ("morphynet", "derivation"),
    ("unimorph", "derivation"),
})


def aggregate_fingerprint_block_reason(dataset_id, assertion_kind):
    """Return a stable aggregate-only reason when public fingerprints are withheld."""
    if not jsonl_export_allowed(dataset_id, assertion_kind):
        return "source_or_assertion_kind_not_allowlisted"
    if (dataset_id, assertion_kind) in COGNET_TAINTED_DERIVATION_PAIRS:
        return "cognet_noncommercial_lineage_unresolved"
    # Linguabase's v1.1 README names historical third-party inputs including
    # WordNet, Roget's Thesaurus, NASA Thesaurus and Library of Congress
    # classifications, but does not map them to tables or rows. CC0 section 4(c)
    # disclaims clearing other persons' rights. Keep even guessable hashes private
    # until source-to-table rights and row-level lineage are confirmed.
    if (dataset_id, assertion_kind) == ("linguabase", "family_candidate"):
        return "linguabase_family_upstream_rights_unresolved"
    # OEWN is publisher-declared CC BY 4.0 with underlying Princeton WordNet
    # terms, but the source register keeps source-derived distribution on hold
    # pending qualified review. Do not publish guessable relation fingerprints.
    if (dataset_id, assertion_kind) == ("open_english_wordnet", "semantic_relation"):
        return "oewn_redistribution_review_required"
    return None


def aggregate_fingerprint_allowed(dataset_id, assertion_kind):
    """Allow public aggregate fingerprints only when lineage/distribution gates permit them.

    MorphyNet English derivations are enriched using CogNet evidence under CC BY-NC-SA 4.0.
    UniMorph English derivations share the same near-identical relation export and are not an
    independent clean substitute. Neither source may emit public endpoint/pair fingerprints
    until the CogNet-enriched rows are isolated or redistribution permission is resolved.
    Local research JSONL remains governed separately by jsonl_export_allowed().
    """
    return aggregate_fingerprint_block_reason(dataset_id, assertion_kind) is None
