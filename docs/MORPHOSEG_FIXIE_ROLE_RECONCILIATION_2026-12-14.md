# MorphoSeg and Fixie role reconciliation audit

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Workflow: [Boku MorphoSeg Fixie role audit, run 49277262169](https://github.com/Bukoooooo/Boku/actions/runs/49277262169)  
Source snapshot: `Gwizdo/Boku-Datasets` at `7251b0194967b607fb8126efce2d09b7c068e7ca`

## Result

The audit completed successfully after adding a global, one-based Parquet row locator and regression tests. It compared Fixie segmentations against the three current official MorphoSeg splits for the current Boku target vocabulary and curated family words.

| Measure | Result |
|---|---:|
| Boku target words | 10,993 |
| Fixie target words | 2,871 |
| MorphoSeg target words | 8,795 |
| Shared target words | 2,443 |
| Fixie-only target words | 428 |
| MorphoSeg-only target words | 6,352 |
| Shared words with at least one exact surface segmentation | 1,429 |
| Shared words without an exact surface segmentation | 1,014 |
| Exact surface-segmentation pairs | 1,437 |
| Role-agreement pairs | 1,402 |
| Role-conflict pairs | 20 |
| Role-unresolved pairs | 15 |
| Locator/hash-only review queue items | 1,786 |

The review queue reasons are not mutually exclusive:
- 1,014 words: different surface segmentation for a shared target word.
- 685 words: multiple MorphoSeg analyses for a target word.
- 81 words: at least one missing MorphoSeg segment-role label.
- 20 exact-surface pairs: role conflicts.
- 15 exact-surface pairs: role alignment unresolved.
- 1 word: segment/role array length mismatch.

The 20 role-conflict pairs contain position-level disagreements: Fixie prefix → MorphoSeg root (15), Fixie suffix → MorphoSeg root (3), Fixie root → MorphoSeg suffix (3), and Fixie root → MorphoSeg prefix (2). A pair can contribute more than one position conflict, so these counts sum to more than 20.

## Interpretation and safeguards

- Exact surface segmentation is a prerequisite for direct role-by-role comparison in this audit. Different segmentations are queued for review, not forced into an alignment.
- Multiple analyses, missing role labels and length mismatches remain unresolved. No role was automatically selected.
- Fixie derives from MorphyNet. MorphyNet and MorphoSeg both have Wiktionary lineage. Agreement is useful for reconciliation but is not independent-source corroboration.
- The review queue contains hashed word identifiers, source row locators and source-record hashes; it does not export raw lexical forms or segmentation strings.
- These results do not authorize additions to Boku's vocabulary, word families or segmentation data.

## Traceability correction

The first implementation used the row index within each Arrow batch, which restarted at 1 for every batch. This could make a locator point to the wrong source row. The audit now increments a per-split batch offset and records a one-based global Parquet row number within that split. A pure helper was extracted to `research/datasets/morphoseg_audit_utils.py`, with regression tests for batch boundaries. The workflow runs those tests before downloading and comparing private source data.

The successful run records `morphoseg_row_locator_scheme: one_based_global_parquet_row_number_per_split`. The previous artifact generated before the helper refactor has the same aggregate counts, but the current successful artifact is the authoritative one for traceability.

## Reproducibility

- Workflow run: `49277262169`
- Head SHA: `d580ee22d1c980c65c46ddd3df3ab94b53fdce4f`
- Aggregate artifact: `boku-morphoseg-fixie-role-audit`
- Artifact ID: `16747055641`
- Artifact SHA-256: `7b4bcd316c6f8b69b6eeda287afac0143124d0f3872b380538e3966bf9cf0641`
- Test step: passed
- Private source audit: passed
- Public artifact: aggregate counts, hashed locators and schema only; no raw word or segmentation payloads.

## Next work

1. Review the 20 exact-surface role-conflict pairs and 15 unresolved pairs against their private source records.
2. Triage the 1,014 different-surface cases separately from direct role disagreements.
3. Resolve the 685 multi-analysis cases without assuming one analysis is canonical.
4. Complete the separate historical `val` provenance run and keep that file excluded from current train/validation/test.
5. Continue source-class licensing and attribution review. No licence state is upgraded by this audit.


## Focused source-bearing review packet published privately (2026-12-14)

A follow-up successful run [49278224688](https://github.com/Bukoooooo/Boku/actions/runs/49278224688) generated a focused packet containing the 20 exact-surface role-conflict pairs and 15 unresolved role-alignment pairs (35 review records total). Unlike the public aggregate queue, this private packet contains the word forms, segment arrays, role arrays, source row locators and record hashes needed for human comparison.

- Private repository: `Gwizdo/Boku-Datasets`
- Private branch: `research-morphoseg-fixie-role-review-2026-12-14`
- Immutable archive: `review-queues/morphoseg-fixie-role-review-2026-12-14-bd50175e168f.zip`
- Archive size: 5,609 bytes
- SHA-256: `c7efa416d38d52f1f83290192797cb457a4a4d79689bd6d955ae920703895d48`
- [Private Hugging Face publication commit](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/commit/e9b0accdb7f875cee0cb2753f19280a539f6d5f2)

The public GitHub artifact remains aggregate-only and does not contain these source-bearing rows. The packet includes attribution and licence notices for Fixie (CC BY-SA 3.0, DOI 10.5281/zenodo.24264741) and MorphoSeg (CC BY-SA 3.0, DOI 10.5281/zenodo.5172856). No role decisions are prefilled; all 35 remain `needs_human_review`. The 1,786-item hash/locator-only aggregate queue remains separate and is not itself a 1,786-row source-bearing public export.


## Pair-level decision workflow added and latest private packet published (2026-12-14)

The 35 records now carry stable pair IDs derived from the normalized word and both source-record hashes. A strict decision schema and validator were added:

- Schema: `research/datasets/morphoseg_role_review_decision_schema.json`
- Validator: `research/datasets/validate_morphoseg_role_review_decisions.py`
- Test suite: 9 tests covering current-packet membership, duplicate decisions, strict UTC timestamps, custom-role sequence length, required rationale/notes, unexpected payload fields, duplicate JSON keys and malformed value types.
- All validator, publisher and row-locator tests passed in [workflow 49278835896](https://github.com/Bukoooooo/Boku/actions/runs/49278835896).

The latest immutable packet supersedes the earlier 72a0 archive and includes the pair-level IDs and decision schema:
- Private branch: `research-morphoseg-fixie-role-review-2026-12-14`
- Path: `review-queues/morphoseg-fixie-role-review-2026-12-14-bff3d8fcd1b0.zip`
- 35 review pairs; 8,118 bytes
- SHA-256: `f94d4a7611af9cd3094c2a5d0f2d948e0cbc8dfab8648c9add17074b0ed3e27b`
- [Private publication commit](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/commit/df5b63a4a8b4b4ec2327daceb183f59d90d5b6ae)

The validator accepts one JSONL decision per pair, verifies that the pair ID belongs to the exact private packet, requires a pseudonymous reviewer reference and UTC-Z timestamp, and checks evidence/notes according to the disposition. Its output is aggregate-only. No decisions have been entered, no role was auto-resolved and no production data was modified.
