# Multi-parent target profile: categorical counts

Date: 2026-12-11
Branch: research/word-family-expansion-2026-12-09
Input: `build/word-family-validation.json` from workflow artifact `boku-word-family-research`, run `48260082827`.

Among 2,696 target words with more than one distinct source parent:

- 2,670 targets have exactly two distinct parents.
- 26 targets have exactly three distinct parents.
- 2,259 targets have more than one distinct morpheme across incoming records.
- 2,112 targets have more than one source-POS/target-POS transition.
- 1,698 targets have a mixture of derivation record types (for example, prefix and suffix records, or curated seed plus affix records).
- 972 targets have at least one POS-related review flag.
- 231 targets have at least one possible-inflection/comparative review flag.
- 101 targets have at least one prefix-shape review flag.
- 93 targets include at least one curated-seed record.
- 437 targets have the same morpheme value across all distinct incoming paths.

These flags overlap and are not mutually exclusive. They are counts of targets containing at least one flagged incoming record, not counts of erroneous targets. The categories are diagnostic triage signals, not automatic rejection criteria.

## Interpretation

Multi-parent cases are not rare enough to ignore: 2,696 of 125,269 targets with incoming edges have multiple parents. Most have two parents, but the different affix and POS patterns indicate that a single flat parent pointer is an unsuitable data model.

The strongest product-level conclusion is to represent a word as a node with zero or more incoming/outgoing derivation edges. WordCard can render one deduplicated word link while preserving multiple source-specific derivation records behind it.

## Review order suggested

1. Start with targets containing curated-seed records, POS conflicts, or prefix-shape flags.
2. Next inspect inflection/comparative flags to keep paradigm forms out of derivational families.
3. Then review multi-affix and multi-POS cases where multiple analyses may be legitimate.
4. Only after review should any edge be marked approved for compact WordCard display.
