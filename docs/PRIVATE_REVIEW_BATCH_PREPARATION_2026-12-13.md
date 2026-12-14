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

## Relation-pair audit queue flattening and cross-source grouping (2026-12-14)

The `boku-derivation-relation-audit` artifact from workflow run `49040927886` contains `relation-lineage.json` and `relation-review-queue.json`. The pair-level queue contains 4,606 review items and nested source row locators/hashes. A local preflight of the artifact resolved 11,378 unique source-row review records: 4,512 MorphyNet, 4,507 UniMorph derivations and 2,359 Fixie rows. It found 2,242 multi-source pair items (one optional source entry has empty locator/hash arrays and is ignored), three source files, eight reason groups, no duplicate source-row identities, and aligned locator/hash arrays. No lexical forms are present in the artifact.

New helper: `research/datasets/flatten_relation_review_queue.py`. It joins the queue with the lineage file's source revision and file paths, then writes a private JSONL queue with one record per source row. It carries `review_group_hash` (the pair hash) so rows from different source datasets can be correlated without exporting lexical forms. The hash is a linkage identifier, not anonymization. Keep the generated queue and batches in the controlled private review environment; never commit or publish them.

Suggested local workflow after downloading/extracting the audit artifact:

```bash
python -m research.datasets.flatten_relation_review_queue --lineage relation-lineage.json --queue relation-review-queue.json --output private-review-queue.jsonl
python -m research.datasets.prepare_private_review_batches private-review-queue.jsonl --output-dir private-review-batches --batch-size 50
python -m research.datasets.verify_private_review_batches private-review-batches --source-queue private-review-queue.jsonl
```

A local preflight using the current grouping rules predicts 233 homogeneous batches at a 50-record maximum. This is an aggregate estimate, not a claim that the committed batcher/verifier has been run against this artifact. The workflow tests cover synthetic inputs; the private artifact still needs to be flattened, batched and verified in the controlled review environment. No linguistic decisions are made by this process.

The first actual-artifact preflight found one pair item with an optional UniMorph source entry whose locator/hash arrays were both empty. This is a valid absent-source case, not a malformed row. The flattener now ignores empty optional source entries, counts a pair as multi-source only when more than one source has actual row locators, and rejects pair items with no source rows at all. A regression test covers both cases. The actual-artifact preflight must be rerun after this correction.

## Superseding actual-artifact preflight result (2026-12-14)

The actual artifact preflight completed successfully in [workflow run 49184143915](https://github.com/Bukoooooo/Boku/actions/runs/49184143915). It flattened 4,606 pair items into 11,378 unique source-row review records (4,512 MorphyNet, 4,507 UniMorph derivation, 2,359 Fixie), prepared 233 homogeneous batches at a 50-record maximum, and verified an exact match against the original flat source queue. The verifier reported `verified=true`, `source_queue_exact_match=true`, no raw lexical fields exported and no automatic decisions. The ephemeral runner deleted the queue and batch files after verification; no artifact was uploaded. This supersedes the earlier statement that the actual artifact still needed its preflight. The batches are structurally ready but must be regenerated locally in a controlled review environment for a reviewer to retain them.


## Actual relation-audit artifact preparation (2026-12-14)

The artifact from run 49040927886 was processed locally after the optional-empty-source correction. The 4,606 pair-level items flattened into 11,378 source-row records: 4,512 MorphyNet, 4,507 UniMorph derivation and 2,359 Fixie. The queue contains 2,242 multi-source pair items, three source files, seven reason buckets and eight dataset/file/reason groups. Preparation produced 233 reason-homogeneous batches with a maximum of 50 records; 225 batches are full-size. The group hash remains only in private batch records, not in the aggregate manifest.

A separate integrity pass checked the batch directory against the original private queue and confirmed exact equality: all 11,378 source-row identities, locators, source hashes, reason buckets, statuses, tiers and group hashes matched. No duplicate source-row identities, missing rows, extra rows or altered metadata were found. The manifest exports no row locators, source hashes, lexical forms, definitions or source payloads. Private queue and batch files remain outside the repository. All records remain needs_review; no reviewer decisions were made. This confirms the prior 233-batch preflight estimate and supersedes the earlier note that actual artifact batching still needed to be run.

## Downloadable archive packaging verification (2026-12-14)

The handoff ZIP was independently inspected after upload. Archive SHA-256: `fef60f19417fa7f30dab137ccd8c3a083cbf23771efe01e7e4de722fcf77024d` (1,070,623 bytes). It contains the handoff README, manifest, and all 233 expected JSONL batch files; the ZIP also includes one harmless directory entry for `private-review-batches/`. The archive-level pass recomputed deterministic batch IDs and group ordering, checked descriptor/record batch-ID alignment, verified all 11,378 source-row locator identities are unique, confirmed the 50-record maximum and eight homogeneous groups, and found all 11,378 records remain `needs_review`. Manifest totals match. No raw lexical or definition fields were present. This archive-level check does not replace the earlier independent comparison against the original private source queue, which was completed before packaging.