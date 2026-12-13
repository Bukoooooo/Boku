# Proposed typed relationship contract for Boku

**Status:** research proposal only; owner decision required.  
**Branch:** `research/dataset-integration-2026-12-12`  
**Scope:** prepare a safe path from the flat legacy `word-families.json` groups to typed, source-backed lexical relationships. This document does not change the website, dictionary data, `main`, or the production schema.

## 1. Why the current family format is insufficient

The current `word-families.json` v3 structure stores a `base` and an unordered `words` list. It cannot express:

- whether a connection is derivational, inflectional, semantic, historical/etymological, or only a broad family candidate;
- which word is the base/source and which is derived;
- the part of speech of each endpoint;
- whether an assertion is a candidate, conflict, insufficient-evidence item, accepted, or rejected;
- the source dataset, exact source row, licence, attribution, and shared upstream lineage;
- multiple valid analyses or competing source assertions.

Consequently, a flat group must not be interpreted as a set of confirmed derivations. In particular, inflections must not be mixed with derivations, and historical etymological links must not be presented as modern word formation.

## 2. Proposed edge record

The research normalizer and aggregate graph already use most of the following fields. This is a presentation/integration contract proposal, not a new source-data mapping.

```json
{
  "schema_version": "1.0.0",
  "edge_id": "sha256-of-canonical-identity",
  "assertion_kind": "derivation",
  "subject": {
    "word_id": "word:beauty",
    "form": "beauty",
    "language": "en",
    "source_pos": ["N"],
    "boku_pos": ["noun"]
  },
  "object": {
    "word_id": "word:beautiful",
    "form": "beautiful",
    "language": "en",
    "source_pos": ["ADJ"],
    "boku_pos": ["adjective"]
  },
  "relation": {
    "relation_type": "derived_form",
    "direction": "subject_to_object",
    "morphological_process": "suffixation",
    "affix": "ful"
  },
  "validation": {
    "status": "candidate",
    "review_reasons": [],
    "warnings": []
  },
  "provenance": [{
    "dataset_id": "example-source",
    "dataset_version": "pinned-revision",
    "source_file": "source.tsv",
    "source_record_locator": "row:123",
    "source_record_hash": "sha256",
    "licence_id": "CC-BY-SA-3.0",
    "attribution_id": "example-attribution",
    "lineage_group": "upstream-family",
    "source_url": "https://example.org/source"
  }]
}
```

The example is illustrative only and is not an approved lexical assertion.

## 3. Relationship categories must remain distinct

| Category | Meaning | Learner-facing default |
|---|---|---|
| Derivation | A lexeme formed from another lexeme, with a defensible derivational relationship | Show only after editorial acceptance; preserve direction and POS |
| Inflection | A grammatical form of the same lexeme | Separate “word forms” area, not the derivational family |
| Broad family candidate | A source groups words, but does not establish the precise pairwise relation | Hide or label explicitly as unverified family candidates |
| Etymology | Historical origin, borrowing, cognacy, calque, compound history, etc. | Separate “word history” feature; never relabel as derivation |
| Semantic relation | Synonymy, antonymy, hypernymy, association, meronymy, and sense-linked relations | Display in a meaning/sense section, not a morphology family |
| Segmentation | Prefix/root/suffix analysis of one form | Keep on the word card's morphology section; it is not itself a word-family edge |

A source's row type or schema validity is not sufficient to approve a learner-facing relationship.

## 4. Direction and endpoint rules

1. Derivations and inflections are directional where the source supports a base-to-form orientation.
2. Symmetric relations must be explicitly marked symmetric; endpoint metadata must be canonicalized together, not independently.
3. Etymology direction follows the source relation contract. Only explicitly symmetric source labels may be canonicalized as symmetric.
4. Structural grouping nodes are not lexical words and must not be emitted as ordinary word-to-word edges.
5. Preserve original source POS tags alongside Boku's mapped POS. Never collapse different POS analyses into one edge identity.
6. Preserve sense IDs where available. A relation tied to a sense must not be detached from that sense.
7. Missing endpoints, unresolved IDs, ambiguous source labels, conflicting duplicate keys, and ambiguous sense joins stay review-only.

## 5. Validation states

- `candidate`: structurally valid source assertion with no known blocking ambiguity; still not editorially approved.
- `conflict`: competing source evidence or an unresolved conflict that prevents ordinary candidate display.
- `insufficient_evidence`: missing or ambiguous endpoint/sense/key evidence.
- `accepted`: explicit human/editorial approval recorded with reviewer, date, and rationale.
- `rejected`: explicit human/editorial rejection recorded with rationale.

The current graph audit reports zero accepted and zero rejected edges. No automated process may promote a candidate to accepted.

## 6. Provenance and licence requirements

Every retained assertion must preserve dataset ID, exact version/revision, source file, source row locator, source-record hash, licence ID, attribution ID, lineage group, and source URL when available.

- Do not combine or overwrite source licences with a Boku-wide licence.
- Count shared upstream lineage once when describing independent support, while retaining every source assertion and its provenance.
- Keep CatVar OSL 1.1 records out of public exports pending rights review.
- Keep CC BY-SA, CC BY, CC0, MIT, Apache and OSL obligations distinct.
- Do not distribute raw source payloads or private review queues as public artifacts.

## 7. Compatibility with the existing WordCard

The existing WordCard model already has separate `grammar`, `morphology`, `relationships.familyGroupIds`, and `provenance` areas. A safe migration can preserve that interface while changing the relationship backing data:

- `morphology` continues to describe segments within one word.
- A future typed relationship index can provide incoming/outgoing edges for the selected word.
- `familyGroupIds` should be treated as a legacy display grouping only until rebuilt from accepted typed derivation edges.
- Inflections, broad-family candidates, etymology, and semantic relations should have distinct UI sections and labels.
- A click-through family list must resolve to an existing Boku word record or an explicitly marked pending record; it must not silently fabricate a complete dictionary entry.

No UI changes are proposed or applied by this document.

## 8. Suggested migration sequence

1. Owner approves the product scope and relationship categories.
2. Legal/release gates are resolved for each source partition.
3. Editorial policy is agreed for derivations, inflections, senses, and historical etymology.
4. Convert only explicitly accepted edges into a versioned typed relationship artifact.
5. Build a compatibility projection for the legacy family UI from accepted derivation edges only.
6. Validate every target word against the existing vocabulary and metadata; retain missing-word references as pending rather than inventing definitions or POS.
7. Run WordCard, browser, relationship integrity, and offline/PWA regression tests.
8. Release only after explicit approval; never merge or deploy automatically from this research branch.

## 9. Owner decisions still open

- Which relationship categories should learners see in the first release?
- Should broad family candidates be hidden, or shown with an explicit unverified label?
- Should historical etymology be a separate future feature?
- What evidence and review role are sufficient to set an edge to `accepted`?
- What is the intended distribution model for source-derived datasets?

Until those decisions are made, the correct disposition is to preserve typed research assertions and continue aggregate validation, not to modify `word-families.json` or the live site.
