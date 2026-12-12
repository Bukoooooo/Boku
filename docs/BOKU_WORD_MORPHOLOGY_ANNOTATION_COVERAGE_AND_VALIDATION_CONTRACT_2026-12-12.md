# Boku word-level morphology annotation: coverage audit and validation contract

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Existing `word-metadata.json` morphology objects, their current evidence, and safe criteria for extending word-part annotations.  
**Status:** Research specification only. No word metadata, vocabulary, word-family edges, approvals, production records, or `main` changes.

## 1. Current implementation footprint

An exact scan of the current research-branch `word-metadata.json` found:

- 11,422 metadata entries, excluding the `_sources` object.
- Exactly **2** entries with a `morphology` object.
- Both are explicitly marked `verification: "verified"`.
- No other metadata entry currently has a morphology object.

| Word | Boku POS | Segments | Current source references |
|---|---|---|---|
| beautiful | adjective | `ful` suffix, character offsets 6–9 | Cambridge Grammar: adjective forms |
| beautifully | adverb | `ful` suffix, offsets 6–9; `ly` suffix, offsets 9–11 | Cambridge Grammar: adjective forms; Cambridge Grammar: adverb forms |

The offsets are zero-based, half-open character positions over the exact lowercase spelling: `beautiful[6:9] = "ful"`, `beautifully[6:9] = "ful"`, and `beautifully[9:11] = "ly"`. The segment sequence in *beautifully* preserves the nested adjective-plus-adverb formation rather than incorrectly treating the word as a direct `beauty + -fully` construction.

## 2. What this coverage does and does not mean

The two records demonstrate that Boku can store verified word-level suffix segmentation. They do **not** demonstrate that morphology annotations are complete across the dictionary, nor that every visible spelling chunk is a morpheme.

Keep these layers separate:

1. **Visual spelling chunks:** learner-facing memory aids. A chunk may be useful without being a morpheme.
2. **Morphological segmentation:** evidence-backed prefix, suffix, root/base, compound, or layered formation analysis.
3. **Derivational relationship:** a directed claim between two lexical entries, with source/target POS and immediate-base evidence.
4. **Family membership:** a reviewed grouping decision. It is not inferred merely from shared chunks or graph connectivity.
5. **Inflection:** grammatical forms such as plural, tense, participle, comparative, and superlative; keep outside derivational morphology unless the data model explicitly labels an inflectional layer.

The presence of a suffix in a word does not by itself approve a direct family edge. For example, a suffix sequence in an adverb may require an adjective intermediate, and a spelling string can be coincidental or lexicalized.

## 3. Annotation contract for future research records

Any future morphology annotation should preserve the existing field's intent and should not be added to production metadata until the schema and validation tests are agreed.

| Field | Required meaning |
|---|---|
| `verification` | Explicit review state; `verified` must mean the complete segmentation and offsets were checked against the cited evidence. |
| `segments` | Ordered sequence of segments from left to right; each segment has a type, exact text, start, end, and its own verification status. |
| `sources` | Exact source URLs supporting the relevant segmentation claim. |
| `analysis_type` (proposed) | Distinguishes derivation, inflection, compounding, conversion, borrowing, or unresolved analysis. |
| `immediate_base` (proposed) | The exact lexical form used as the immediate base, when known. |
| `intermediate_forms` (proposed) | Ordered lexical forms required to explain a layered construction, such as `beautiful → beautifully`. |
| `pos_path` (proposed) | POS transition for each lexical step; do not infer POS solely from the affix string. |
| `alternatives` (proposed) | Competing analyses retained without falsely marking both as verified. |
| `review_notes` (proposed) | Spelling changes, allomorphy, homography, lexicalization, or source disagreements. |

The proposed fields above are a design recommendation, not a claim that the current metadata schema already implements them.

## 4. Mechanical validation requirements

A validator for morphology objects should test at least:

1. **Exact substring:** `word[start:end] == segment.text` for every segment.
2. **Valid offsets:** integer offsets, non-negative, with `0 <= start < end <= len(word)`.
3. **Ordered sequence:** segments appear in nondecreasing character order; overlaps are permitted only when an explicit nested/overlap policy exists.
4. **Exact case and spelling:** offsets are evaluated against the stored canonical spelling without silently normalizing characters.
5. **Segment type:** only schema-defined types are accepted; unknown types fail validation rather than being silently reinterpreted.
6. **Source presence:** a record cannot be marked verified without at least one non-empty evidence reference.
7. **Evidence scope:** the source must support the actual word-part or formation claim, not merely define the word or explain the general suffix.
8. **Layered-base consistency:** when an intermediate base is required, the annotation must not imply a direct edge from a more distant root.
9. **POS consistency:** each lexical step retains its own POS; an adverb derived from an adjective must not be represented as though it were directly derived from a verb unless evidence supports that path.
10. **Review-state honesty:** unresolved or competing analyses cannot be labelled wholly verified.
11. **No display inference:** morphology verification does not set family membership, relationship approval, or learner-facing display eligibility.
12. **Regression tests:** existing `beautiful` and `beautifully` records must continue to pass unchanged.

## 5. High-risk cases to use in future tests

| Test case | Failure mode to prevent |
|---|---|
| beautiful → beautifully | Flattening the adjective intermediate and treating `-fully` as a simple direct suffix on *beauty*. |
| acceptable → acceptably | Treating the surface sequence `-ably` as a direct suffix on *accept* instead of `acceptable + -ly`. |
| happy → unhappily | Silently choosing one of two source-attested segmentations without recording the alternative. |
| beauty → beautification | Hiding disagreement between `beauty + -fication` and `beautify + -ication`. |
| recreate / recreation | Treating homographic words with different pronunciations, senses, and histories as one analysis. |
| educated / differentiated | Confusing inflectional participle use with a lexicalized adjective or omitting a supported POS. |
| actor / actress | Treating a lexicalized suffix formation as evidence that every similar string has the same productive process. |
| readable → readably | Preserving the adjective intermediate in a layered adjective-to-adverb formation. |

## 6. Recommended next implementation sequence

1. Write a JSON Schema for the current morphology object and explicitly decide whether the proposed fields are accepted.
2. Add a read-only validator that checks the current two verified records before any broader annotation work.
3. Add unit tests for offset boundaries, substring mismatch, missing sources, overlapping segments, competing analyses, and layered intermediate bases.
4. Run a diagnostic report over all 11,422 metadata entries and the 10,865 active vocabulary rows, reporting only counts and candidate gaps. Do not auto-annotate.
5. Create a small, manually sourced pilot covering simple suffixes, prefixes, layered forms, spelling changes, and genuine ambiguity.
6. Keep all new annotations in a research-only sidecar until the Website Development track reviews the data contract and a migration strategy.
7. Only after the schema, source policy, and reviewer workflow pass should any annotation be considered for Boku's active metadata.

## 7. Explicit non-goals

- This report does not add morphological chunks to learner-facing WordCards.
- It does not change the existing visual chunk system.
- It does not import any new vocabulary.
- It does not infer or approve derivational edges.
- It does not approve family memberships.
- It does not alter `word-metadata.json`, `vocabulary.json`, the website-development branch, `main`, or the live site.
