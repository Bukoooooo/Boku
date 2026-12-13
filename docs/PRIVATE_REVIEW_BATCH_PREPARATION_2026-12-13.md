# Private human-review batch preparation

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`

## Purpose

`research/datasets/prepare_private_review_batches.py` converts an existing local review-queue export into deterministic, reason-homogeneous batches of at most 50 records. It supports JSON arrays, JSON objects with an `items` array, and JSONL. Use 25-50 records per batch.

## Privacy and safety

- Run only in the controlled private review environment. Do not commit the input queue, generated batches, or individual decision records.
- The batcher uses a strict output allowlist: dataset/version, source file, row locator, source-record SHA-256, reason-bucket digest, status, optional tier, and batch ID. Arbitrary input fields such as words, definitions, clues, and source payloads are discarded.
- The manifest contains aggregate counts and batch descriptors, but no row locators or source-record hashes.
- The output directory must be new. The batcher refuses to overwrite an existing directory and uses the shared output-path guard to prevent output files colliding with the input queue.
- Batch IDs are deterministic for a given source/file/reason/tier grouping and chunk offset. A changed queue or ordering can change the batch membership; pin the input queue and retain its source revision.
- Reason buckets are represented by SHA-256 digests so free-text reason labels are not copied into the batch files. Reviewers should consult the original private queue alongside the batch locator/hash list.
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

The focused test suite passed in [workflow run 49081389773](https://github.com/Bukoooooo/Boku/actions/runs/49081389773). The focused test suite covers deterministic chunking, the 50-item maximum, source/reason/tier grouping, strict field allowlisting, reason-list order independence, duplicate identities, malformed hashes, explicit dataset fallbacks, and JSON/JSONL input.
