# Dataset integration progress

**Last updated:** 2026-12-12  
**Research branch:** `research/word-family-expansion-2026-12-09`  
**Overall progress:** **52%**  
**Mode:** Dataset integration; manual word-family expansion is paused.

## Direction change and preservation

- Manual individual-family investigations are no longer the active work queue.
- Existing family audits, source notes, evidence ledgers, graph outputs, and human-review decisions are preserved in the branch.
- The legacy word-family generator workflow has been changed to manual dispatch only, so ordinary research-document pushes will not automatically restart it.
- Run #1298 was already in progress when the direction changed. Its latest active step is now `Audit named word-family coverage and cluster boundaries` (49 steps completed, 11 pending), so the pre-existing run has reached manual family investigation. The available GitHub connection has no workflow-cancel action; the run cannot be stopped from this chat. The workflow's push trigger is disabled, so no further automatic runs will start. The available GitHub connection exposes workflow status and logs but no cancellation action. It has not been deleted or overwritten. No further manual family runs will be started.
- `main` remains unchanged. All new research remains on `research/word-family-expansion-2026-12-09`.

## Task tracker

| Task | Status | Progress |
|---|---|---:|
| 1. Pause manual family investigations and preserve findings | Automatic push trigger paused; one pre-existing run remains in progress | 90% |
| 2. Inspect all three datasets and documentation | MorphyNet and Fixie inspected; MorphoSeg pinned revision, split schema and row-level audit pipeline prepared; full Parquet execution pending | 85% |
| 3. Audit licensing and attribution | Declared licences and attribution requirements recorded; combined-release compatibility review remains | 70% |
| 4. Analyse formats, coverage, quality and limitations | MorphyNet and Fixie profiled; MorphoSeg pinned schema and reproducible Parquet audit implemented; row-level results pending | 68% |
| 5. Compare with Boku vocabulary, families and morphology data | MorphyNet exact join complete; Fixie comparison complete in part; MorphoSeg-to-Boku audit code and export pipeline prepared, execution pending | 72% |
| 6. Identify overlap, missing data, conflicts and unsupported relations | MorphyNet anomalies and Fixie/MorphyNet class conflicts recorded; MorphoSeg source-quality flags recorded, row-level cross-source comparisons pending | 60% |
| 7. Design safe combination and deduplication | Initial normalized model and merge rules drafted; row-preserving candidate sidecar generated | 45% |
| 8. Preserve attribution and evidence per relationship | Source manifest and row-level source provenance committed; Fixie/MorphoSeg row IDs pending | 60% |
| 9. Produce integration plan and validation pipeline | Research-only MorphoSeg Parquet validator, Boku overlap audit, unit tests and isolated Actions workflow added; execution pending | 50% |
| 10. Keep uncertain relationships in review queue | 3,441 MorphyNet candidate rows stored as unreviewed; 571 Boku coverage gaps stored separately | 35% |

## Completed findings

- Additional MorphyNet quality scan found 18 blank-base rows, 4 self-edges, 32 reverse-pair collisions, 600 pair groups with multiple affix labels, and 1,609 pair groups with multiple POS paths. A machine-readable summary is stored at `data/research/morphynet_source_quality_summary_2026-12-12.json`. These are explicit review flags; no rows were deleted.

- MorphyNet uploaded TSV: 225,131 rows; six fields; 2,189 additional rows repeat base/derived pairs with alternative recorded analyses.
- MorphyNet-to-Boku exact case-insensitive coverage: 10,294 of 10,865 Boku vocabulary words appear as a source or target form; 571 are not found.
- 3,441 MorphyNet rows have both endpoints in active Boku vocabulary; these represent 3,214 normalized word pairs, with 215 pair groups carrying multiple recorded analyses. A separate 234-group conflict queue also flags self-edges, unknown POS, and reverse-pair collisions. All remain unreviewed.
- 207 rows connect two curated family members across any groups; 132 rows connect members of the same curated group. These counts are not approvals.
- Added `schemas/dataset-morphology-source-assertion.schema.json` as a research-only draft schema for directed relation, segmentation, and affix-gloss assertions with source hashes and review status.
- Added `data/research/dataset_integration_case_studies_2026-12-12.json` with source-row-linked examples for layered derivation, inflection, spelling alternation, and the separation conflict.
- Added `data/research/morphynet_boku_candidate_edges_2026-12-12.json` with all 3,441 raw candidate rows and explicit review flags, `data/research/morphynet_boku_conflict_review_queue_2026-12-12.json` with 234 flagged pair groups, and `data/research/boku_words_not_covered_by_morphynet_2026-12-12.json` with 571 uncovered Boku words.
- 244 of the 254 unique curated family forms appear somewhere in MorphyNet.
- Fixie segmentation CSV: 8,740 unique word forms; affix CSV: 171 sense/class records and 152 distinct labels; compact lexicon: 8,740 analyzed words, 18,280 known words without complex analyses, and 2,195 known words whose analyses are not shipped.
- Fixie is derived from MorphyNet and cannot be treated as independent confirmation of MorphyNet-derived relations.
- MorphoSeg current upstream metadata describes 364,153 examples, but the README body still reports the earlier 275,836-example split. The uploaded archive contains an extra `val` Parquet file not declared by current metadata.
- All three resources declare CC BY-SA 3.0; attribution and share-alike obligations must be preserved. Boku's overall data licence remains a separate unresolved issue.

## Blocking items

1. Install/use a Parquet-capable environment to inspect all MorphoSeg rows and identify the unlisted extra val file.
2. Reconcile the exact MorphoSeg version, split manifest, and dataset-card mismatch.
3. Perform exact word-level and relation-level joins for Fixie and MorphoSeg against Boku.
4. Separate true independent evidence from shared Wiktionary/MorphyNet lineage.
5. Implement the research-only normalized tables, source manifests, conflict reports, and review queues, extending the existing directed graph schema rather than replacing it.

## Next checkpoint

Complete MorphoSeg row-level parsing and cross-dataset overlap analysis before any candidate edge export. No production import is authorized by this progress report.


## 2026-12-14: MorphoSeg row-level audit pipeline prepared

- Pinned the public MorphoSeg English v7 dataset revision to `b09130939d0e3fa453e50e80617f9383a0e6fd29`, matching the three declared train/validation/test Parquet file hashes already recorded in the source manifest.
- Confirmed the seven-column row schema: `word`, `segments`, `segment_roles`, `segment_pos`, `original_segments`, `source`, and `subcategory`. The dataset card states that sense context is stripped and historical/etymological analyses may occur; therefore segmentations cannot be treated as direct derivational edges without separate evidence.
- Added `scripts/audit_morphoseg_boku_overlap.py`. It verifies exact SHA-256 hashes and expected row counts, parses only the declared train/validation/test splits, joins normalized word forms to Boku's `vocabulary.json`, preserves raw matched records, and isolates competing analyses for review.
- Added unit tests for Unicode/case normalization, raw segmentation preservation, competing-analysis quarantine, and exclusion of non-Boku forms.
- Added a separate `.github/workflows/morphoseg-dataset-integration.yml` that installs pinned `pyarrow==19.0.1`, runs the tests, downloads the exact pinned Parquet files, performs the audit, and uploads research-only outputs. It does not invoke or alter the legacy word-family workflow.
- The unlisted `val-00000-of-00001.parquet` remains excluded. No segmentations are converted into derivation edges; no vocabulary, metadata, family membership, learner-facing data, production graph, or `main` content is changed.
- The workflow is enabled. A new run has not yet been observed in the available Actions run listing, so Parquet row-level metrics and CI test results remain pending. Do not mark this task complete until a successful artifact is inspected.
- Overall dataset-integration progress: 52%.