# Supplemental lexical-source reconciliation: OpenGloss v2.4 and CommonMorph (2026-12-17)

## Scope and method

This is a public-card documentation audit only. No Parquet/TSV payload was downloaded, hashed, or compared with Boku rows in this pass. It corrects the earlier OpenGloss v2.4 inflections screening note where the previously recorded row totals conflict with the currently visible Hugging Face dataset card.

## OpenGloss v2.4 inflections: corrected public-card facts

Public dataset card: https://huggingface.co/datasets/mjbommar/opengloss-v2.4-inflections

The currently visible card reports **881,364 rows**, not approximately 160,707. It reports two Parquet shards totaling 12.0 MB. The schema is:

- `form`: surface form, case preserved
- `form_normalized`: lowercased form
- `lexeme_id`: slugified headword join key
- `headword`: owning entry's surface headword
- `tier`: lexical tier
- `pos`: owning POS
- `relation`: `lemma`, inflection labels, `derivation`, or `alias`

The card's relation totals are:
- derivation: 421,643
- lemma: 211,047
- plural: 89,229
- comparative: 34,788
- superlative: 34,779
- present_participle: 23,842
- past_tense: 22,293
- third_person_singular: 22,263
- past_participle: 21,480

These sum to 881,364. This is a form-to-entry lookup table, not 881,364 headwords. The card says the source is each POS entry's morphology in the companion lexicon. A row's `relation=derivation` does not itself establish a safe Boku word-family link. `alias` is reserved in the schema, but the card says no pass populates aliases yet.

The companion OpenGloss v2.4 lexicon card reports 160,724 lexemes and 300,787 live senses, plus 4,567 retired lexemes whose every sense was tombstoned. It explicitly says v2.4 adds no new headwords compared with v2.3; it primarily expands supervision and text coverage. It also states that v2.4 covers only 160,724 of v1.3's 205,988 lexemes, so v2.4 is not a breadth superset of v1.3.

### Quality and suitability limits

The inflections card explicitly says the data is synthetic: strings were written by a language model against a schema, not transcribed from a corpus or checked by a lexicographer. It warns that confident errors remain and should not be treated as ground truth. The card reports relation precision as the weakest axis in the broader graph and says individual edges should be treated as hypotheses. The lexicon card reports stratified 40-entry judge scores, which are sample scores, not per-entry guarantees.

OpenGloss is therefore useful as:
1. A high-volume lookup source for candidate surface-form-to-headword mappings.
2. A cross-check for possible inflection paradigms, after row-level validation.
3. A source of candidate definitions/lexical notes for review, not automatic dictionary publication.

Do not use it as:
- an 881k-word dictionary expansion;
- independent corroboration of WordNet-derived records;
- automatic derivational-family evidence;
- proof that every generated surface form is attested or learner-appropriate.

The lexicon card identifies 40,643 lexemes as derived from Princeton WordNet 3.0 and says the WordNet license notice must be preserved for those rows. OpenGloss declares CC BY 4.0 overall, but the WordNet-derived partition retains its additional WordNet notice/terms. Preserve source partition and attribution.

## Important discrepancy with the earlier screening note

The earlier screening note recorded approximately 160,707 rows and a breakdown that did not match the currently visible 881,364-row card. The current card is internally arithmetically consistent: the nine relation counts above sum to 881,364. The old count must be treated as stale, incorrect, or from a different snapshot until the exact prior card revision and Parquet payload are pinned. Do not silently combine the old and new counts.

The next required technical action is to pin the Hugging Face dataset revision and both Parquet shard hashes, inspect actual Parquet metadata and row counts, then run a reproducible row-level comparison against Boku vocabulary and existing word-family records. Until that happens, no OpenGloss rows are approved for import.

## CommonMorph English (UK): reaffirmed screening

Public card: https://www.common-morph.com/dataset/22

The visible English (UK) page reports 5,091 verified forms and CC BY 4.0. It offers:
- standard UniMorph TSV: lemma, form, UniMorph tag bundle;
- extended TSV with stems, formulas, realizations, and ratings;
- lexicon/stems TSV with base entries, glosses, and inflection classes.

The LREC 2026 paper describes a three-tier process of expert linguistic definition, contributor elicitation, and community validation. This makes it a promising UK English inflectional cross-check, but the public page alone does not expose a pinned release identifier, payload hashes, or row-level contributor/reviewer provenance. Keep it as `candidate_for_inflectional_cross_check`, not approved ingestion. Preserve UK variety labels; do not merge spelling/forms into US English silently.

Paper: https://doi.org/10.63317/5gqigwzjjv4b
Proceedings record: https://lrec.elra.info/lrec2026-main-919

## Decision

- OpenGloss v2.4 inflections: `high_priority_inflection_cross_check; row_level_validation_required; derivation_rows_review_only; no_vocabulary_import`.
- OpenGloss lexicon/WordNet-derived partition: preserve tier/source partition and WordNet notice; no independent corroboration claim.
- CommonMorph English (UK): `candidate_for_inflectional_cross_check; UK_variant_preservation_required; no_import_until_payload_audit`.

No raw dataset payloads or private review rows are included in this document. No changes were made to main or the live site.
