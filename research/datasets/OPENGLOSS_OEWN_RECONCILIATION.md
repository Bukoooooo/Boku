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

## Quality and production boundary

- OpenGloss definitions are synthetic and were not textually verified against OEWN glosses. A non-empty OEWN gloss is not a semantic equivalence check.
- POS agreement and headword presence are corroboration, not full lexicographic validation.
- Inflections remain separate; no syllable counts are inferred.
- No raw words, definitions, examples, or source records are stored in the aggregate reports.
- No words or family links were imported into `main`, the live site, or production data. All work remains on `research/dataset-integration-2026-12-12`.
