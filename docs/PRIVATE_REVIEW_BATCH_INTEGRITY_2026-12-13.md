# Private review batch integrity verification

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`

The batch preparation utility creates deterministic, privacy-minimized review batches. This companion verifier independently checks a prepared directory before it is handed to a reviewer.

It validates the manifest schema and privacy flags, exact batch-file inventory, per-record allowlist, required metadata and SHA-256 digests, allowed pending statuses, canonical record order, batch size, group homogeneity, deterministic batch IDs, unique source-row identities across the complete batch set, and all manifest counts/descriptors. When given the original private queue, it also independently normalizes the queue using the batch-preparation rules and requires an exact match of every row locator, source hash, reason bucket, status, tier and dataset/file/version field. This catches missing, extra, altered or stale batch rows that a self-consistent manifest alone cannot detect.

The verifier emits aggregate counts only. It does not read source payloads, lexical forms, definitions or clues, and it makes no review decisions. It is intended as a pre-handoff integrity check, not as proof that source content is linguistically correct or legally distributable.

Run in the controlled private review environment:

```bash
python -m research.datasets.verify_private_review_batches /private/path/to/batches --source-queue /private/path/to/original-queue.json
```

Use `--dataset-id` and `--dataset-version` only when the original queue format relies on the same fallback metadata supplied during batch preparation. The source queue and generated directory must remain private. Do not commit source queues, generated batch files or individual reviewer decisions.


## Original-source reconciliation gate

The verifier now accepts `--source-queue` and compares every prepared record with the original private queue after applying the same normalization rules as the batcher. The comparison covers dataset/version/file/locator, SHA-256, reason bucket, status and tier. This detects missing, extra, altered or stale batch rows, beyond checking whether a batch directory is internally self-consistent. The dedicated workflow [49084271193](https://github.com/Bukoooooo/Boku/actions/runs/49084271193) passed all eight tests, including exact queue match and tampered source-hash rejection. Source queue and batch outputs remain private; the verifier emits only aggregate results.


## Batch directory filesystem boundary

The verifier now requires the batch directory to contain exactly the manifest and the batch files named by that manifest. It rejects unexpected files, directories and symlinks, including symlinked batch files or manifest paths. This prevents a review handoff from silently including unrelated private files or resolving a batch path outside the prepared directory. The updated CI run [49084338342](https://github.com/Bukoooooo/Boku/actions/runs/49084338342) passed all 10 tests, including extra-file and symlink rejection. The verifier remains a structural and source-integrity check only.


## Strict manifest count typing

The batch verifier now rejects booleans and other non-integer values in manifest totals and descriptor item counts. This closes a Python-specific validation edge case where `true` can compare equal to integer `1`. The updated workflow [49084632079](https://github.com/Bukoooooo/Boku/actions/runs/49084632079) passed all 12 tests, including boolean manifest-count and batch-item-count tampering.

## Malformed metadata type hardening

A follow-up adversarial-input review found that JSON values of the wrong type for status or source_record_hash could reach set membership or regular-expression checks before type validation. The verifier now rejects non-string values explicitly and validates descriptor metadata and reason-bucket digests before canonical ordering or identity operations. Regression cases cover array-valued status, array-valued source hash and malformed descriptor metadata. The first CI attempt exposed a newline-escaping mistake in the new test fixtures; that test-only issue was corrected. The final workflow [49127560953](https://github.com/Bukoooooo/Boku/actions/runs/49127560953) passed all **15 tests**. No private queue or reviewer decisions were processed.

## Cross-source review group hash (2026-12-14)

The private batch schema now optionally preserves `review_group_hash`, a SHA-256 pair identifier that links source-row records from different datasets back to the same relation-pair audit item. It is retained in private batch JSONL records and deliberately omitted from the aggregate manifest. The verifier validates its format and, when the original source queue is supplied, requires an exact match. This value is potentially guessable and is not anonymization; private batch files must remain in the controlled review environment. It contains no lexical forms.

## Actual relation artifact verification (2026-12-14)

The private batch integrity workflow was exercised against the actual relation audit artifact in [run 49184143915](https://github.com/Bukoooooo/Boku/actions/runs/49184143915). The original source queue matched the prepared batches exactly. The runner confirmed 11,378 source-row records across 233 batches (maximum 50), with no raw lexical fields exported and no automatic decisions. The private queue and batch directory were deleted after verification; no row locators or hashes were uploaded. This confirms the flatten/batch/verify path end to end for the pinned audit artifact.


## Actual artifact verification result (2026-12-14)

The 4,606-item relation-pair artifact from run 49040927886 was flattened into 11,378 source-row records and prepared as 233 homogeneous batches (maximum 50 records). The independent verifier checked exact batch-file inventory, manifest schema and strict count typing, privacy flags, batch descriptor structure, deterministic batch IDs and offsets, canonical group and row ordering, homogeneous dataset/file/reason/tier membership, unique source-row identities, and exact equality with the original private queue.

Result: verified=true; batch_count=233; record_count=11,378; reason_bucket_count=7; source_queue_compared=true; source_queue_exact_match=true. No raw source payloads, lexical forms or definitions were read. No automatic decisions were made. The batch files and private source-row queue were kept outside the repository and were not committed. Every item remains needs_review pending a qualified human reviewer.

## Uploaded ZIP archive integrity recheck (2026-12-14)

The user-facing ZIP package was independently inspected after upload. SHA-256 `fef60f19417fa7f30dab137ccd8c3a083cbf23771efe01e7e4de722fcf77024d`; size 1,070,623 bytes. All 233 batch files and the manifest were present, plus the handoff README and a normal directory entry. The verifier rechecked deterministic batch IDs and ordering, descriptor alignment, unique row locator identities, all manifest counts, eight homogeneous groups, maximum batch size 50, and the privacy allowlist. All 11,378 rows remain `needs_review`; no lexical forms, definitions or payload fields were found. This validates the ZIP's internal structure only. Exact source-queue reconciliation remains supported by the separate earlier local integrity pass.