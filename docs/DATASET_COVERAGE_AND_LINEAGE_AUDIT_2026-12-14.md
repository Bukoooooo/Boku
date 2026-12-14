# Dataset Coverage and Lineage Audit (2026-12-14)

## Run and scope

- Workflow: [Boku private dataset integration audit #123](https://github.com/Bukoooooo/Boku/actions/runs/49279278350)
- Workflow conclusion: success
- Source revision: `Gwizdo/Boku-Datasets@7251b0194967b607fb8126efce2d09b7c068e7ca`
- Boku research-branch commit audited: `6f6aca50eadc0bb68d3b0bfb026c8545549e9468`
- Private collections: 8
- Files inventoried: 190
- Known payload size: 6,042,845,469 bytes (about 5.63 GiB)
- Data-file inspections: 96 across the collections; zero structural inspection errors.
- Public artifact: [aggregate audit artifact](https://github.com/Bukoooooo/Boku/actions/runs/49279278350/artifacts/16747388868), SHA-256 `5cead24cfdcca55b23f978a1ec8b9dc4a9fa7dfa4c0e18d3b033d3a8ad3d57a8`.
- Raw private payloads were not committed to GitHub or included in the artifact.

## Vocabulary and curated-family coverage

This coverage run intentionally defines the Boku vocabulary baseline from `vocabulary.json` only: **10,927 words**. It reports curated families separately as **254 unique words across 40 groups**. The separate MorphoSeg/Fixie role audit defines its target set as the union of vocabulary words **plus** all curated-family words from `word-families.json`, yielding **10,993 targets**. The 66-word difference is therefore a scope difference, not evidence of missing vocabulary or a stale count. Keep the denominators distinct: coverage percentages below refer to the 10,927 vocabulary-only set; the role audit includes family-only targets as well.

| Dataset view | Unique words | Boku overlap | Coverage of 10,927 | Curated-family overlap |
|---|---:|---:|---:|---:|
| CatVar | 74,097 | 10,514 | 96.22% | 233 / 254 |
| Fixie | 8,740 | 2,844 | 26.03% | 134 / 254 |
| Linguabase family | 1,414,313 | 10,927 | 100.00% | 254 / 254 |
| Linguabase vocabulary core | 395,225 | 10,829 | 99.10% | 244 / 254 |
| Linguabase vocabulary full | 1,927,707 | 10,927 | 100.00% | 254 / 254 |
| MorphoSeg current official splits | 360,498 | 8,733 | 79.92% | 217 / 254 |
| MorphoSeg historical val (separate) | 28,388 | 426 | 3.90% | 12 / 254 |
| MorphyNet | 258,466 | 10,342 | 94.65% | 244 / 254 |
| Open English WordNet | 127,311 | 10,204 | 93.38% | 236 / 254 |
| UniMorph derivation | 258,466 | 10,342 | 94.65% | 244 / 254 |
| UniMorph inflection | 578,293 | 9,986 | 91.39% | 209 / 254 |
| UniMorph segmentation | 575,485 | 9,984 | 91.37% | 209 / 254 |

CatVar prep-verb is a separate small view (261 unique words; 137 overlap with this Boku baseline). The table measures normalized word presence only. It does not certify POS, sense, morphology, family membership, learner suitability or licence clearance.

## Important source-lineage finding

The exact directed-pair comparison between MorphyNet and UniMorph English derivations found:

- MorphyNet: 222,639 unique directed pairs.
- UniMorph: 222,638 unique directed pairs.
- Shared: 222,638.
- MorphyNet-only: 1.
- UniMorph-only: 0.

Thus every UniMorph derivation pair in this pinned snapshot is also present in MorphyNet. These exports are not independent corroboration and their counts must never be added together. Pair identity also does not establish that relation labels, senses or linguistic analyses are equivalent.

## MorphoSeg split caution

The current official train/validation/test files are kept separate from the historical `val` file. The historical file overlaps the current train split on 21,828 unique words, with only 1,713 words having identical annotation sets and 20,115 having different annotation sets. It is not a clean holdout and must not be silently merged into the current validation split. Current official split identity and the separate historical file are documented in `docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md`.

## Licensing and distribution status

The audit found zero structural file-inspection errors, but that is not legal clearance. The source register continues to control integration status:

- Linguabase is recorded as CC0 1.0 and remains a candidate subject to data validation.
- MorphyNet, UniMorph, MorphoSeg and English-Morpheme-Segmentation remain review-required under their recorded CC BY-SA 3.0 terms.
- OEWN remains review-required under CC BY 4.0 plus underlying Princeton WordNet terms.
- CatVar remains blocked pending review of OSL 1.1 obligations, external deployment and embedded source rights.
- Etymology-DB's code/data licensing and upstream attribution remain separate questions; its pinned private mirror does not contain the full relation export.
- The separate raw `morph_candidates.json` source asset remains blocked pending source-level generator, input-lineage and rights evidence. The processed MorphoSeg licence does not clear this asset.

No data was imported, no relation was accepted, and no production file was changed.

## Next required work

1. Preserve the denominator distinction in future reports: 10,927 vocabulary-only words for coverage; 10,993 combined vocabulary-plus-family targets for the MorphoSeg/Fixie role audit.
2. Keep MorphyNet and UniMorph as a single lineage family for evidence weighting; do not count their shared relation rows as independent support.
3. Continue rights and human review gates before any candidate is approved for Boku.
4. Keep all source-bearing review payloads private and public reports aggregate-only.


## Source-register and mirror-status rerun (2026-12-14)

The complete private dataset inventory and coverage workflow was rerun after the file-level Linguabase mirror statuses and MorphyNet–CogNet provenance caveat were added to the source-license register. Workflow [49292362528](https://github.com/Bukoooooo/Boku/actions/runs/49292362528) completed successfully; all coverage, inventory, relation/split, source-license and upstream-integrity tests passed. Updated metadata-only artifact `16753957997` (52,182 bytes; SHA-256 `fe0ff9af465478edd45b49c7be9de843aa0c458a85848f5ae1d170414b0f579d`) was downloaded and inspected.

The rerun preserves the 10,927-word vocabulary-only baseline and confirms the exact Linguabase file classifications: `vocabulary.core.parquet` and `word_families.core.parquet` remain `neither_release_or_modified`; `word_families.full.parquet` remains `v1.1_only`. The audit confirms `raw_payloads_committed=false` and `raw_payloads_artifacted=false`. No private raw lexical payloads were included.
