# Derivation review queue handoff readiness

Date: 2026-12-14  
Scope: MorphyNet English, UniMorph English derivations and Fixie English segmentation source rows.

## Executive result

The locator/hash-only relation audit artifact from workflow run `49040927886` was downloaded in a controlled GitHub Actions runner, flattened into source-row review records, prepared into bounded private batches, and verified against the exact source queue. The end-to-end preflight completed successfully in workflow run `49184143915`.

## Verified counts

| Measure | Result |
|---|---:|
| Pair-level review items | 4,606 |
| Source-row review records | 11,378 |
| MorphyNet source rows | 4,512 |
| UniMorph derivation source rows | 4,507 |
| Fixie source rows | 2,359 |
| Pair items with more than one non-empty source | 2,242 |
| Reason groups | 8 |
| Source files | 3 |
| Private batches at maximum size 50 | 233 |

The source-row identity check found no duplicate dataset/version/file/row-locator identities. Source locator and source-record-hash arrays were aligned. One pair item contained an optional UniMorph source entry with empty locator/hash arrays; the flattener now treats this as an absent source entry, not a malformed row. It still rejects pair items with no source rows.

## End-to-end verification

Workflow: https://github.com/Bukoooooo/Boku/actions/runs/49184143915

The runner performed these steps:
1. Downloaded the locator/hash-only audit artifact from run `49040927886`.
2. Flattened the nested pair-level queue using `flatten_relation_review_queue.py`.
3. Preserved a private `review_group_hash` so source rows from different datasets can be linked to the same pair.
4. Prepared 233 homogeneous batches, with no batch larger than 50 records.
5. Ran `verify_private_review_batches.py` against the original flat source queue.

Verified aggregate result:
- `verified = true`
- `source_queue_exact_match = true`
- `raw_lexical_fields_exported = false`
- `automatic_decisions_made = false`

The private queue and batch files were deleted from the ephemeral runner after verification. No review batch artifact was uploaded or committed. The workflow log contains aggregate counts only.

## Privacy and decision boundaries

- The original relation audit artifact contains pair hashes, reason codes, source row locators and source-record hashes, but no lexical forms.
- The flattened queue and private batches contain only source identifiers, file paths, row locators, source-record hashes, reason codes, status and optional group hash.
- `review_group_hash` is a linkage identifier, not anonymization. It remains private and is excluded from the aggregate manifest.
- The process makes no linguistic, editorial, legal or product decisions.
- Every record remains `needs_review`; no relation was accepted or rejected.

## Current handoff state

The pipeline is structurally ready for a qualified reviewer to work through the 233 batches in a controlled environment. To retain actual batch files for review, the authorized reviewer must run the documented local command sequence and keep the resulting directory private. The successful preflight deliberately does not preserve or publish those files.

See:
- `docs/PRIVATE_REVIEW_BATCH_PREPARATION_2026-12-13.md`
- `docs/PRIVATE_REVIEW_BATCH_INTEGRITY_2026-12-13.md`
- `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`

## Result

The derivation relation review handoff is structurally verified against the actual audit artifact. Human linguistic review has not started. Rights review, audience decisions, product-owner decisions and production authorization remain open.
