# OpenGloss and Open English WordNet reconciliation

**Status:** research-only. No production vocabulary or family records were changed.

## Pinned sources

- OpenGloss v1.3: `mjbommar/opengloss-v1.3-dictionary`, revision `23e762f81d82e860e6fac1421b377d1688dda9c1`. Declared CC BY 4.0. Synthetic LLM-generated lexical content; definitions and relations require review.
- Open English WordNet 2025: private mirror `Gwizdo/Boku-Datasets`, revision `7251b0194967b607fb8126efce2d09b7c068e7ca`, directory `Open-English-WordNet/`. The mirror stores individual JSON shards, not the originally expected ZIP. Inspection covered 27 lexical-entry shards and 45 synset/POS shards. Retain OEWN and Princeton WordNet attribution under CC BY 4.0.
- MorphyNet: same pinned private mirror, derivational TSV used for normalized pair-overlap comparison.

## OpenGloss extraction baseline

Boku baseline at audit time: 10,927 vocabulary words, 40 curated family groups, and 254 unique words across those groups.

Across 205,988 OpenGloss records:
- 118,684 unique new single-word headword candidates after the simple-word and lexeme-kind filters.
- 118,683 candidates have at least one extractable definition and supported POS.
- 95,106 distinct inflection forms were kept separate from headwords.
- 72,136 records contain derivation candidates.
- 193,112 unique OpenGloss derivation pairs were extracted.
- 4,723 new candidate words had an OpenGloss derivation pair to an existing Boku vocabulary word that also appeared in pinned MorphyNet.
- 106 new candidate words had such a MorphyNet-shared derivation pair to a curated family word.

The MorphyNet comparison is an exact normalized, undirected pair match. It does not compare relation direction or POS and is not proof that a pair is a valid derivation. MorphyNet and UniMorph share upstream lineage, and OpenGloss may share dictionary-derived sources.

## OEWN lexical coverage cross-check

The regular OEWN edition covers nouns, verbs, adjectives, and adverbs. The cross-check therefore used 118,459 new OpenGloss candidates with at least one of those four POS categories.

- 44,473 candidates (37.54%) occur as OEWN headwords.
- 44,215 candidates (37.33% of the denominator) have an exact POS match in OEWN.
- All 44,473 headword matches have at least one linked OEWN synset with a non-empty gloss.
- 73,986 candidates were not found in OEWN. This is a coverage gap, not evidence that they are invalid.
- 10,801 candidates share at least one OEWN synset with an existing Boku vocabulary word. This is semantic/synset overlap, not derivational family evidence.

### OEWN overlap with MorphyNet-shared derivation candidates

Of the candidates in the four-POS OEWN scope:
- 4,720 have an OpenGloss derivation pair to an existing Boku word that also occurs in MorphyNet.
- 3,808 of those are OEWN headwords; 3,800 also have an exact OEWN POS match.
- 101 have an OpenGloss derivation pair to a curated Boku family word that also occurs in MorphyNet.
- 92 of those are OEWN headwords; 90 also have an exact OEWN POS match.

These are higher-priority research candidates, not approved family links. OEWN headword/POS presence corroborates lexical coverage only. The inspected OEWN entry/synset structure does not provide a direct derivational family relation field, so no family links are inferred from synonyms, hypernyms, or other semantic relations.

### OpenGloss definition-to-OEWN gloss screening

A follow-up aggregate-only screen compared the OpenGloss definitions of the 118,459 new candidates in OEWN's four-POS scope against linked OEWN synset glosses for the same normalized headword and matching POS.

- 44,215 candidates had an exact OEWN POS match and could be compared.
- 18,641 candidates had a best informative-token Jaccard overlap of at least 0.25.
- 18,162 had a best overlap from 0.10 to below 0.25.
- 7,412 scored below 0.10 or had no comparable informative gloss tokens.
- 44,103 had multiple OpenGloss definitions; 44,110 had multiple OEWN gloss comparisons.
- 27,215 had at least one very short OpenGloss definition (fewer than three informative tokens).

These bands are triage signals only. The screen takes the best overlap across all definitions and matching-POS OEWN glosses, so it can hide sense mismatch. Token overlap can be low for valid paraphrases or high for definitions that share words but differ in meaning. It does not validate definitions and is not a replacement for human review.

#### Combined definition and derivation prioritization

The latest combined screen also intersects the definition-overlap bands with OpenGloss derivation pairs shared with MorphyNet:

- 3,800 candidates with a MorphyNet-shared derivation to existing Boku vocabulary have an exact OEWN POS match.
- **1,827** of those also have definition-to-gloss token overlap of at least 0.25.
- 72 candidates with a MorphyNet-shared derivation to an existing curated family word have an exact OEWN POS match.
- **41** of those also have token overlap of at least 0.25.

These are prioritization counts only. The derivation-pair comparison remains normalized and undirected, without direction or POS validation; the definition comparison is a weak token-overlap heuristic and does not establish sense equivalence. They are not approved words or family links. The full aggregate report is `opengloss-audit/opengloss-definition-quality-screen.json`.

## Quality and production boundary

- OpenGloss definitions are synthetic. The token-overlap screen provides weak triage evidence only, not semantic verification or sense alignment. A non-empty OEWN gloss is not a semantic equivalence check.
- POS agreement and headword presence are corroboration, not full lexicographic validation.
- Inflections remain separate; no syllable counts are inferred.
- No raw words, definitions, examples, or source records are stored in the aggregate reports.
- No words or family links were imported into `main`, the live site, or production data. All work remains on `research/dataset-integration-2026-12-12`.
