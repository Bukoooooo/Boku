# Boku Sense-Level Vocabulary Schema Proposal — 2026-12-18

## Purpose

Boku needs to represent one spelling with multiple parts of speech and multiple distinct meanings under each part of speech. The current `vocabulary.json` is a legacy four-field array format with one definition attached to each spelling. It cannot safely represent the full OEWN Light entry without flattening or overwriting senses.

This proposal is research-only. It does not change the website, production data, or WordCard implementation.

## Design principles

1. **One word record per spelling.** `light` remains one WordCard, even when it has noun, verb, adjective, and adverb senses.
2. **Sense-level records.** Each distinct meaning has its own stable internal ID and one POS classification.
3. **POS is a grouping, not a separate word.** The UI can group senses by POS while retaining the underlying sense records.
4. **Source mappings are separate from Boku meanings.** A Boku-friendly definition is not the same field as a source's gloss. Keep both.
5. **Many sources can support one Boku sense.** Preserve each source assertion independently with version, location, licence, and confidence.
6. **Do not auto-merge similar definitions.** Similar wording is only a review lead. Distinct source senses stay distinct unless a human reviewer approves consolidation.
7. **Primary meaning is evidence-based.** Do not use source order or alphabetical order as a frequency proxy. Use corpus frequency, learner relevance, register, and independent source evidence.
8. **Legacy data is preserved.** The current Light definition remains intact and is mapped to its corresponding adjective sense only after validation.
9. **Uncertain data stays in review.** Candidate, reviewed, approved, rejected, and deprecated are distinct states.

## Proposed logical model

### Word record

```json
{
  "word_id": "en:light",
  "headword": "light",
  "language": "en",
  "display_form": "light",
  "legacy_record": {
    "source_file": "vocabulary.json",
    "legacy_word": "light",
    "preserve_original": true
  },
  "sense_ids": [
    "light-adj-low-weight",
    "light-n-visible-radiation"
  ],
  "status": "active"
}
```

The `sense_ids` list is only a reference list. It does not contain the definitions themselves.

### Sense record

```json
{
  "sense_id": "light-adj-low-weight",
  "word_id": "en:light",
  "headword": "light",
  "pos": "adjective",
  "pos_source_code": "a",
  "definition": {
    "text": "Boku's reviewed, learner-friendly definition",
    "status": "candidate"
  },
  "examples": [],
  "usage_labels": [],
  "domain_labels": [],
  "frequency": {
    "sense_frequency_evidence": [],
    "headword_frequency_evidence": [],
    "derived_ordering": {
      "overall_rank": null,
      "within_pos_rank": null,
      "basis": [],
      "confidence": "unknown"
    }
  },
  "ordering": {
    "overall_primary": false,
    "primary_within_pos": false,
    "sort_order": null
  },
  "source_mappings": [],
  "review": {
    "status": "needs_review",
    "review_notes": []
  }
}
```

### Source assertion / mapping

```json
{
  "source_mapping_id": "oewn-2025-light-01189951-a",
  "sense_id": "light-adj-low-weight",
  "source": "Open English WordNet",
  "source_version": "2025-edition",
  "source_release_commit": "dc343f2683279ecbb13fab4e2fd778d7b162d287",
  "source_sense_id": "light%3:00:01::",
  "source_synset_id": "01189951-a",
  "source_pos": "a",
  "source_gloss": "of comparatively little physical weight or density",
  "source_examples": [
    "a light load"
  ],
  "source_location": null,
  "licence": "CC BY 4.0 plus underlying Princeton WordNet terms",
  "attribution": [
    "Open English WordNet Community",
    "Princeton WordNet"
  ],
  "alignment": "direct",
  "confidence": "high"
}
```

The source gloss and examples above are source evidence, not the final Boku definition. The exact 2025 source notice must remain attached to the release.

For a dictionary PDF, `source_sense_id` may be unavailable; use the exact title, edition, publisher, page number, column, and a stable entry locator instead. Do not invent a source identifier.

## POS normalisation

| Source POS code | Boku display group | Preserve source code? |
|---|---|---|
| `n` | Noun | Yes |
| `v` | Verb | Yes |
| `a` | Adjective | Yes |
| `s` | Adjective (satellite) | Yes, retain as subtype |
| `r` | Adverb | Yes |

Adjective satellites can display under Adjective in the WordCard, but the original `s` code should remain available for research and provenance.

## Meaning alignment rules

Use one of these explicit states for every source-to-Boku mapping:

- `direct`: the source sense and Boku sense express the same distinct meaning.
- `partial`: overlap exists, but one side is broader, narrower, or combines senses.
- `combined`: one provisional Boku definition currently covers more than one source sense and should be split or reviewed.
- `unsupported`: no corresponding sense is present in that source.
- `unresolved`: insufficient evidence to decide.

The Light audit demonstrates why these states matter: the 15-item test fixture has nine direct alignments, five composite/blurred items, and one verb item unsupported by pinned OEWN 2025. The fixture should not be treated as 15 fully verified source senses.

## Primary meaning and ordering

Keep three concepts separate:

1. **Overall primary:** the most useful first meaning for the word as a whole.
2. **Primary within POS:** the leading meaning when the user selects a particular part of speech.
3. **Display order:** the order in which all remaining senses appear.

Recommended evidence hierarchy:
- Corpus frequency or sense-frequency evidence where available.
- Contemporary usage and learner relevance.
- Agreement across independent, rights-cleared lexicographic sources.
- Register/domain labels and whether the sense is obsolete, rare, technical, figurative, or specialist.
- Editorial review.

OEWN sense order and dictionary entry order are not sufficient by themselves to assign primary status. Do not count sources with shared upstream lineage as independent corroboration.





### PDF source location and extraction quality

For PDF-derived senses, the provenance record must preserve the exact physical source location and how the text was obtained. This is necessary because a PDF text layer can be misordered, interleave columns, or fail to match the scanned page image.

Suggested fields:

```json
{
  "source_location": {
    "document_title": null,
    "edition": null,
    "pdf_path": null,
    "pdf_sha256": null,
    "pdf_page": null,
    "printed_page": null,
    "column": null,
    "block_id": null,
    "line_range": null,
    "page_image_sha256": null
  },
  "extraction_quality": {
    "method": "pdf_text_or_ocr_or_manual",
    "ocr_engine": null,
    "ocr_version": null,
    "page_segmentation_mode": null,
    "mean_confidence": null,
    "layout_profile": null,
    "visual_page_checked": false,
    "human_verified": false
  }
}
```

Do not promote a PDF-derived candidate to verified status solely because a word appears in extracted text. Require a stable column/entry boundary and a check against the page image or a validated OCR transcription. Preserve zero/unknown OCR confidence as unknown rather than fabricating a value.

### Frequency evidence records

Do not store one unqualified frequency number or confuse headword frequency with sense frequency. Preserve each evidence source as a separate record.

Example historical sense-frequency evidence:

```json
{
  "source": "Princeton WordNet 3.0",
  "source_file": "dict/index.sense",
  "source_version": "3.0",
  "metric": "semantic_concordance_tag_count",
  "count": 14,
  "count_status": "positive_tag_count",
  "underlying_corpus_updated_through": 2001,
  "interpretation": "historical_sense_frequency_proxy",
  "limitations": [
    "not a contemporary corpus frequency",
    "zero means not tagged in the represented semantic concordances",
    "must not determine primary status by itself"
  ]
}
```

Recommended record fields:
- source, source_file, and source_version;
- metric (for example, semantic_concordance_tag_count, tokens_per_million, or learner_corpus_sense_count);
- count or normalized value and unit;
- corpus name and date range / last-updated date;
- count_status distinguishing positive, zero, and absent/missing;
- interpretation and limitations;
- source licence and attribution where applicable.

Keep sense_frequency_evidence separate from headword_frequency_evidence. A word can be frequent overall while a particular sense is rare. Derived ranks must identify their evidence basis and should not overwrite the underlying source measurements.

The Light audit demonstrates this distinction: Princeton WordNet 3.0 has historical tag counts for 28 of the 47 OEWN Light senses, 18 zero-tag senses, and one OEWN sense absent from the older WordNet index. The tagged data were last updated in 2001. These counts can support historical sense comparison but cannot be treated as modern usage frequency.

## Review and rights workflow

Each sense and source mapping should carry its own review state:

- `candidate`
- `needs_review`
- `reviewed`
- `approved`
- `rejected`
- `deprecated`

Rights status should be tracked separately from semantic review. A meaning can be semantically valid but blocked from reuse because the source licence is unresolved.

For every source mapping, preserve:
- Exact source title and edition/version.
- Source release commit or file hash.
- Sense key / synset ID or page-and-entry locator.
- POS and source usage/domain labels.
- Source gloss and examples where the licence permits retention.
- Attribution and licence terms.
- Extraction method (text layer, OCR, manual transcription).
- Confidence and human-review state.

## Suggested repository separation

Keep the normalized records separate from the legacy vocabulary during the prototype:

- `vocabulary.json`: unchanged legacy data until an approved migration.
- `vocabulary-words.json`: one record per spelling.
- `vocabulary-senses.json`: one record per distinct sense.
- `vocabulary-sources.json`: source and licence registry.
- `vocabulary-sense-mappings.json`: source-to-Boku alignment records.
- `review-queues/`: candidate and unresolved records.

This is a logical proposal, not a requirement to create these exact filenames. The development team should select the physical storage format after reviewing app loading, search, and backwards compatibility.

## Migration plan

1. Preserve a byte-identical copy and hash of the current vocabulary file.
2. Build a read-only migration prototype for Light only.
3. Confirm one word record, all POS groups, distinct senses, and legacy-definition preservation.
4. Validate search, browse, history, collections, and the existing WordCard against the prototype.
5. Keep unverified meanings in a review queue; do not expose them as approved production content.
6. Expand to a small sample of additional words only after Light passes.
7. Plan the full vocabulary migration separately and require explicit approval before any production merge.

## Open questions

- Which frequency/corpus source should determine the primary meaning?
- Should the UI show all senses immediately or collapse lower-priority senses by default? This is a UI decision for the Website Development project, not this research task.
- What is the approved policy for historical, derogatory, sensitive, and specialist senses?
- What minimum independent evidence is required before a candidate sense is approved?
- What source-specific licensing review is required for the intended deployment territories?

## Status

Research proposal only. No production files or website code have been changed. The current Light prototype and legacy WordCard remain outside this schema until a separate implementation decision is made.
