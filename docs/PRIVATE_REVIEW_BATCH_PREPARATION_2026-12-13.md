# Private human-review batch preparation

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`

## Purpose

`research/datasets/prepare_private_review_batches.py` converts an existing local review-queue export into deterministic, reason-homogeneous batches of at most 50 records. It supports JSON arrays, JSON objects with an `items` array, and JSONL. Use 25-50 records per batch.

## Privacy and safety

- Run only in the controlled private review environment. Do not commit the input queue, generated batches, or individual decision records.
- The batcher uses a strict output allowlist: dataset/version, source file, row locator, source-record SHA-256, reason-bucket digest, status, optional tier, and batch ID. Arbitrary input fields such as words, definitions, clues, and source payloads are discarded.
- The manifest contains aggregate counts and batch descriptors, but no row locators or source-record hashes.
- JSON parsing rejects duplicate object keys in both JSON documents and JSONL records, avoiding ambiguous metadata that ordinary JSON parsing might silently overwrite.
- Dataset/version/file/locator/tier metadata is type-checked, bounded in length, and checked for control characters. Source hashes must be lowercase SHA-256. Queue status is restricted to `needs_review`, `pending`, or `unreviewed`; unknown states are rejected rather than copied through.
- Reason metadata must be a non-empty bounded string or a list of non-empty strings. Reason buckets are represented by SHA-256 digests so free-text reason labels are not copied into batch files. Reviewers should consult the original private queue alongside the batch locator/hash list.
- The output directory must be new. The batcher refuses to overwrite an existing directory and uses the shared output-path guard to prevent output files colliding with the input queue.
- Files are written into a temporary staging directory and the completed directory is renamed into place only after every batch and the manifest are written. A failed write cleans up the staging directory and does not leave a partial final export.
- Batch IDs are deterministic for a given source/file/reason/tier grouping and chunk offset. A changed queue or ordering can change the batch membership; pin the input queue and retain its source revision.
- The batcher does not inspect source payloads, make decisions, infer correctness, or mark anything accepted.

## Usage

```bash
python research/datasets/prepare_private_review_batches.py path/to/private-review-queue.json \
  --output-dir path/to/new-private-review-batches \
  --batch-size 50
```

For queue formats that omit dataset identity/version, supply explicit fallbacks:

```bash
python research/datasets/prepare_private_review_batches.py path/to/private-review-queue.json \
  --output-dir path/to/new-private-review-batches \
  --dataset-id linguabase --dataset-version PINNED_REVISION
```

The decision-record schema remains `schemas/human-review-decision.schema.json`. After an actual qualified reviewer completes a batch, validate the private decision JSONL using `research/datasets/validate_private_review_decisions.py`. Never upload the decision JSONL or raw source data to the public repository.

## Tests

The focused test suite passed in [workflow run [49082184572](https://github.com/Bukoooooo/Boku/actions/runs/49082184572)](https://github.com/Bukoooooo/Boku/actions/runs/49081865386), with all 19 tests passing. Coverage includes deterministic chunking, the 50-item maximum, homogeneous grouping, output allowlisting, duplicate identities, malformed hashes, metadata type/length checks, status validation including explicitly empty values, duplicate source locators even when hashes differ, malformed explicit reason codes, duplicate JSON-key rejection, JSON/JSONL inputs, and atomic-export cleanup on simulated write failure. The earlier batcher suite also passed in [run 49081389773](https://github.com/Bukoooooo/Boku/actions/runs/49081389773).
