# Boku Vocabulary Enrichment: Initial Structure Audit

**Status:** Stage 1 in progress  
**Branch:** `research/vocabulary-enrichment-2026-12-18`  
**Audited base:** `main`  
**Vocabulary source SHA:** `fdefe32d350867e4e5b087e33d9d4ece509940ec`  
**Audit date:** 2026-12-18

## Scope and safety

This is a data-only research track. No production vocabulary records, application files, WordCard components, styles, or live data have been changed. The source vocabulary remains intact on `main`. This report is a research artifact on the isolated branch.

## Existing vocabulary inventory

The current `vocabulary.json` contains **10,927 records**. Every record has the same four-element tuple structure:

1. Headword spelling
2. Existing frequency/group value
3. One definition string
4. Root/base-word value

Structural scan results:

| Check | Result |
|---|---:|
| Vocabulary records | 10,927 |
| Records with a non-empty headword | 10,927 |
| Records with a non-empty definition | 10,927 |
| Duplicate spellings (case-insensitive) | 0 |
| Records with an explicit POS field | 0 |
| Definitions per source record | 1 |

The fourth tuple value is loaded by the application as the word's root/base value. It is not a part-of-speech field. The second value is used as the existing word group/frequency value. Neither should be repurposed during enrichment.

### Current Light record

```json
["light", 1, "of comparatively little physical weight or density", "light"]
```

The existing entry has one definition, corresponding to the physical-weight adjective sense. It does not encode noun, verb, adjective, or adverb categories in the source tuple, nor does it carry individual sense identifiers, examples, or source provenance.

## Existing WordCard data model

The current `word-card.js` module already has a useful partial foundation:

- A word-level `grammar.partsOfSpeech` array.
- A `meanings[]` collection.
- Per-meaning definitions, examples, usage notes, synonyms, antonyms, verification status, and source references.
- A fallback that wraps a legacy single definition as one unverified meaning.

However, the current meaning normaliser does **not** preserve a `partOfSpeech` field on each meaning. The renderer prints the word-level POS labels separately and then prints the definitions as a flat list. Therefore, it cannot yet reliably group each individual sense under its own POS. This is a narrow data-model/rendering compatibility gap, not a reason to redesign the website.

The Add Word form already accepts multiple POS selections, but this is user-entered metadata and is marked pending. It does not solve the missing POS and sense information in the 10,927 imported vocabulary records.

## Light: first test-case plan

The final Light record must be extracted from the pinned Open English WordNet 2025 release and reviewed sense by sense. The structure should retain one spelling-level entry and attach each individual sense to its own POS. Similar wording is not sufficient evidence to merge senses.

The following are **sense groups to investigate**, not imported or approved definitions:

- **Noun:** visible electromagnetic radiation; a source/device that produces illumination; a particular perspective or aspect; other established noun senses found in the release.
- **Verb:** provide or direct illumination; cause something to ignite or begin burning; other established verbal senses found in the release.
- **Adjective:** low in physical weight; pale or low in colour intensity; well illuminated; low in amount, degree, or intensity; other established adjective senses found in the release.
- **Adverb:** the established use in expressions such as travelling with few burdens, if present in the pinned release.

The final audit must include the exact source sense/synset identifiers, original source gloss, POS, examples where available, and a Boku-friendly definition paraphrase where needed. The paraphrase must not be represented as a verbatim source gloss.

## Existing enrichment research that must be preserved

A prior Library artifact dated 2026-12-18 contains:

- `boku-opengloss-review-candidates.jsonl`: 5,000 generated records from an available candidate pool of 118,683.
- Its `manifest.json` explicitly labels the data `research_only_unreviewed_not_for_production_import`.
- OpenGloss v1.3 is identified as CC BY 4.0, with author and pinned revision recorded.
- OEWN and MorphyNet revisions are recorded in the manifest.
- Its definition screen uses informative-token Jaccard overlap against matching-POS OEWN glosses and explicitly describes this as weak triage, not semantic validation or sense alignment.
- No relationship in that artifact is approved.

These files are retained as research inputs. They must not be treated as verified definitions or imported automatically. The prior dataset-integration branch `research/dataset-integration-2026-12-12` is also preserved and is not being rewritten by this task.

## Source and licensing assessment

### Open English WordNet 2025

Primary lexical source for the first pass: established synsets, POS, glosses, and usage examples. The 2025 release contains common nouns, verbs, adjectives, and adverbs; proper-name coverage is handled separately in the Plus release. Its license requires attribution to both Princeton WordNet and the Open English WordNet team. Pin the exact release and retain synset identifiers and source metadata.

- Release: https://github.com/globalwordnet/english-wordnet/releases
- License: https://github.com/globalwordnet/english-wordnet/blob/main/LICENSE.md

### OpenGloss

Supplementary candidate source only. The existing research manifest pins OpenGloss v1.3 at revision `23e762f81d82e860e6fac1421b377d1688dda9c1`, CC BY 4.0, author Michael J. Bommarito II. The dataset card states that the content was prepared with language-model assistance. Its definitions can be useful for discovery and comparison, but they require lexical review and should not overrule OEWN merely because they are more detailed.

- Dataset: https://huggingface.co/datasets/mjbommar/opengloss-v1.3-dictionary
- License and dataset card: https://huggingface.co/datasets/mjbommar/opengloss-v1.3-definitions

### MorphyNet

Use only for derivational evidence and typed morphological relationships. Do not use it as a definition authority or infer a word's sense from a derivational link.

### Current Simple English Dictionary-derived data

The repository README identifies the current definitions as coming from the Simple English Dictionary project, which describes its files as repackaged from another upstream dictionary repository. Boku's current tuples do not preserve per-record upstream source identifiers or POS. The exact upstream data lineage and data-level licensing should be checked before reusing or redistributing those definitions in a new enriched export.

## Proposed compatibility direction

Keep the existing one-entry-per-spelling identity and preserve the existing fields. Enrichment should add explicit sense-level data rather than replace the old definition in place. A sense should carry at least:

- Stable sense ID
- POS
- Definition
- Examples
- Source name, version/revision, licence, and source sense ID
- Verification/review status
- Optional usage/domain/register notes

The word-level POS list should be derived from the senses or validated against them. Legacy records should remain readable during migration. The current original definition should be retained as a legacy/source record until each replacement or mapping is reviewed.

A narrow compatibility adjustment will likely be required in `word-card.js` so each meaning retains its POS and the existing card can group meanings by POS. No visual redesign is proposed. This will be tested with Light and a small sample before any broad migration.

## Initial progress snapshot

| Measure | Current result |
|---|---:|
| Existing vocabulary records structurally examined | 10,927 / 10,927 |
| Existing records with definitions | 10,927 |
| Existing records with explicit source POS | 0 |
| Duplicate spellings detected | 0 |
| Additional meanings approved/imported | 0 |
| Sense-level source records fully verified for Light | 0 (extraction still pending) |
| Words requiring manual review | Not yet measured |
| Stage | 1: structural audit complete; Light source-level audit in progress |

**Important:** The structural scan is complete. This is not yet a claim that all 10,927 definitions have been lexically verified. No enrichment has been imported.


## Required WordCard interaction: clickable POS selector

The user explicitly confirmed that the POS labels (Noun, Verb, Adjective, Adverb, etc.) must be clickable selectors within the **same existing WordCard**.

- Selecting a POS changes the meanings and definitions displayed for the same headword.
- The selected POS is visibly highlighted.
- The card does not navigate away, open a second card, or replace the headword.
- Only POS categories that have senses for the current word are selectable.
- The first available POS is selected by default.
- Switching POS preserves the current word and unrelated WordCard functionality.

For example, selecting Noun on *Light* displays only its noun senses; selecting Verb displays only its verb senses. This is a required interaction for the enrichment compatibility work, not a request for a new card design.

## Light source extraction status

The official OEWN 2025 release page confirms that the core edition contains common nouns, verbs, adjectives, and adverbs and provides a JSON archive. The exact archive is pinned as the primary source. However, the web-indexed lemma lookup did not expose the complete `light` record or its synset identifiers in this audit pass, and Library search did not locate a mounted copy of the JSON archive. Therefore, no exact Light sense count or synset IDs are claimed yet. Extraction must be completed from the actual pinned archive or official data/API before the fixture is marked source-verified.


## Light WordCard interaction test: implemented on the isolated branch

**Implementation branch:** `research/vocabulary-enrichment-2026-12-18`

Files changed:
- `word-card.js`: each meaning now retains its own `partOfSpeech`; when sense-level POS data exists, the existing POS line renders as clickable tabs. A tab click filters meanings inside the nearest same WordCard and updates the active tab. It does not navigate or open another card.
- `index.html`: loads the isolated Light test fixture and attaches its meanings to the existing Light vocabulary record after the vocabulary file loads.
- `research/vocabulary-enrichment/light-test-data.js`: 15 test meanings across noun, verb, adjective, and adverb categories.

Function-level checks run against the updated WordCard module:
- JavaScript syntax: pass.
- Test fixture syntax: pass.
- Meanings passed to renderer: 15.
- POS selector tabs rendered: 4.
- Definitions rendered: 15.
- Meanings hidden on initial render for the inactive POS categories: 10.
- Fixture script is loaded before the main application script: confirmed.
- Loader attaches the fixture after vocabulary loading: confirmed.

**Important limitation:** This is an interaction test fixture, not a completed lexical approval. The learner-friendly definitions are provisional paraphrases, each marked for review; exact OEWN 2025 synset IDs and sense-by-sense alignment have not yet been confirmed. The original Boku Light definition remains preserved in the vocabulary source and as a test adjective sense. Do not import this fixture into production as verified dictionary content.

**Browser interaction status:** The renderer and generated markup have passed function-level checks. A real browser click test and visual check still need to be performed in a deployed preview. The live site has not been changed.
