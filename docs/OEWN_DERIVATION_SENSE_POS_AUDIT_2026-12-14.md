# OEWN derivation sense-POS audit — 2026-12-14

## Purpose

The MorphyNet family-review shortlist previously used an OEWN derivation edge matched by normalized lemma pair, then compared the candidate's MorphyNet POS inventory with OEWN headword POS buckets. That is useful as a broad cross-check, but it does not prove that the exact OEWN derivation sense attached to the edge has the candidate's expected POS.

This audit adds a stricter, aggregate-only measurement. It reads the private MorphyNet relation queue and pinned OEWN entry JSON, resolves each exact directed OEWN derivation edge, and compares the candidate endpoint's OEWN sense POS with the MorphyNet candidate POS.

## Resolution rules

- For an OEWN derivation source that is the MorphyNet candidate, use the source entry's POS bucket and retain the source sense identifier only inside the in-memory review calculation.
- For an OEWN derivation target that is the MorphyNet candidate, parse the target WordNet sense key. Its lexical POS code maps as: 1 noun, 2 verb, 3 adjective, 4 adverb, 5 adjective satellite.
- Map MorphyNet candidate POS N/V/J/R to OEWN n/v/a-or-s/r respectively.
- Check both directed orientations of the same normalized lemma pair, while keeping the candidate endpoint explicit.
- If a target is structured but has no interpretable POS, count it as an edge without usable candidate-side sense POS rather than guessing.
- Report aggregate counts only. Do not export words, sense identifiers, raw rows, or source-bearing evidence publicly.

## Interpretation limits

A POS-concordant row means at least one exact OEWN derivation edge for the same normalized lemma pair has a candidate-side sense POS compatible with the MorphyNet candidate POS. It does not prove that the MorphyNet and OEWN senses are semantically equivalent, that the derivational direction is appropriate for a learner-facing family, or that the relation is suitable for import. OEWN and MorphyNet also have their own source-lineage and licensing constraints.

The audit is a prioritization and diagnostic signal only. It does not alter the existing 97-row shortlist, make reviewer decisions, approve any source licence, or modify production data.

## Implementation

- Script: `research/datasets/audit_oewn_derivation_sense_pos.py`
- Tests: `research/datasets/test_audit_oewn_derivation_sense_pos.py`
- Workflow: `.github/workflows/morphynet-family-queue-build.yml`
- Output: `oewn-derivation-sense-pos-summary.json` (aggregate-only)

The test fixture covers noun/verb sense-key decoding, candidate-at-source and candidate-at-target orientation, a concordant case, and a POS-conflict case. The audit is not considered a completed data milestone until the private-source workflow executes successfully and its aggregate summary is inspected.

## Safety boundary

- No source lexical forms or sense identifiers are committed in audit outputs.
- The private MorphyNet review packet remains private.
- No candidate decision or automatic import is made.
- `vocabulary.json`, `word-families.json`, website files, and `main` remain untouched.


## Verified execution results (2026-12-14)

- Workflow run: [49288310789](https://github.com/Bukoooooo/Boku/actions/runs/49288310789), completed successfully.
- Head commit: `f175d7c07d5b65ada6fa74330bd89fd570996477`.
- Public aggregate-only artifact: `16751895846`, 7,588 bytes, SHA-256 `fc33c2dd901aebdd2981ba0117ef1dedc8b5a0f8287f6d1364f06e44ad65a5ae`.
- Queue rows inspected: 95,024.
- OEWN derivation sense records indexed: 73,540.
- MorphyNet rows with an exact OEWN derivation edge for the same normalized lemma pair: 7,804.
- Candidate-side sense POS concordant: 6,914.
- Candidate-side sense POS conflict: 877.
- Matched rows with target sense-key POS: 7,791.
- Matched rows with a candidate sense locator: 7,791.
- Matched rows with multiple candidate-side sense POS values: 1,067.
- Matched rows with unmapped MorphyNet candidate POS: 13.
- No matched row lacked a candidate-side sense POS in this pinned snapshot.

The 7,804 exact lemma-pair matches therefore separate into 7,791 rows with a comparable candidate-side sense POS (6,914 concordant; 877 conflicting) and 13 with an unmapped MorphyNet POS. The counts are queue-row counts, not unique words or independent confirmations. The aggregate output contains no lexical forms or sense identifiers.

The run also passed the focused test suite and completed private review-material publication. The 97-row family shortlist is unchanged; this diagnostic is not a shortlist filter or an approval rule. Semantic sense equivalence, derivational direction suitability, lineage dependence, licensing, and human review remain unresolved.


## Mixed-sense review refinement and private queue publication (2026-12-14)

The first aggregate pass showed that some candidate words have multiple linked OEWN senses. A row with both a POS-compatible sense and a POS-conflicting sense must not be treated as a clean concordance. The audit now flags such rows separately as `candidate_sense_pos_mixed` and includes them in the private human-review queue.

The updated workflow [49290020214](https://github.com/Bukoooooo/Boku/actions/runs/49290020214) passed all tests and published the revised private packet. The inspected aggregate-only artifact is `16751897194` (7,655 bytes; SHA-256 `6d98978fd9f596a58daae769927ca793b68ed992ace4fd0dd236877ea640dc6b`). Final row counts:
- 95,024 MorphyNet queue rows.
- 7,804 exact OEWN derivation-pair matches.
- 6,914 rows with at least one POS-compatible candidate sense.
- 877 rows with no POS-compatible candidate sense (conflict).
- 32 rows with both compatible and conflicting candidate sense POS values (mixed).
- 13 rows with an unmapped MorphyNet candidate POS.
- 922 private human-review rows total: 877 conflict, 32 mixed, 13 unmapped.

The 6,914 concordant count includes the 32 mixed rows; those 32 are explicitly held for human review rather than treated as clean concordance. The review CSV and decision schema are included only in the private Hugging Face packet at `review-queues/morphynet-family-review-queue-2026-12-14-9d48573e391d.zip` (16 files; 6,336,011 bytes; SHA-256 `9ee2e9624d87da76f4e508d0ba46f5e93a911efb619b2e6396389cf35f28846c`). Private publication commit: `da3cf1490dc7f5192337fbf4f3327bb17d6eb025`.

The public artifact was independently opened and checked: it contains only aggregate JSON summaries and the general family-review schema; it contains no private sense-POS review CSV. No decisions were prefilled and no automatic import is enabled.


## Review-decision validation gate tested (2026-12-14)

A separate validator and regression suite now check any future decisions against the private queue. It rejects duplicate or out-of-queue row locators, unsupported dispositions/reasons, incomplete reviewer metadata, non-UTC or impossible timestamps, and missing rationale. It allows a partially completed queue while reporting remaining pending rows. It never makes or applies decisions.

Workflow [49290982273](https://github.com/Bukoooooo/Boku/actions/runs/49290982273) passed the validator tests and ran the validator against the current private queue. Public aggregate validation artifact `oewn-sense-pos-review-validation-summary.json` reports: 922 queue rows, 922 decision records, 0 completed decisions, 922 pending, 0 rows missing a decision record, and `validation_status: valid`. The public artifact `16753517912` (8,034 bytes; SHA-256 `32e5ce3c0000098a5e50ae731a9e6194a709425732181aa836146fa098ff24d9`) was inspected and contains aggregate summaries only. The decision validator and test are `research/datasets/validate_oewn_sense_pos_review_decisions.py` and `research/datasets/test_validate_oewn_sense_pos_review_decisions.py`.


## Aggregate prioritization profile for the private queue (2026-12-14)

The audit now distinguishes clean concordance from mixed-sense cases and reports category-only workload statistics. The verified artifact from workflow [49291758458](https://github.com/Bukoooooo/Boku/actions/runs/49291758458), artifact `16753048087` (8,158 bytes; SHA-256 `6f73b96e75b83211425ac162f8c66bbf5b674ab36ec8ff3de9d34eaaaa2a833b`), reports:
- 6,882 clean POS-concordant rows.
- 32 mixed rows with at least one compatible and one conflicting candidate sense POS.
- 877 rows with POS conflict and no compatible candidate sense.
- 13 rows with unmapped candidate POS.
- 922 private review rows spanning 805 unique candidate words and 784 unique relation pairs.
- Candidate POS categories: N 459, J 223, V 203, R 24, U 13.
- All 922 review rows are suffix relations; 418 are source-to-target and 504 target-to-source.

The 6,914 "at least one compatible sense" total equals 6,882 clean + 32 mixed. The mixed 32 remain in the private review queue. The category breakdown contains no words or sense locators and is included in the aggregate-only public summary. Decision validation remains valid with 922 pending and zero decisions entered.


## Count reconciliation after review-queue refinement

The first diagnostic artifact (run `49288310789`) reported 7,791 target-sense-key rows and 1,067 multi-POS rows. The later queue-building implementation (run [49291758458](https://github.com/Bukoooooo/Boku/actions/runs/49291758458)) is the current authoritative snapshot: it retains all 7,804 exact-edge rows with target sense-key POS and candidate locators, and reports 1,068 rows with multiple candidate-side sense POS values. The 7,791 figure was the earlier mapped-POS subset (6,914 compatible + 877 conflict); the 13 unmapped MorphyNet POS rows are now counted separately while retaining their OEWN sense-key evidence. Use the later run's summary for all current counts.


## Strict shortlist split into private clean and hold views (2026-12-14)

The 97-row strict shortlist was joined to the exact MorphyNet relation keys in the private sense-POS queue. The successful build workflow [49293167243](https://github.com/Bukoooooo/Boku/actions/runs/49293167243) passed all tests and published three additional private worksheets:
- Annotated 97-row copy with `sense_pos_review_status`, reasons and flagged-edge count.
- 93-row view with no sense-POS conflict flag on the exact matched relation edge.
- 4-row hold view for candidate-side sense-POS conflict.

The public aggregate artifact `16752099463` was downloaded and inspected. It confirms all 97 shortlist rows had an exact OEWN-matched relation edge; 4 rows (4 unique candidates) were flagged for POS conflict and 93 were unflagged. No mixed or unmapped rows occurred in this 97-row subset. The public artifact contains no annotated, clean, or hold CSV.

The 19-file private packet is `review-queues/morphynet-family-review-queue-2026-12-14-b070941bb9e2.zip`, 6,347,892 bytes, SHA-256 `1945beffd20ce326cc86ae5bc406ea5770c5b821058cee57c21e43f02ecf7f46`, publication commit `6bc3e40eea0c7ee5b26e934d99f4b3936253da7a`.

The original 97-row worksheet is preserved unchanged. The 93-row view means only that no conflict flag was found in this particular diagnostic; it is not linguistic approval, source-rights clearance, or permission to import. All 97 remain human-review-only.
