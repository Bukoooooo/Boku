# Linguabase group-resource normalization audit

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Workflow run: [49060001914](https://github.com/Bukoooooo/Boku/actions/runs/49060001914)  
Pinned source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Artifact: `boku-linguabase-group-resource-preview`

## Result

The Boku-target grouping-resource normalizer completed successfully. It processed four source tables and emitted aggregate resource counts for the 10,993-word target set.

| Source table | Source rows |
|---|---:|
| categories | 72,802 |
| category antonyms | 197,447 |
| opposite pairs | 162,942 |
| topics | 373,382 |

| Normalized resource type | Resource count |
|---|---:|
| Category-antonym group resources | 144,192 |
| Core category groups | 34,535 |
| Full category groups | 52,453 |
| Loose category groups | 38,367 |
| Total category group resources | 125,355 |
| Opposite-topic pair resources | 146,672 |
| Topic group resources | 49,266 |

## Source-table integrity and scale (independent artifact inspection)

The separate grouping-table audit rerun [49044959046](https://github.com/Bukoooooo/Boku/actions/runs/49044959046) was downloaded and inspected. It used the same pinned source revision and produced three table-level results:

| Source table | Rows | Duplicate full rows | Key member/list findings |
|---|---:|---:|---|
| categories | 72,802 | 0 | 3,623,325 parsed full-member entries; 679,490 target-member occurrences across 10,745 distinct target forms |
| category_antonyms | 197,447 | 0 | 1,383,824 opposite-name rating tokens and 4,060,021 opposite-member rating tokens; 793,609 target-member occurrences across 10,513 distinct target forms |
| opposite_pairs | 162,942 | 0 | 3,984,761 topic-A member entries and 4,097,992 topic-B entries; largest lists contain 969 and 875 members |

Additional integrity details:

- All 72,802 categories.members strings parsed as one CSV record, and the audit found no mismatch against the row's declared n_members count. No category-member parse/count review items were emitted.
- The 5,443,845 category-antonym rating tokens were all valid integers from 1 through 7. Their aggregate distribution was: 1 = 175; 2 = 6,675; 3 = 94,901; 4 = 779,250; 5 = 2,030,746; 6 = 1,763,756; 7 = 768,342.
- The category-antonym arrays contain nulls in 48 opposite_names rows and 182 opposite_members rows. These are source-level nulls, not malformed rating tokens; the audit did not infer replacement values.
- The largest opposite-topic member lists are substantial (969 and 875 entries). Group resources therefore need explicit UI limits or search/pagination if ever approved for learner use. The audit does not establish that every member is relevant or appropriate.
- The three source tables contain no duplicate full rows by the audit's exact row-hash comparison. This does not rule out semantically equivalent groups with different row payloads.

The artifact contains aggregate metrics and an empty locator/hash-only review queue. It contains no raw category names, words or source rows. These counts are structural evidence only, not content, audience or rights approval.

## Validation and safety status

- Schema failures: **0**
- Review-queue items: **0** under the structural checks implemented by this normalizer.
- Automatic approval: **false for every resource**.
- Audience review status: **pending**.
- Raw group payloads exported: **no**.
- Local group-resource JSONL retained: **no**.

A zero-item structural review queue does not mean the resources are linguistically or legally approved. The workflow validates the normalized resource shape and target scoping. It does not establish that a group is suitable for learner display, that its membership is correct, or that the source content can be redistributed.

## Interpretation boundary

These are grouping resources, not lexical assertions. They must not be converted into derivation, inflection, antonym, or word-family edges merely because their source labels or membership patterns look related. All normalized resources remain review-only and audience-review pending.

The aggregate artifact was downloaded and inspected. It contains only counts, schema status, source revision and the empty locator-only review queue. It contains no raw group payloads or lexical forms.

## Completion note

This closes the automated structural normalization preview for the Linguabase grouping-resource tables. It does **not** close human content review, licence review, product-scope decisions, or approval for production use.


## Latest normalization preview verification (2026-12-13)

The latest normalization preview [workflow 49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049) passed, and its dedicated normalizer tests [49076419047](https://github.com/Bukoooooo/Boku/actions/runs/49076419047) passed. The downloaded aggregate artifact reports 465,485 distinct emitted resources: 144,192 category-antonym groups, 125,355 category groups, 146,672 opposite-topic pairs and 49,266 topic groups. The category-group total is partitioned into core 34,535, full 52,453 and loose 38,367; these are tier views of the 125,355, not additional resources. There were zero schema failures and zero structural review-queue items. All records remain `needs_review`, automatic approval is false, and audience review remains pending. Artifact ZIP SHA-256: `bbc97b1fb4e0a08e163036398997b04e9b64011505d71f916f3ac481165ee39e`. Full artifact inventory and cross-workflow evidence are in `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md`.
