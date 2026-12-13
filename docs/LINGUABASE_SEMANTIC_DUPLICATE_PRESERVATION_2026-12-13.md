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

## Verified pinned-source preview

Standalone run `49061474221` passed on source revision `7251b0194967b607fb8126efce2d09b7c068e7ca` with **zero schema validation failures** and 32,264 locator/hash review items. It preserved 658,942 review-only assertions while leaving the previously validated candidate assertion counts unchanged:

| Assertion kind | Total emitted | Candidate status | Review-only |
|---|---:|---:|---:|
| Sense labels | 68,033 | 54,393 | 13,640 |
| Ranked associations | 1,419,260 | 1,195,453 | 223,807 |
| Axis-specific antonyms | 803,636 | 769,764 | 33,872 |
| Sense associations | 1,490,897 | 1,103,274 | 387,623 |
| **Total** | **3,781,826** | **3,122,884** | **658,942** |

The 32,264 review items cover duplicate word keys, duplicate word/axis and word/sense keys, duplicate sense inventories, non-empty sense-label mismatches, duplicate list items and self-relations. The queue counts reason entries, so a source row may contribute more than one review item. The uploaded artifact contains only aggregate counts and locator/hash review items; it exports no lexical forms or payloads and writes no semantic relation JSONL. The integrated graph rerun is still pending.

Artifact privacy check: the uploaded JSON and review-queue files were recursively inspected; neither contains lexical keys or source payload fields such as `word`, `sense`, `associate`, `form` or `segments`. Only aggregate metrics, source locators, row hashes and review reasons are published.
