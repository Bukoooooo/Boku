# Linguabase semantic duplicate and sense-join preservation

Date: 2026-12-13  
Status: implementation committed; pinned-source verification in progress.

## Policy

The semantic normalizer preserves source rows rather than silently discarding ambiguous keys:

| Source table | Ambiguity | Normalized treatment |
|---|---|---|
| `senses.core` | Duplicate word keys with conflicting sense-label payloads | Preserve every non-empty sense label as a separate `insufficient_evidence` assertion; retain row/ordinal identity. |
| `senses.core` | Repeated sense label within one source row | Preserve the repeated label assertion with a distinct ordinal and `insufficient_evidence`; keep the duplicate marker in the review queue. |
| `associations.core` | Duplicate word key with conflicting ranked lists | Preserve every valid association edge from each source row as `insufficient_evidence`. |
| `antonyms.core` | Duplicate word/axis key with conflicting lists | Preserve every valid axis-specific antonym edge as `insufficient_evidence`. |
| `sense_associations.core` | Duplicate word/sense key | Preserve valid ranked associations as `insufficient_evidence`. |
| `sense_associations.core` | Duplicate, missing or mismatched sense inventory join | Preserve non-empty sense-labelled associations as `insufficient_evidence`; record the join status. |

Unique and unambiguous rows remain candidate-status assertions. The helper `semantic_review_status` maps any unresolved source-key or sense-join reason to `insufficient_evidence`. No duplicate list is selected, merged or treated as independent corroboration.

## What remains a review item without an edge

Empty sense labels, empty association items, malformed antonym ratings, self-relations and repeated list items within a single source row remain locator/hash-only review items. The normalizer does not invent endpoints or repair malformed source values.

Assertion identity includes source row locator and rank/ordinal. Repeated sense labels in the same row therefore cannot collide on assertion ID.

## Release and validation safeguards

- Review-only assertions remain separate from candidate-status assertions in graph aggregation.
- No status is automatically changed to accepted or rejected.
- Source dataset/version, file, row locator/hash, licence, attribution and lineage remain attached.
- The local semantic relation JSONL is not uploaded. Public artifacts contain aggregate counts and locator/hash-only review queues.
- The full integration workflow must pass schema validation and aggregate graph reconciliation before the new source counts are treated as verified.
- No semantic relationship is imported into the production dictionary by this change.
