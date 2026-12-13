# Dataset review queue triage and evidence notes

Snapshot: 2026-12-13  
Source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Branch: `research/dataset-integration-2026-12-12`

This document expands the locator/hash-only queue index using aggregate audit artifacts. It does not expose lexical forms, definitions, clues, segmentation strings or raw source rows. It classifies which findings are structurally deterministic and which still require private source review. Nothing here approves an assertion or authorizes a production import.

## 1. Linguabase duplicate payloads

The target-scoped duplicate payload audit covers seven tables. It reports 27,185 review rows, but this is not 27,185 unique words or unique conflicts.

| Table | Duplicate keys | Payload classification |
|---|---:|---|
| vocabulary | 1,307 | All 1,307 groups conflict in familiarity score/rank and core rank |
| associations | 1,307 | All 1,307 groups have differing ranked association lists |
| senses | 1,307 | 1,305 conflicting sense-label groups; 2 exact identical-payload groups |
| scores_labels | 1,307 | 1,284 scalar-conflict groups; 23 exact identical-payload groups |
| antonyms | 1,221 | 1,216 differing opposite-list groups; 5 exact identical-payload groups |
| sense_associations | 2,112 | All 2,112 groups have differing association lists |
| topics | 2,842 | Repeated (headword,sense) keys represent multiple topic-group records; preserve all 9,921 rows as distinct group candidates |

Exactly 30 duplicate-key groups (60 rows) are classified as identical payload copies in senses, scores_labels and antonyms. These can be recognized deterministically as byte/content-equivalent records for future processing, but their source locators and provenance should remain attached. This is not permission to delete source rows or change production data.

Conflicting payloads must not be resolved by selecting the first row, taking the union of lists, averaging scalar ratings, or choosing the highest score. For example, the association duplicate groups have a combined 31,020 shared list items and 192,148 union items across groups; these aggregate intersections do not identify which source list is correct. Topics are a special case: multiple rows with the same headword/sense may describe distinct topic groups, not duplicate records.

## 2. Linguabase semantic-table review

The latest semantic preview (run `49061474221`) contains 32,264 locator/hash-only review items, decomposed as follows:

| Review reason | Items |
|---|---:|
| Duplicate antonym keys with conflicting lists | 2,453 |
| Duplicate ranked association word keys | 2,639 |
| Duplicate sense payload word keys | 2,639 |
| Duplicate (word,sense) association keys | 4,255 |
| Duplicate association tokens within a row | 1,397 |
| Duplicate sense-association tokens within a row | 12 |
| Duplicate antonym tokens within a row | 6 |
| Sense labels absent from an unambiguous inventory | 4,214 |
| Sense inventory duplicated, label present in conflicting rows | 13,912 |
| Sense inventory duplicated, label absent from all rows | 649 |
| Self-antonym / self-association / self-sense-association | 88 |

The 4,214 unique-inventory sense-label mismatches are genuine unresolved mismatches under the current normalized matching rule. A further 14,561 sense-association rows are blocked by duplicated source sense inventories (13,912 labels present in conflicting rows; 649 absent from all rows); they must not be treated as proven mismatches. Do not join sense associations to a duplicated sense inventory until a source-aware resolution exists.

The updated core semantic preview emitted 3,781,826 schema-valid assertions with zero schema failures: 3,122,884 candidate-status assertions and 658,942 `insufficient_evidence` assertions. It preserved duplicate source-key rows and ambiguous/missing sense joins rather than dropping or promoting them. This validates adapter shape, not the truth of model-generated sense labels, associations, antonyms or ratings. Model-estimated ratings and ranks are not objective confidence scores.

## 3. Linguabase clue quality and tier selection

The clue audit checked all 26 clue columns in both core and full tiers. Every target word present in a tier has a main-meaning row; across the full target list, 10,893 words occur in both tiers, 99 occur only in full, and one occurs in neither tier.

| Metric | Core | Full |
|---|---:|---:|
| Target rows | 27,081 | 33,016 |
| Unique target words | 10,893 | 10,992 |
| Conflicting duplicate (word,meaning) keys | 1,528 | 5,952 |
| Identical duplicate (word,meaning) keys | 0 | 0 |
| Rows with no usable clue | 23 | 41 |
| Target words with no usable clue in any clue column within this tier | 13 | 13 |
| Rows with clue outliers | 17 | 27 |
| Outlier clue cells | 19 | 29 |
| Duplicate clue cells within a row | 1,560 | 2,164 |
| Review queue rows | 3,100 | 12,195 |

Tier coverage: 10,893 target words occur in both tiers; 99 occur only in full; one occurs in neither. Core is the lower-ambiguity tier by duplicate-key counts and remains the default; this does not prove its clues are more accurate. Full is an explicit exploratory tier, not an automatic additive upgrade. Both tiers contain conflicting duplicate (word,meaning) keys and must retain source-row identity.

The most extreme outlier is a full-tier clue cell with 5,522 characters and 758 words. Its text was not exported. It requires a private content, copyright, relevance and age-suitability review before any use. The core tier also has outliers, so choosing core does not eliminate content review. The content_rating and audience/sensitivity metadata are screening signals, not approval.

## 4. Fixie and MorphoSeg role reconciliation

The role audit found:

- Fixie: 2,871 target rows, one per target word, with no malformed or unaligned surface/underlying token rows.
- Official MorphoSeg splits: 9,550 target rows across 8,795 unique target words.
- MorphoSeg: 81 rows with missing role labels (94 missing role cells) and one segment/role length mismatch.
- 2,443 target words occur in both sources; 1,429 have an exact surface segmentation match and 1,014 have different surface segmentations.
- Among exact surface matches: 1,402 role agreements, 20 role conflicts and 15 unresolved alignments.
- 685 MorphoSeg target words have multiple analyses.

The queue contains 1,786 unique review items. Reason counts are overlapping, not additive: 1,014 differing surface segmentations, 685 multiple analyses, 81 missing-role rows, 20 role conflicts, 15 unresolved alignments and one role-length mismatch (1,816 reason occurrences across the 1,786 items). Multiple analyses and different segmentations are not necessarily errors. Keep alternatives; do not choose one based only on frequency. Fixie derives from MorphyNet, and MorphoSeg and MorphyNet share Wiktionary lineage, so agreement is useful but not fully independent corroboration.

## 5. Extra MorphoSeg `val` file

The extra `val-00000-of-00001.parquet` file is excluded from the official train/validation/test inputs.

- 28,398 rows; only `word` and `segments` columns, unlike the seven-column official split schema.
- Only 2,115 exact (word,segments) rows overlap the union of official splits; 26,283 do not.
- 997 unique words are absent from all official splits.
- 25,272 unique words present in official splits have no exact segmentation match in the extra file.
- The README mentions a validation split generally but does not name this extra `val` filename.
- Dataset file-history metadata returned no last-commit IDs or dates for the tracked files.

This is not enough evidence to classify the file as an official release split. Its 26,283 non-overlapping rows are not automatically new valid examples; they may be alternate or lower-quality segmentations. Keep it excluded until upstream provenance is established.

## 6. General and Etymology-DB normalization

- General normalization: 2,758 review rows, comprising 2,639 duplicate core-definition rows, 117 duplicate full-fallback rows and two malformed UniMorph segmentation rows.
- Etymology-DB: 9,319 review rows, comprising 7,077 related English endpoints without a matching English subject record, 2,189 absent/inconsistent related-term IDs and 53 empty non-structural related terms.
- Etymology-DB upstream describes its parsed relations as not individually validated. Missing IDs and endpoint gaps must not be repaired by string similarity or guessed identifiers.

## 7. MorphyNet / UniMorph / Fixie derivation audit

The 4,606-item queue consists of 2,242 multi-analysis directed pairs; 2,359 Fixie class/conflict candidates (990 ambiguous without a MorphyNet match, 627 ambiguous with a match, 727 inflectional-only rows matching a MorphyNet derivation, and 15 derivational-only rows without a match); four MorphyNet self-edges; and one MorphyNet-only directed pair. Fixie is a segmentation resource derived from MorphyNet; UniMorph's derivation reformat shares the MorphyNet derivation lineage. Fixie role/class labels are reconciliation evidence, not derivation edges. Do not treat matching rows as independent votes or silently convert ambiguous affix classes to derivations.

## 8. Safe automated actions versus human-only decisions

Safe to automate in research tooling:
- exact source-row hash comparison and duplicate classification;
- preserve all row locators and attribution when exact duplicate payloads are grouped;
- count repeated assertions from the same source record separately from unique source records;
- preserve multiple analyses, candidate/review status, source POS and lineage;
- detect malformed schemas, missing fields, self-relations and exact sense-label mismatches;
- keep unsupported MorphoSeg files excluded;
- publish only aggregate metrics in public artifacts.

Not safe to automate without source review or owner/legal approval:
- choose among conflicting vocabulary scores, associations, senses, antonyms or topic groups;
- merge lists or infer missing senses/term IDs;
- choose one segmentation or role analysis when sources disagree;
- approve clue text, quotations, age suitability or sensitive content;
- reinterpret historical etymology as modern derivation;
- decide whether CC BY-SA 3.0 or OSL 1.1 material can be redistributed in Boku;
- approve or import any candidate edge into production.

All review queues remain unresolved. This is an explicit boundary, not a claim that the underlying source rows have been fully human-reviewed.


Lineage-count interpretation: graph metrics now use `distinct_lineage_group_count`, not an `independent_lineage_count`. A distinct lineage group is a provenance partition only. It does not establish statistical or historical independence when two datasets share an upstream corpus such as Wiktionary.


The expanded Hugging Face file-history audit for the extra MorphoSeg `val` file is documented separately in `docs/MORPHOSEG_EXTRA_VAL_PROVENANCE_AUDIT_2026-12-13.md`. All five tracked files share the same snapshot commit, so this does not resolve the extra file's official-release status.


The earlier core semantic baseline run 49054718821 emitted 3,122,884 assertions. It has been superseded for the duplicate-preservation policy by run 49061474221, which emitted 3,781,826 assertions (3,122,884 candidate; 658,942 insufficient-evidence), zero schema failures and 32,264 locator/hash-only review items. The first three assertion kinds contribute 3,713,793 graph-eligible semantic_relation assertions; sense-label assertions remain a separate resource. The updated artifact contains no raw lexical forms or payloads.


## 9. Linguabase definition duplicate classification

The dedicated hash-only audit passed in workflow run `49057441193` against pinned revision `7251b0194967b607fb8126efce2d09b7c068e7ca`. It refines the general normalization queue by comparing exact and normalized definition hashes without exporting lexical text.

| Tier | Target rows | Unique word keys | Duplicate word-key groups | Rows in duplicate groups | Excess rows | Exact repeated-definition groups | Multiple distinct-definition groups |
|---|---:|---:|---:|---:|---:|---:|---:|
| Core | 12,226 | 10,894 | 1,307 | 2,639 | 1,332 | 18 | 1,289 |
| Full fallback only | 159 | 99 | 57 | 117 | 60 | 0 | 57 |

- Core: 18 duplicate-key groups contain exact repeated definition text (18 excess rows). These can be recognized deterministically as exact duplicate payloads, while retaining every source locator and provenance record.
- Core: 1,289 groups contain multiple distinct normalized definition texts. These may be separate senses or alternative definitions, not necessarily errors. The source table has no sense key in this audit, so do not select, union or merge these definitions automatically.
- Full fallback: all 57 repeated word-key groups contain multiple distinct definitions. The updated normalizer preserves these rows as `insufficient_evidence` assertions; only the 42 full-only keys with one row are ordinary candidates.
- Normalization-equivalent variants (case/whitespace-only definition variants) were zero in both tiers. The artifact contains 1,364 duplicate-key groups and 2,756 row locators across core and full fallback, with only SHA-256 hashes and source locators; it has no word or definition text.
- The 99 full-only target words divide into 42 with exactly one row and 57 with multiple distinct definitions. The 42 unique full-only keys are ordinary fallback candidates; the 57 duplicate keys are retained as `insufficient_evidence` assertions.
- The 9,629 count is the number of keys with exactly one source row (9,587 core plus 42 full-only), not the total distinct target keys. All 10,993 target keys have at least one source definition row; 1,364 duplicate-key groups remain review-only, with 18 exact-repeat groups (36 rows) marked `unreviewed` and 1,346 multi-definition groups (2,720 rows) marked `insufficient_evidence`.

The workflow artifact is `linguabase-definition-duplicate-audit`; it contains aggregate metrics and a locator/hash-only queue, not word or definition text. This audit classifies duplicate patterns but does not decide whether multiple definitions are distinct senses or which text should be learner-facing.


## 12. Linguabase definition policy and preserved assertions

The dedicated hash-only audit (run 49057441193) shows that the general normalizer's duplicate-word policy is withholding mostly multi-definition rows, not exact duplicate copies.

| Tier | Target rows | Target word keys | Duplicate word keys | Duplicate rows | Same definition repeated | Multiple distinct definitions | Normalization-equivalent variants |
|---|---:|---:|---:|---:|---:|---:|---:|
| Core | 12,226 | 10,894 | 1,307 | 2,639 | 18 groups | 1,289 groups / 2,603 rows | 0 |
| Full fallback | 159 | 99 | 57 | 117 | 0 | 57 groups / 117 rows | 0 |

Across both tiers, 1,346 duplicate word-key groups contain multiple distinct definition texts (2,720 rows). Only 18 core groups (36 rows) repeat the same definition text exactly. No normalization-equivalent-only groups were found.

The current normalizer withholds all rows for every repeated word key. That removes 2,720 rows that may represent distinct senses or alternative definitions, plus 36 rows that are exact repeated copies. The audit does not prove that every distinct definition is a separate sense, but it does show that treating every repeated word key as a conflicting duplicate is too coarse.

**Implemented normalization policy (research branch):** preserve every distinct definition row as a separate assertion with its own source row locator and provenance. Rows in a duplicate word-key group with multiple distinct definition payloads are emitted as `insufficient_evidence`, because the source has no sense IDs and the learner-facing choice is unresolved. Exact repeated payload rows are retained separately as `unreviewed` so a later presentation layer can group them while retaining all provenance. Unique definition rows remain `candidate`. No definition is selected, no sense ID is invented, and no distinct definition text is merged.

The revised normalizer was added to the integrated workflow and its general-dataset normalization step passed in run `49058667667`; the full workflow is still completing its remaining source steps. Expected target-scope accounting from the prior hash audit is 9,629 unique-word rows, 2,720 rows in multiple-distinct groups, and 36 exact repeated-payload rows (12,385 total). The new run's aggregate report will be checked before these counts are treated as verified output metrics. No production data has been changed.


## 10. Re-run and tested classification of Linguabase duplicate payloads

The duplicate-payload classifier was extracted into a pure helper and covered by fixture tests (run `49057452675`, success). Tests cover identical payloads, list-only conflicts and intersection/union metrics, scalar-only conflicts, mixed conflicts, special handling for topic-group records, and locator/hash-only output.

The private audit was then rerun successfully against the pinned source revision in workflow run `49057468947`. It reproduced the 27,185-item queue exactly:

| Table | Duplicate keys | Duplicate rows | Duplicate rows beyond first | Classification |
|---|---:|---:|---:|---|
| vocabulary | 1,307 | 2,639 | 1,332 | 1,307 scalar-only conflict groups |
| associations | 1,307 | 2,639 | 1,332 | 1,307 list-only conflict groups |
| senses | 1,307 | 2,639 | 1,332 | 2 identical-payload groups; 1,305 list-only conflicts |
| scores_labels | 1,307 | 2,639 | 1,332 | 23 identical-payload groups; 1,284 scalar-only conflicts |
| antonyms | 1,221 | 2,453 | 1,232 | 5 identical-payload groups; 1,216 list-only conflicts |
| sense_associations | 2,112 | 4,255 | 2,143 | 2,112 list-only conflict groups |
| topics | 2,842 | 9,921 | 7,079 | 2,842 distinct topic-group payload sets; preserve as separate groups |

The audit artifact's 27,185 queue records contain only source file, row locator, source-record hash, duplicate-group hash, reason and review status. A direct artifact check found no word, definition or payload fields. The exact-payload groups remain safe to identify mechanically, but source rows and provenance are retained; no rows are deleted or merged.

The audit covers all 10,993 target words: 10,894 appear in core and the remaining 99 appear in full fallback. No empty-definition rows were reported in the prior normalization preview. The current duplicate-key policy therefore leaves 1,364 target words without emitted definition assertions even though definition rows exist for them.


The earlier Linguabase semantic normalizer run `49054718821` is a historical baseline. The updated duplicate-preservation preview passed in run `49061474221`: 3,781,826 schema-valid assertions, zero schema failures and 32,264 locator/hash-only review items. Counts: 68,033 sense labels (13,640 review-only), 1,419,260 ranked word associations (223,807 review-only), 803,636 antonym relations (33,872 review-only), and 1,490,897 sense associations (387,623 review-only). The 3,122,884 candidate-status assertions are retained separately from 658,942 insufficient-evidence assertions. The artifact was inspected and contains no raw lexical forms or semantic payloads. This is schema/adapter validation, not semantic truth validation.

The two remaining UniMorph segmentation field-count review rows are at source locators `row:222127` and `row:222128` in `UniMorph/eng-master/eng.segmentations`. Their raw fields remain unexposed; a follow-up hash-only structural check will determine whether the issue is an empty trailing field or a genuinely malformed record.


## 11. UniMorph segmentation field-count review

The dedicated structural audit passed in workflow run `49058002958` against the pinned UniMorph source revision. It scanned 649,594 rows in `eng.segmentations`: 649,592 have the expected four fields, one has only two fields (row 222127), and one has only three fields (row 222128). Both malformed rows' current source hashes exactly match the previously queued hashes. Neither row is safe to repair by trimming or padding: the audit classifies both as `missing_fields` and exports no field values. Keep both unresolved until the private source records are reviewed.

The structural audit (run 49058002958) scanned 649,594 UniMorph segmentation rows. The two review locators have verified source hashes and are genuinely short: `row:222127` has 2 fields (2 missing), and `row:222128` has 3 fields (1 missing). Neither is an extra trailing empty column, so neither is safe to repair automatically. They remain excluded and require upstream/source-level review.


The latest duplicate-payload artifact (run `49058008228`) now adds a per-row `duplicate_payload_class` and the names of differing payload fields to each locator-only queue item. This makes the exact-identical groups distinguishable from scalar/list/mixed conflicts without exposing values. The artifact was checked: all 27,185 queue rows remain locator/hash-only and contain no word, definition, form or payload values. The source audit still reports 30 identical-payload groups (60 rows) across senses, scores_labels and antonyms; the rest remain conflict or topic-group review items.

The latest seven-table duplicate-payload audit rerun passed in run 49058008228. Its aggregate report and 27,185-item locator/hash-only queue are available as the `boku-linguabase-duplicate-payload-audit` artifact; no raw lexical forms or payloads were exported.

Cross-table key reconciliation: all 1,307 core definition duplicate word keys exactly match all 1,307 duplicate word keys in Linguabase `vocabulary.core.parquet` (100% overlap by canonical normalized word-key hash). The 57 full-fallback duplicate keys are outside that core vocabulary duplicate set, as expected for fallback-only words. This alignment also preserves exact per-word row multiplicity: 1,282 keys have 2 rows in each table, and 25 keys have 3 rows in each table. This strongly suggests a shared multi-record structure, potentially sense-level, rather than unrelated accidental duplicates. It still does not prove row-to-row pairing or provide sense IDs. Therefore, do not collapse these records by word alone: preserve distinct definitions separately, and keep the conflicting vocabulary score rows quarantined pending a scoring aggregation policy.


## 13. Linguabase clue-bundle extraction preview

The corrected clue-bundle normalizer passed in run `49059699482` against the pinned source revision. It validated the actual 26 source field names (`clue_ASS`, `clue_PRO`, `clue_CON` included) and emitted all target rows into runner-local JSONL, with zero schema failures. Summary:

| Tier | Target rows / bundles | Duplicate word-meaning keys | Duplicate rows | Data-quality review rows | Outlier/marker rows | No usable clues |
|---|---:|---:|---:|---:|---:|---:|
| Core | 27,081 | 1,528 | 3,083 | 4,323 | 17 | 23 |
| Full | 33,016 | 5,952 | 12,168 | 12,853 | 27 | 41 |

Across both tier outputs, 17,176 rows are in the locator/hash-only review queue. All 60,097 bundles are marked `needs_review`, `automatic_approval=false`, and `audience_review_status=pending`, including rows without structural warnings. The artifact was checked to contain no word, meaning, clue, raw-value or text fields. The runner-local lexical JSONL was removed before artifact upload.

The 23 core and 41 full rows without usable clues remain empty; no clues were fabricated. Duplicate `(word, meaning)` rows are preserved as separate bundles. The 44 outlier/marker rows need content review, including the previously identified extreme-length example. Tier row counts overlap and must not be added to infer unique words.


Reason-occurrence detail from the clue review queue (occurrences can exceed rows because one bundle can have several reasons): duplicate `(word, meaning)` key: 15,251; repeated clue text within a row: 3,705; no usable clues: 64; length/word-count outlier field occurrences: 48. The most frequent repeated-clue fields were `clue_SYN` (3,243 occurrences), `clue_ASS` (126), `clue_L1` (104), and `clue_DEF` (100). These counts indicate redundancy/outlier review needs, not proof that the clue content is linguistically wrong.


## Semantic duplicate preservation update

**Updated normalization behavior (research branch):** duplicate word keys, duplicate word/axis keys, duplicate word/sense keys, duplicate sense-inventory rows, and non-empty missing/mismatched sense joins are now preserved as separate `insufficient_evidence` assertions. Empty labels, malformed items, self-relations and repeated list items within one source row remain locator/hash-only review items. The pinned-source standalone preview passed in run `49061474221`, and the post-CatVar-correction integrated graph verification passed in run `49105409561`; no candidate is automatically approved.


### Semantic preservation verification

Standalone preview run `49061474221` passed with zero schema failures. It emitted 3,781,826 semantic assertions: 3,122,884 candidate-status and 658,942 `insufficient_evidence` review-only assertions. The review queue contains 32,264 locator/hash reason entries. Candidate counts are unchanged from the previous normalizer; the added assertions only retain previously skipped ambiguous source evidence. The post-CatVar-correction integrated graph verification completed successfully in run `49105409561`, producing 4,628,037 unique edges (3,973,513 candidate-status and 654,524 review-only), with zero accepted or rejected edges. The aggregate-only artifact was inspected; no lexical payloads were exported.


## Latest clue/group preview verification (2026-12-13)

The latest clue-bundle preview [49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445) passed with 60,097 emitted bundles, 17,176 locator/hash-only review items and zero schema failures. All bundles remain audience-review pending; the artifact contains aggregate metrics and locator/hash-only reasons, not clue text or lexical forms. The latest group-resource preview [49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049) passed with 465,485 distinct resources, zero schema failures and zero structural review-queue items. The category-group total is 125,355, split into core/full/loose views (34,535/52,453/38,367). All resources remain `needs_review` and audience-review pending. The zero-item structural queue does not constitute content approval. See `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md` for artifact hashes and details.


## Superseding integrated reconciliation checkpoint (2026-12-13)

Use post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) as the current graph, endpoint and relation-pair evidence. It completed every stage successfully, and its aggregate-only artifact was downloaded and inspected. The artifact contains exactly three JSON summary reports and no raw lexical forms, source payloads or underlying hash arrays.

Verified current graph: 4,628,037 unique edges; 3,973,513 candidate; 654,524 review-only (2,180 conflicts; 652,344 insufficient-evidence); zero accepted or rejected. CatVar is absent from the graph source breakdown and remains withheld pending OSL-1.1 review. Endpoint comparison: 143,357 general non-target English forms, 155,998 Etymology-DB forms and 89,101 overlaps. Strict typed relation-pair overlap with each general source is zero; endpoint overlaps are manual-review leads only. See `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md` for the complete verified metrics and artifact digest.

This supersedes earlier references in this document to integrated runs 49076355475 and 49061565381 as the latest run. Earlier run references remain historical checkpoints. No candidate was approved, no human queue was processed, and no rights, audience, product-owner or production decision was inferred. Overall project estimate remains 80%; automated research gates remain 10/10 passed.
