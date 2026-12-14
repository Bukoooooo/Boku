# MorphyNet review artifact and policy reconciliation — 2026-12-14

## Finding

The public aggregate-only artifact from workflow run [49264042371](https://github.com/Bukoooooo/Boku/actions/runs/49264042371) reports **97** strict-shortlist rows. An older policy note reported **76** rows; that figure was not reproduced and is superseded.

A fresh pinned-source build (run 49275532208) and the subsequent versioned publication build (run 49275933779, head SHA `a7db31a28590c35db009a085aa413e4ec623900a`) both regenerated **97 rows across 33 family groups**. The latter completed private publication and aggregate-only artifact upload. All 97 rows have candidate and matched-anchor definitions. The current count is therefore reconciled at 97; the old 76-row note was stale documentation, not a verified alternative snapshot.

## Verified artifact metadata

- Run: `49264042371`
- Workflow: Build MorphyNet family review queue
- Run head SHA: `ac34e67f911c02fc94543001ab5d7a8c3d20800f`
- Artifact ID: `16738924679`
- Artifact name: `boku-morphynet-family-review-aggregate-summary`
- Artifact size: 6,901 bytes
- Artifact SHA-256: `50dcfc60afe5ab0e45b28c568368544d64ba6975e9575181431acb903075e372`
- Public artifact contents: aggregate JSON summaries and decision schema only; no raw candidate CSV.
- Artifact summary values: `template_rows: 97`, `strict_shortlist_eligible: 97`, `shortlist_rows_enriched: 97`.

## Current policy and implementation check

The current `research/datasets/FAMILY_REVIEW_DECISION_PROCESS_2026-12-14.md` says the 97-row count is superseded by a strict all-POS snapshot of 76 rows.

The current code has a strict candidate-POS comparator: every candidate POS category must be represented by an OEWN POS bucket (`N→n`, `V→v`, `J→a or s`, `R→r`). The template also requires an exact-family OEWN derivation match and no common inflection-pattern flag.

The current family-index builder is family-scoped. It captures candidate POS values only from MorphyNet relation rows whose normalized source/target word pair (in either direction) matches an OEWN derivation pair, then compares that matched-edge POS set with the candidate's OEWN headword POS inventory. The family-group all-POS comparison is also retained as a separate gate. This is stricter than allowing unrelated family edges to supply POS evidence. However, OEWN derivation extraction currently reduces each relation to a normalized word pair and does not preserve the target sense's POS/sense identifier. Therefore the gate is a direct word-pair match plus candidate headword POS concordance, not a complete sense-level relation-POS match. It remains a review-priority signal, not proof of a specific derivational sense.

## Required reconciliation

1. Add a regression fixture where only an unrelated family edge matches OEWN and verify it cannot contribute matched-edge POS evidence.
2. Consider preserving the target sense POS/sense identifier from OEWN derivation references, if present in the pinned source format, so relation-level POS can be checked rather than relying on candidate headword POS inventory.
3. Keep the exact pinned-source rebuild reproducible and compare the 97-row output after any stricter sense-level change; do not silently change the current 97-row count.
4. Keep the public GitHub artifact aggregate-only and the full raw/review packet private.
5. Preserve the 97-row result as the current worksheet baseline; do not revive the superseded 76-row figure without a separately pinned source snapshot and row-level explanation.

## Execution status and safety

The canonical workflow supports both `workflow_dispatch` and push triggers for changes to its source scripts. The GitHub integration available in this session supports repository file operations and workflow-run inspection, but does not expose a workflow-dispatch action. The pipeline now records matched-edge POS evidence explicitly. The versioned-archive rerun completed successfully: run `49275933779`, head SHA `a7db31a28590c35db009a085aa413e4ec623900a`. It regenerated 97 strict rows across 33 groups; all 97 rows have candidate definitions and matched-anchor definitions. The private packet was published successfully to `Gwizdo/Boku-Datasets`, branch `research-morphynet-family-review-2026-12-14`, path `review-queues/morphynet-family-review-queue-2026-12-14-a7db31a28590.zip` (6,312,943 bytes; SHA-256 `049b300df52f109c5e0bfb04cab04d24e96f5d579de6ed823d9cacf8d1ea1cd0`). The public aggregate-only GitHub artifact is artifact `16745431337`, SHA-256 `238ce585244330d9e049bdc8064359aa325ac7a31269c7fb93d43502e2bd7b25`. The raw review CSV remains private; the public artifact contains summaries and schema only. No workflow was manually dispatched.

No candidate decision was entered. No vocabulary, family data, website, or `main` branch changes were made.


## Final count and scope reconciliation (2026-12-14)

The versioned private publication in run `49275933779` resolves the artifact freshness question: 97 rows across 33 groups were regenerated from the pinned source, enriched with candidate and matched-anchor definitions, and published privately; aggregate-only public artifact `16745431337` was uploaded. The 76-row figure was a stale policy note and has been corrected in `research/datasets/FAMILY_REVIEW_DECISION_PROCESS_2026-12-14.md`. The remaining technical limitation is sense-level POS: OEWN relation extraction currently normalizes the linked lemmas and discards the target sense identifier/POS encoded in relation targets, so exact relation sense-POS agreement is not established. All 97 rows remain human-review-only; no decisions or imports were made.


## Sense-level POS audit extension (2026-12-14)

A new aggregate-only diagnostic was added in `research/datasets/audit_oewn_derivation_sense_pos.py`, with a focused test fixture and a workflow step. Unlike the prior lemma-pair/headword-POS comparison, it resolves the exact OEWN derivation source sense and target sense key, identifies which endpoint is the MorphyNet candidate, and compares that candidate-side OEWN sense POS with the candidate POS on the MorphyNet relation row. WordNet sense-key POS codes 1–5 are mapped to noun, verb, adjective, adverb, and adjective satellite. Both directed orientations are checked without losing candidate-endpoint identity.

The script emits aggregate counts only; raw lexical forms and sense identifiers stay in memory. It is diagnostic only and does not alter the 97-row shortlist or any decisions. The implementation and test are committed on the research branch, but no successful workflow run or private-source aggregate output has yet been verified for this new step. Therefore the prior 97-row shortlist remains the baseline, and sense-level validation is still pending execution. See `docs/OEWN_DERIVATION_SENSE_POS_AUDIT_2026-12-14.md`.


## Sense-level POS audit executed and inspected (2026-12-14)

The diagnostic introduced above has now executed successfully against the pinned private MorphyNet queue and OEWN 2025 entry JSON. Workflow [49288310789](https://github.com/Bukoooooo/Boku/actions/runs/49288310789) completed successfully, including the focused test suite and private review-material publication. Aggregate-only artifact `16751895846` (7,588 bytes; SHA-256 `fc33c2dd901aebdd2981ba0117ef1dedc8b5a0f8287f6d1364f06e44ad65a5ae`) was downloaded and inspected.

Results across 95,024 MorphyNet queue rows:
- 7,804 rows have an exact OEWN derivation edge for the same normalized lemma pair.
- 7,791 of those have a candidate-side sense POS that can be compared: 6,914 are POS-concordant and 877 conflict.
- 13 matched rows have an unmapped MorphyNet candidate POS.
- 1,067 matched rows have multiple candidate-side sense POS values.
- All 7,791 comparable rows have target sense-key POS and a candidate sense locator.

These are relation-row counts, not unique words or independent corroborations. A concordant result establishes only that at least one linked OEWN sense POS is compatible with the MorphyNet candidate POS. It does not establish semantic sense equivalence, derivational direction suitability, or family validity. The audit's aggregate artifact contains no lexical forms or sense identifiers.

The prior pending-execution note above is superseded by this completed run. The diagnostic does not change the pinned 97-row shortlist, decision templates, or any production data. The full review packet remains private, and human decisions and licence review are still required.


## Private sense-POS conflict and mixed-sense review queue published (2026-12-14)

A second refinement prevents a candidate with both POS-compatible and POS-conflicting OEWN senses from being counted as a clean concordance. The audit now records 32 mixed-sense rows separately and sends them to human review alongside 877 pure POS-conflict rows and 13 unmapped MorphyNet candidate-POS rows. The total private queue is 922 rows.

Successful workflow [49290020214](https://github.com/Bukoooooo/Boku/actions/runs/49290020214) passed the publisher and audit tests, rebuilt the pinned source analysis, and published the 16-file private packet to the private Hugging Face repository. Private archive path: `review-queues/morphynet-family-review-queue-2026-12-14-9d48573e391d.zip`; 6,336,011 bytes; SHA-256 `9ee2e9624d87da76f4e508d0ba46f5e93a911efb619b2e6396389cf35f28846c`; publication commit `da3cf1490dc7f5192337fbf4f3327bb17d6eb025`.

The public aggregate artifact `16751897194` (7,655 bytes; SHA-256 `6d98978fd9f596a58daae769927ca793b68ed992ace4fd0dd236877ea640dc6b`) was downloaded and inspected. The private CSV and sense-locator schema are not included in the public artifact. The 97-row family shortlist remains unchanged, all review decisions remain blank, and no production data is modified.


## Decision validation added for the private sense-POS queue (2026-12-14)

A validator now checks the private queue's row locators, allowed decision values, uniqueness, pseudonymous reviewer metadata, strict real UTC timestamps, and required rationale. It accepts a partially completed queue and reports pending counts without exporting lexical forms or sense locators. Its tests cover valid and pending rows, duplicate and unknown locators, invalid timezone/date values, missing rationale, and partial reviewer metadata.

Workflow [49290982273](https://github.com/Bukoooooo/Boku/actions/runs/49290982273) passed and ran validation against the current 922-row private queue. Aggregate-only validation result: 922 decision records, 0 completed decisions, 922 pending, no missing decision records, validation status valid. The public artifact `16753517912` was independently inspected and contains no private queue CSV. The validator does not approve, change, or import any candidate.


## Aggregate review-priority profile added (2026-12-14)

The audit summary now separates clean concordance from mixed-sense matches and adds non-lexical workload breakdowns. In artifact `16753048087` from workflow [49291758458](https://github.com/Bukoooooo/Boku/actions/runs/49291758458): 6,882 rows are clean POS-concordant; 32 are mixed (compatible and conflicting candidate senses); 877 are pure POS conflicts; 13 have unmapped candidate POS. The 922 private review rows cover 805 unique candidates and 784 unique relation pairs. All 922 are suffix cases; 418 have source-to-target relation direction and 504 target-to-source. Candidate POS counts are N 459, J 223, V 203, R 24, U 13.

These category counts are prioritization aids only. They do not establish correctness, sense equivalence, or rights clearance. The public artifact remains aggregate-only and the private queue remains unpublished to the public repository.


## Superseded first-pass sense-POS counts clarified

The first sense-POS diagnostic (run `49288310789`) counted 7,791 candidate-POS-comparable rows and 1,067 multi-POS rows. The later queue-building implementation in run [49291758458](https://github.com/Bukoooooo/Boku/actions/runs/49291758458) is authoritative for the current review packet: 7,804 exact-edge rows have target sense-key POS and candidate locators, 1,068 have multiple candidate-side POS values, and 13 have unmapped MorphyNet POS. The 7,791 comparable subset remains 6,914 at-least-one-compatible and 877 conflict rows. Use the later artifact for current totals.


## Strict shortlist sense-POS impact split published privately (2026-12-14)

A tested exact-edge join compared each of the 97 strict shortlist rows' OEWN-matched MorphyNet relation evidence against the private sense-POS queue. All 97 rows had a matched relation edge; 4 rows across 4 unique candidates had a candidate-side POS conflict, while 93 had no conflict flag. No mixed or unmapped cases occurred in this subset.

The successful workflow [49293167243](https://github.com/Bukoooooo/Boku/actions/runs/49293167243) generated an annotated 97-row private copy, a 93-row no-conflict view, and a 4-row hold view. These three CSVs are included only in the versioned private packet `review-queues/morphynet-family-review-queue-2026-12-14-b070941bb9e2.zip` (19 files; 6,347,892 bytes; SHA-256 `1945beffd20ce326cc86ae5bc406ea5770c5b821058cee57c21e43f02ecf7f46`; publication commit `6bc3e40eea0c7ee5b26e934d99f4b3936253da7a`). Public artifact `16752099463` contains aggregate summaries only and was inspected.

The original 97-row shortlist is unchanged. The 93-row no-conflict view is not an approval list; it still requires linguistic and rights review. No candidate decisions or production imports were made.
