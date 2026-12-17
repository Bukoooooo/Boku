# OpenGloss and Open English WordNet reconciliation

**Status:** research-only. No production vocabulary or family records were changed.

## Pinned sources

- OpenGloss v1.3: `mjbommar/opengloss-v1.3-dictionary`, revision `23e762f81d82e860e6fac1421b377d1688dda9c1`. Declared CC BY 4.0. Synthetic LLM-generated lexical content; definitions and relations require review.
- Open English WordNet 2025: private mirror `Gwizdo/Boku-Datasets`, revision `7251b0194967b607fb8126efce2d09b7c068e7ca`, directory `Open-English-WordNet/`. Inspection covered 27 lexical-entry shards and 45 synset/POS shards. Retain OEWN and Princeton WordNet attribution under CC BY 4.0.
- MorphyNet: same pinned private mirror, derivational TSV used for normalized pair-overlap and typed directed comparisons. MorphyNet POS abbreviations are normalized to the same full labels used by OpenGloss before typed comparisons.

## OpenGloss extraction baseline

Boku baseline at audit time: 10,927 vocabulary words, 40 curated family groups, and 254 unique words across those groups.

Across 205,988 OpenGloss records:

- 118,684 unique new single-word headword candidates after the simple-word and lexeme-kind filters.
- 118,683 candidates have at least one extractable definition and supported POS.
- 95,106 distinct inflection forms were kept separate from headwords.
- 72,136 records contain derivation candidates.
- 193,112 unique OpenGloss derivation pairs were extracted.
- 16,945 new candidate words have an OpenGloss derivation candidate to an existing Boku vocabulary word.
- 343 new candidate words have an OpenGloss derivation candidate to a curated family word.
- 4,703 new candidate words have an OpenGloss derivation pair to an existing Boku vocabulary word that also appears in pinned MorphyNet (normalized, undirected pair overlap).
- 106 new candidate words have such a MorphyNet-shared derivation pair to a curated family word (normalized, undirected pair overlap).

The 118,683 definition/POS count is a structural extraction result, not a quality approval. The single remaining candidate has a definition but no supported POS. Multi-word and nonstandard forms are excluded from the new-headword count.

## Strict typed derivation comparison

The audit compares explicit OpenGloss derivation edges with MorphyNet's directed source/target words and POS labels. Exact-direction matches are kept separate from matches found only after reversing both endpoints and POS.

| Strict typed evidence | Existing Boku vocabulary | Curated family words |
|---|---:|---:|
| Exact direction and endpoint POS, candidate-word count | 511 | 19 |
| Reverse direction and endpoint POS, candidate-word count | 3,157 | 93 |
| Explicit matching typed edge count, exact direction | 557 | 20 |
| Explicit matching typed edge count, reverse direction | 3,181 | 94 |

The candidate-word count and typed-edge count are different measures: one candidate may participate in multiple matching edges. Reverse-direction matches are not silently treated as exact-direction matches. Only explicit typed edges with usable POS are counted; a missing match is not evidence against a derivation. These are dataset corroboration signals, not proof of valid lexical relationships. MorphyNet and UniMorph share upstream lineage, and OpenGloss is synthetic.

## OEWN lexical coverage cross-check

The regular OEWN edition covers nouns, verbs, adjectives, and adverbs. The cross-check therefore used 118,459 new OpenGloss candidates with at least one of those four POS categories.

- 44,473 candidates (37.54%) occur as OEWN headwords.
- 44,215 candidates (37.33% of the denominator) have an exact POS match in OEWN.
- All 44,473 headword matches have at least one linked OEWN synset with a non-empty gloss.
- 73,986 candidates were not found in OEWN. This is a coverage gap, not evidence that they are invalid.
- 10,801 candidates share at least one OEWN synset with an existing Boku vocabulary word. This is semantic/synset overlap, not derivational family evidence.

### OEWN overlap with MorphyNet-shared derivation candidates

The undirected-pair cross-check identified:

- 4,700 candidates with an OpenGloss derivation pair to an existing Boku word that also occurs in MorphyNet.
- 3,794 of those are OEWN headwords; 3,786 also have an exact OEWN POS match.
- 101 have an OpenGloss derivation pair to a curated Boku family word that also occurs in MorphyNet.
- 92 of those are OEWN headwords; 90 also have an exact OEWN POS match.

These are higher-priority research candidates, not approved family links. The inspected OEWN entry/synset structure does not provide a direct derivational family relation field, so no family links are inferred from synonyms, hypernyms, or other semantic relations.

## OpenGloss definition-to-OEWN gloss screening

The aggregate-only screen compared OpenGloss definitions of the 118,459 new candidates in OEWN's four-POS scope against linked OEWN synset glosses for the same normalized headword and matching POS.

- 44,215 candidates had an exact OEWN POS match and could be compared.
- 18,641 candidates had a best informative-token Jaccard overlap of at least 0.25.
- 18,162 had a best overlap from 0.10 to below 0.25.
- 7,412 scored below 0.10 or had no comparable informative gloss tokens.
- 44,103 had multiple OpenGloss definitions; 44,110 had multiple OEWN gloss comparisons.
- 27,215 had at least one very short OpenGloss definition (fewer than three informative tokens).

These bands are triage signals only. The screen takes the best overlap across all definitions and matching-POS OEWN glosses, so it can hide sense mismatch. Token overlap can be low for valid paraphrases or high for definitions that share words but differ in meaning. It does not validate definitions and is not a replacement for human review.

### Combined definition and derivation prioritization

The latest successful quality-screen run adds exact-direction and reverse-direction typed morphology results, alongside the broader undirected pair overlap:

| Derivation evidence to… | Matching mode | Exact OEWN POS | Also with token overlap >= 0.25 |
|---|---|---:|---:|
| Existing Boku vocabulary | Undirected MorphyNet-shared pair | 3,786 | 1,822 |
| Existing Boku vocabulary | Exact-direction typed match | 496 | 256 |
| Existing Boku vocabulary | Reverse-direction typed match | 2,579 | 1,264 |
| Curated family word | Undirected MorphyNet-shared pair | 72 | 41 |
| Curated family word | Exact-direction typed match | 42 | 29 |
| Curated family word | Reverse-direction typed match | 84 | 51 |

These are prioritization counts only. The derivation comparison is still dataset corroboration, and the definition comparison is a weak token-overlap heuristic. The best score is selected across multiple definitions and glosses, which can conceal sense mismatch. None of these counts are approved words or family links.

## Ranked bulk review export

A separate research-only exporter, `research/datasets/export_opengloss_review_candidates.py`, now prepares a ranked batch of 5,000 candidate records. The workflow is configured to publish it as the private GitHub Actions artifact `boku-opengloss-review-candidates-5000`, rather than committing lexical content into the repository.

Each JSONL record carries the candidate headword, available OpenGloss definitions, supported POS, OEWN exact-POS/gloss-screen indicators, and explicit derivation evidence to existing Boku vocabulary or curated family words. Exact-direction typed matches, reverse-direction typed matches, and undirected pair corroboration are labelled separately. Records remain `unreviewed_candidate_not_approved`; priority tiers only order review and do not certify correctness.

The batch is capped at 5,000 by default, with the full eligible pool retained as a larger research candidate set for later batches. The artifact includes source pins and attribution. It is not an import file for the live app.

## Quality and production boundary

- OpenGloss definitions are synthetic. The token-overlap screen provides weak triage evidence only, not semantic verification or sense alignment. A non-empty OEWN gloss is not a semantic equivalence check.
- OEWN headword presence and POS agreement corroborate lexical coverage, not full lexicographic validity.
- Inflections remain separate; no syllable counts are inferred.
- No raw words, definitions, examples, or source records are stored in the aggregate reports.
- No words or family links were imported into `main`, the live site, or production data. The bulk review export is a private, expiring workflow artifact only. All work remains on `research/dataset-integration-2026-12-12`.
