# MorphoSeg-to-Boku integration audit

**Date:** 2026-12-14  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only, no import  
**Dataset revision:** `b09130939d0e3fa453e50e80617f9383a0e6fd29`  
**Workflow:** [Run 49215357358](https://github.com/Bukoooooo/Boku/actions/runs/49215357358)

## Scope and reproducibility

Parsed the three declared MorphoSeg English v7 Parquet splits using pinned `pyarrow==19.0.1`. Every file passed the pinned SHA-256 check and declared row-count check.

| Split | Rows |
|---|---:|
| train | 291,315 |
| validation | 36,417 |
| test | 36,421 |
| **Total** | **364,153** |

The extra `val-00000-of-00001.parquet` file remains excluded because it is not declared in the pinned dataset card split manifest. The v7 dataset metadata lists 364,153 rows, while the README prose still describes an older 275,836-row version. The pinned split files and parsed row totals support the current metadata, not the stale prose.

## Boku vocabulary coverage

| Measure | Result |
|---|---:|
| Boku unique vocabulary forms | 10,865 |
| MorphoSeg unique word forms | 360,492 |
| Boku forms found | 8,687 |
| Boku forms not found | 2,178 |
| Vocabulary coverage | 79.95% |
| Matched source rows | 9,440 |
| Exact duplicate word/segmentation rows | 11 |
| Malformed source rows | 0 |

The 9,440 matched source rows have been exported as schema-valid, source-attributed segmentation assertions. They remain unreviewed. They are not derivational edges and do not imply an immediate lexical base.

## Curated-family coverage

The audit compared the 40 existing Boku family groups against MorphoSeg.

- 254 unique forms across the curated family groups.
- 188 forms are in Boku's active vocabulary.
- 155 of those 188 active family forms occur in MorphoSeg (82.45%).
- 33 active family forms are absent from MorphoSeg.

The missing forms are recorded in `data/research/morphoseg_boku_curated_family_missing_forms_2026-12-14.json`. Most of the gap is concentrated in the `separate` family (19 forms); other affected groups are `differ` (3), `vary` (3), `depend` (3), `apply` (2), `explain` (2), and `science` (1). Absence from this segmentation dataset is not evidence that a word or relationship is invalid.

## Source-quality findings

- The dataset's `segment_roles` field is null in all 364,153 rows.
- The field named `segment_pos` contains segment-role labels such as `Base`, `Prefix`, `Suffix`, `Infix`, and `Interfix`; it is not a lexical part-of-speech field. The raw label is preserved, and the audit maps only recognized labels into the schema's segment-role enum. `Interifix` and `None` are kept as unknown.
- 20 rows have a `segment_pos` length mismatch against `segments`; 969 rows have an `original_segments` length mismatch. The raw values are preserved, and missing aligned values are not guessed.
- 7,448 rows contain underscore-bearing `original_segments` tokens; 209 of the 8,687 Boku-matched forms have such a token. Common examples include `gen_ese_is` (211 rows), `act_ion` (136), `see_th` (111), and `strong_th` (45). The public dataset card does not define underscore semantics, so these tokens are retained literally and never split automatically.
- Within Boku-matched rows, one record (`fickle`) has a segment-role-label length mismatch and one (`mother`) has an original-segment length mismatch.
- The first pass identified 683 apparent alternative groups. Inspection showed all 683 differed only by capitalization. After case-normalizing the segment sequences, there are zero structurally distinct competing segmentation groups among Boku-matched forms. Capitalization variants are retained in their own sidecar, not misclassified as morphological ambiguity.
- Underscore-bearing `original_segments` are a separate source-encoding issue, not capitalization ambiguity. The dataset card gives no definition for the underscore; the audit preserves it as opaque source text.

## Assertion model and safeguards

Each matched source row is exported using `schemas/dataset-morphology-source-assertion.schema.json`, including:

- immutable source record ID, dataset revision, file hash, licence, attribution, and upstream lineage;
- raw source row, unchanged;
- ordered surface segments and aligned original segment strings;
- a conservative segment-role mapping;
- `review_status: unreviewed` and `analysis_type: unresolved`.

No derivation, inflection, compound, or immediate-base relation is inferred from segmentation alone. The dataset card warns that sense context is stripped and that some entries retain historical or etymological analyses. Fixie is downstream of MorphyNet, and MorphoSeg is also Wiktionary-derived, so shared source lineage must be considered before counting agreement as independent evidence.

## CI and artifact

- Unit tests: passed.
- Parquet download, SHA-256, and row-count checks: passed.
- Assertion schema validation: passed for all 9,440 matched rows.
- Research artifact: `boku-morphoseg-integration-audit`, artifact ID `16717624782`.
- No vocabulary, metadata, family membership, learner-facing data, production graph, or `main` content was changed.

## Next research steps

1. Compare the 9,440 MorphoSeg assertions against the Fixie segmentations at word and segment-sequence level, while marking their shared Wiktionary/MorphyNet lineage.
2. Inspect the 33 missing curated-family forms and distinguish source coverage gaps from genuine segmentation exclusions.
3. Audit the 20 segment-role length mismatches and 969 original-segment alignment mismatches without auto-correction.
4. Build a cross-source conflict queue for differing segmentations, role labels, affix allomorphs, and historical versus synchronic analyses.
5. Keep all outputs research-only until evidence and licensing review are complete.

**Decision boundary:** This audit expands the evidence base only. It does not approve any new Boku word, morphology annotation, family membership, or production graph edge.
