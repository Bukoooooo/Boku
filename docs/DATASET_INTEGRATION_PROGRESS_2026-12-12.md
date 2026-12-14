# Dataset integration progress

**Last updated:** 2026-12-14  
**Research branch:** `research/word-family-expansion-2026-12-09`  
**Overall progress:** **70%**  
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
| 2. Inspect all three datasets and documentation | MorphyNet, Fixie and all 364,153 declared MorphoSeg rows inspected; v7 revision and split manifest verified | 95% |
| 3. Audit licensing and attribution | Declared licences and attribution requirements recorded; combined-release compatibility review remains | 70% |
| 4. Analyse formats, coverage, quality and limitations | MorphyNet, Fixie and MorphoSeg profiled; Parquet quality, label and alignment anomalies quantified | 80% |
| 5. Compare with Boku vocabulary, families and morphology data | MorphyNet exact join complete; MorphoSeg exact vocabulary and curated-family joins complete; Fixie/MorphoSeg cross-source comparison and Boku joins complete | 90% |
| 6. Identify overlap, missing data, conflicts and unsupported relations | 578 Boku three-source rows and 34 curated-family conflicts categorized into provisional coverage, allomorphy, boundary, and reanalysis queues | 86% |
| 7. Design safe combination and deduplication | MorphoSeg assertions and Fixie/MorphoSeg comparison sidecars preserve raw rows and shared lineage; conflict resolution rules remain pending | 65% |
| 8. Preserve attribution and evidence per relationship | Both sources pinned to revisions and verified hashes; Fixie/MorphoSeg comparisons retain row IDs, licensing and lineage | 90% |
| 9. Produce integration plan and validation pipeline | Research-only MorphoSeg Parquet validator, Boku overlap audit, unit tests and isolated Actions workflow added; execution pending | 50% |
| 10. Keep uncertain relationships in review queue | 3,441 MorphyNet rows, 9,440 MorphoSeg assertions, 578 Boku cross-source conflicts and 34 family conflicts remain unreviewed; 34 family conflicts have provisional triage labels | 68% |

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

## 2026-12-14: MorphoSeg full row-level integration milestone

- Completed a pinned v7 parse of all 364,153 declared rows across train (291,315), validation (36,417), and test (36,421). All three SHA-256 hashes and row counts passed. The unlisted extra `val` file remains excluded.
- Exact normalized vocabulary join: 8,687 of 10,865 Boku forms found (79.95%); 2,178 not found. The matched rows comprise 9,440 source assertions.
- Curated family comparison: 155 of 188 active family forms found (82.45%) across 40 groups; 33 missing forms are stored in `data/research/morphoseg_boku_curated_family_missing_forms_2026-12-14.json`.
- Corrected capitalization-only duplicate handling: zero structurally distinct competing segmentations; 683 capitalization-only variant groups; 11 exact duplicate rows.
- Source-quality scan: all 364,153 `segment_roles` values are null; `segment_pos` contains segment-role labels rather than lexical POS; 20 rows have a segment_pos/segments length mismatch and 969 have an original_segments/segments length mismatch. In Boku-matched rows, one record has each mismatch.
- All 9,440 Boku-matched records were exported as source-attributed segmentation assertions and passed `schemas/dataset-morphology-source-assertion.schema.json` validation. All remain unreviewed and unresolved; no derivational edges are inferred.
- Persistent outputs: `data/research/morphoseg_boku_overlap_summary_2026-12-14.json`, `data/research/morphoseg_boku_curated_family_missing_forms_2026-12-14.json`, and `docs/MORPHOSEG_BOKU_INTEGRATION_AUDIT_2026-12-14.md`.
- CI: workflow run `49215357358` passed unit tests, pinned downloads, data audit and schema validation. Artifact ID `16717624782`.
- Overall dataset-integration progress: 56%.

## Updated next checkpoint

Compare MorphoSeg against Fixie at word and segmentation level, retaining the declared upstream lineage and avoiding double-counting correlated evidence. Then review the 33 curated-family coverage gaps and the source alignment anomalies. No production import is authorized.


## 2026-12-14: Fixie–MorphoSeg cross-source comparison milestone

- Pinned the public Fixie segmentation CSV to revision `fd619a80317b66db947ca4a2b86b62dcb657c1ea`. Its SHA-256 exactly matches the uploaded file hash in the source manifest; 8,740 rows and 8,740 unique forms verified.
- Compared 8,740 Fixie forms against MorphoSeg: 7,566 unique word overlaps (86.57%), 1,174 Fixie forms with no MorphoSeg match.
- Underlying morpheme sequence and segment-role comparisons: 5,832 both agree; 796 roles agree but underlying sequence differs; 36 underlying agree but roles differ/unknown; 900 neither agree; 2 incomplete MorphoSeg alignments.
- Boku-specific: 2,840 Fixie forms in Boku vocabulary; 2,412 present in all three sources; 1,834 have both underlying and role agreement; 578 remain in a Boku-specific review queue.
- Curated families: 107 active forms occur in Fixie; 73 agree with MorphoSeg on both dimensions; 34 are in a curated-family conflict queue (10 no MorphoSeg match, 8 role-only agreement, 16 neither).
- Source lineage is correlated: Fixie is MorphyNet-derived and MorphyNet was extracted from English Wiktionary; MorphoSeg is also Wiktionary-derived. Do not count agreement as independent corroboration.
- Persistent outputs: `data/research/fixie_morphoseg_overlap_summary_2026-12-14.json`, `data/research/fixie_morphoseg_curated_family_conflicts_2026-12-14.json`, and `docs/FIXIE_MORPHOSEG_CROSS_SOURCE_AUDIT_2026-12-14.md`.
- CI run `49216074065` passed unit tests, pinned source downloads, exact Fixie hash validation, full comparisons and artifact upload. Artifact ID `16718417662`.
- Overall dataset-integration progress: 59%.

## Updated next checkpoint

Review the 34 curated-family conflicts first, then triage the remaining 578 Boku three-source records by disagreement cause. Distinguish spelling/allomorph differences, segmentation depth, historical analyses, and missing source coverage. No production import or graph-edge approval.


## 2026-12-14: Curated-family conflict triage checkpoint

- Categorized all 34 Fixie/MorphoSeg curated-family conflicts without approving either source:
  - 10 source coverage gaps;
  - 8 orthographic/allomorphic form differences;
  - 2 boundary-encoding or atomic-base cases;
  - 1 suffix decomposition difference;
  - 8 base-versus-affix boundary differences;
  - 1 prefix-versus-atomic-base difference;
  - 4 prefix/root reanalysis cases.
- Each record retains Fixie and MorphoSeg sequences, its curated family base, a short rationale, and `needs_review` status.
- Persistent triage file: `data/research/fixie_morphoseg_curated_family_conflict_triage_2026-12-14.json`.
- The triage labels are provisional routing aids, not linguistic decisions. All 34 remain unreviewed and production-ineligible.
- Overall dataset-integration progress: 60%.

## Updated next checkpoint

Review the 8 allomorph/spelling cases and 8 base-versus-affix cases against independent lexical evidence, then inspect the 4 prefix/root reanalyses and 2 underscore boundary cases. Continue to keep source-coverage gaps separate from disagreements.


## 2026-12-14: Independent evidence added to priority conflict triage

- Reviewed the 8 role-agreement / underlying-form differences against external lexical and spelling references.
- Cambridge spelling guidance supports treating `-d` after final silent `e` as the surface spelling of the regular `-ed` past-tense suffix for `activated`, `educated`, and `moved`.
- NSW morphology guidance and the OCR spelling guide support `-sion` as a related nominalizing suffix form in `decide → decision`.
- Etymonline and Wiktionary derive `employment` from `employ + -ment`; Etymonline treats `employe` separately as a noun from French `employé`. This flags MorphoSeg's `employe` token as a probable source-form anomaly.
- Etymonline derives `strengthen` from `strength + -en`; MorphoSeg's `strong_th` remains an unresolved source encoding.
- Source references and per-word evidence notes are attached to the triage JSON. All records remain `needs_review`.
- Overall dataset-integration progress: 61%.


## 2026-12-14: External evidence for boundary and reanalysis cases

- Added independent lexical/spelling evidence for the 8 base-versus-affix and 4 prefix/root reanalysis groups.
- Confirmed support for `depend + -ent`, `differ + -ent`, `possible + -ity`, `train + -ing`, and the irregular/inflectional classification of `known` and `varied`.
- Clarified that `information`/`informed` and `irresponsible`/`responsibility` can be represented at immediate English and deeper etymological levels; avoid flattening those into one edge.
- `usage` and `variation` remain unresolved as immediate English derivations despite historical relationships to `use` and `vary`.
- Evidence URLs and per-word notes are stored in the conflict-triage JSON. All records remain unreviewed.
- Overall dataset-integration progress: 62%.


## 2026-12-14: MorphoSeg underscore-encoding audit

- Added source-wide counting and a unit test to ensure underscore-bearing `original_segments` tokens are preserved literally and never split automatically.
- The completed audit found 7,448 rows with underscore-bearing original segments; 209 Boku-matched forms are affected.
- Common tokens include `gen_ese_is`, `act_ion`, `see_th`, `strong_th`, `ad_opt`, `ad_rest`, and `grow_th`.
- The public dataset card does not define underscore semantics. Treat them as opaque source encoding until upstream documentation or record-level context resolves the convention.
- All 9,440 source assertions remain schema-valid; underscore-bearing records include an explicit review note.
- CI run `49216691217` passed; artifact ID `16718827931`.
- Overall dataset-integration progress: 63%.


## 2026-12-14: Boku three-source metadata-gap separation

- Refined the 578-row Boku Fixie/MorphoSeg queue into 563 substantive cross-source conflicts and 15 incomplete role-metadata records (14 partially labelled, one with no usable role labels).
- The 15 are no longer counted as linguistic disagreements. The remaining substantive queue consists of 219 role-agreement / underlying-form differences and 344 cases where neither sequence nor roles agree.
- Dataset-wide, 5,560 `segment_pos` elements are null across 4,554 rows; among Boku-matched MorphoSeg rows, 91 null elements occur across 78 rows.
- All 578 queue records are from `wiki_morph` with no subcategory override; synthetic-boundary/compound-override labels do not explain these conflicts.
- Added automated tests for partial role metadata and corrected the true-conflict count.
- CI run `49217081582` passed; artifact ID `16718439448`.
- Overall dataset-integration progress: 64%.


## 2026-12-14: Automated Boku conflict-cause classification

- Added reproducible cause labels for the 578-row Boku three-source review queue:
  - 163 suffix-form/allomorph differences;
  - 41 underscore-encoding cases;
  - 12 root-form/allomorph differences;
  - 9 mixed token differences;
  - 1 hyphen-marker-only difference;
  - 308 segmentation-depth differences;
  - 29 same-segment-count structural differences;
  - 15 role-metadata gaps (not linguistic conflicts).
- The 34 curated-family conflicts classify as 10 coverage gaps, 14 segmentation-depth differences, 4 suffix-form/allomorph differences, 2 root-form/allomorph differences, and 4 underscore-encoding cases.
- All 578 queue records originate from `wiki_morph` with no `subcategory` override.
- Persistent summary: `data/research/fixie_morphoseg_boku_conflict_cause_summary_2026-12-14.json`.
- CI run `49217572874` passed tests, source hash verification and full audit; artifact ID `16719776476`.
- Overall dataset-integration progress: 65%.


## 2026-12-14: Evidence-based disposition of 34 curated-family conflicts

- Added per-word provisional dispositions for all 34 curated-family records, combining source comparison with external spelling and etymological references.
- 10 are source-coverage gaps; 4 are likely surface/allomorph conventions; 2 likely MorphoSeg source-form anomalies (`employment`, `unemployment`); 4 remain unresolved underscore encodings; 14 involve segmentation depth, prefix/root decomposition, or inflection/nominalization boundaries.
- Examples resolved at the analysis level: `activation` has compatible decomposition depths; `information` and `responsibility` have immediate English bases plus deeper historical analyses; `known` and `varied` are inflectional, not derivational.
- `usage` and `variation` remain unresolved as direct modern English derivations.
- Persistent file: `data/research/fixie_morphoseg_curated_family_review_dispositions_2026-12-14.json`.
- All records remain `needs_review`; no automatic family or graph edge approval.
- Overall dataset-integration progress: 66%.


## 2026-12-14: Independent evidence for root and mixed-token conflicts

- Reviewed 21 Boku root-form and mixed-token disagreements against external etymological references.
- Seven analyses are better supported by MorphoSeg, seven by Fixie, two (broker/brokerage) are suspect in both sources, four are compatible prefix allomorphs, and one (designation) remains unresolved.
- Key findings: broker is borrowed from Anglo-French brocour, so neither broke nor brook is an acceptable root; brokerage is broker + -age. Employment is employ + -ment. Bureaucracy is bureau + -cracy. Handling and wrestling derive from handle and wrestle, respectively.
- Persistent review file: `data/research/fixie_morphoseg_boku_root_mixed_review_2026-12-14.json`.
- All records remain review-only; no production import or edge approval.
- Overall dataset-integration progress: 67%.


## 2026-12-14: Suffix-form conflict review

- Reviewed all 163 role-agreement / underlying-suffix differences:
  - 148 are `-ed` versus `-d` after final silent e;
  - 9 are `-ion` versus `-sion`;
  - 3 are plural `-s` versus `-ies`;
  - 3 are other cases: `consumption`, `factual`, and `reflection`.
- The first 160 are consistent with standard spelling/allomorph conventions; they are not distinct family relationships.
- Independent references support MorphoSeg's `-tion` in `consumption`, Fixie's `-ual` in `factual`, and MorphoSeg's `-ion` in `reflection`.
- Persistent evidence file: `data/research/fixie_morphoseg_suffix_difference_review_2026-12-14.json`.
- No source rows or production data changed; all candidates remain review-only.
- Overall dataset-integration progress: 68%.


## 2026-12-14: Segmentation-depth review checkpoint

- Analyzed the 344 structural Boku cases:
  - 7 contain underscore-bearing source tokens;
  - 29 have the same segment count but different boundaries/roles;
  - 308 have different segment counts.
- Of the 308 count differences: 163 are Fixie multi-morpheme versus MorphoSeg single Base; 91 have more MorphoSeg segments; 54 have fewer MorphoSeg segments but more than one.
- Preserved exact segment-count pair distributions and representative examples in `data/research/fixie_morphoseg_boku_segmentation_depth_review_2026-12-14.json`.
- These patterns identify different analysis granularity; they do not establish which source is correct or create a derivational relation.
- Overall dataset-integration progress: 69%.


## 2026-12-14: Review-queue terminology refinement

- Renamed the 563 non-metadata review items as **review cases**, not "true conflicts". The queue includes orthographic/allomorphic differences and compatible segmentation-depth differences, so the stronger term would overstate the evidence.
- 15 records are pure role-metadata gaps; two additional records (`accused`, `democracy`) have partial role labels plus sequence/boundary differences and remain review items.
- Updated the audit output field names and tests accordingly.


## 2026-12-14: Same-count structural review checkpoint

- Triaged all 29 same-segment-count structural differences:
  - 12 compound-versus-prefix boundary cases;
  - 10 Greek combining-form or deeper-analysis cases;
  - 3 -man compound-versus-suffix cases;
  - 3 trans- prefix-versus-base role cases;
  - 1 partial-role-metadata plus inflectional-allomorph case (`accused`).
- Per-word rationales are stored in `data/research/fixie_morphoseg_boku_same_count_review_2026-12-14.json`.
- These remain provisional structural classifications; no family edge or source annotation is approved.
- Overall dataset-integration progress: 70%.
