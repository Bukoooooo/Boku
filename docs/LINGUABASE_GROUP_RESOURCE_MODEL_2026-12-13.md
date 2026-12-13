# Linguabase grouping-resource normalization contract

Date: 2026-12-13  
Source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Status: research-only; all resources require audience review.

## Scope

`research/datasets/normalize_linguabase_group_resources.py` converts four Linguabase source tables into the separate `schemas/group-resource.schema.json` model:

| Source table | Resource kind | Preserved structure |
|---|---|---|
| `topics.full` | `topic_group` | One resource per source row, retaining headword, sense, description, ordered members and all available quality/content metadata. |
| `categories.full` | `category_group` | Three separate resources per source row where target coverage exists: full `members`, `members_core`, and `members_loose`. |
| `category_antonyms.full` | `category_antonym_group` | Category and axis labels, opposite names, ordered opposite members and each member's 1-7 source rating. |
| `opposite_pairs.full` | `opposite_topic_pair` | Separate topic-A and topic-B labels and member arrays, with member roles retained; source score, axis, differentiation and member-strength metadata are preserved. |

## Important safeguards

- Group membership is not a lexical derivation, inflection, family edge or direct antonym edge.
- The category full/core/loose membership cuts remain distinct resources. No subset relationship is imposed.
- Repeated topic rows sharing a headword/sense key remain separate row-level resources; they are not collapsed as duplicates.
- Malformed category-antonym tokens or opposite-topic member lists prevent partial group emission and create locator/hash-only review items.
- Category CSV member parsing is quote-aware. A malformed list or a full-member count mismatch is not silently repaired.
- Each resource retains source dataset/version, file, row locator/hash, CC0 licence, attribution and lineage.
- Every resource is emitted with `status=needs_review`, `automatic_approval=false` and `audience_review_status=pending`.
- Content/sensitivity metadata and topic ratings are preserved as source annotations. They are not interpreted as proof of suitability.
- The normalizer can write lexical group JSONL only when explicitly requested. The current preview workflow does not request a lexical JSONL file; it validates resources in memory and publishes only aggregate counts and locator/hash-only review items.

## Coverage scope

The adapter is Boku-target scoped. Category and category-antonym/opposite-pair resources are retained only when their member lists intersect Boku's target vocabulary or curated family anchors. Topic resources are retained when their headword is in target scope. For retained resources, the complete source group membership is preserved locally, not just the Boku-matching members.

## Validation

Synthetic fixtures cover CSV quoting, malformed member rejection, distinct membership tiers, rating preservation, opposite-topic role separation, topic headword/sense/content metadata, non-target filtering and schema conformance. Passing fixture CI does not approve any source content.

The private normalization preview is a separate workflow. Its aggregate report is the evidence for actual source row counts, target-scoped resource counts, schema failures and malformed-record review counts. No group resource is imported into the learner-facing Boku application by this adapter.


## Topic member-count structural audit

A separate hash-only audit (run `49059985465`) checked all 49,266 Boku-target topic rows at the pinned revision. Every row had a valid member list whose length matched `member_count`; there were 2,842 duplicate `(headword, sense)` groups, which remain separate source resources. The review queue was empty. This validates structural member counts only; it does not resolve duplicate payloads, content suitability or audience policy.

## Expected target-scope coverage from prior structural audits

These are row-coverage expectations, not yet the group normalizer's verified output counts:

| Resource slice | Expected target rows |
|---|---:|
| Category full membership | 52,453 |
| Category core membership | 34,535 |
| Category loose membership | 38,367 |
| Category-antonym groups | 144,192 |
| Opposite-topic pairs | 146,672 |
| Topic groups | 49,266 |
| **Total expected resources** | **465,485** |

The structural audits verified member parsing and target coverage. The group-resource preview must independently confirm emitted counts and schema failures before these expectations are treated as normalized output.

## Verified private normalization checkpoint

Run `49060001914` passed: 465,485 target-scoped resources validated against the group-resource schema with zero schema failures and zero review-queue items. Actual counts match the structural audit expectations exactly: 49,266 topic groups, 125,355 category membership resources (52,453 full, 34,535 core, 38,367 loose), 144,192 category-antonym groups and 146,672 opposite-topic pairs. All remain needs_review and audience-pending. The workflow did not write lexical JSONL and uploaded only the aggregate report plus an empty locator/hash-only queue.
Source table row counts scanned by the verified run: 72,802 categories, 197,447 category-antonym rows, 162,942 opposite-pair rows and 373,382 topic rows. The target-scoped output counts above are separate from these full source row totals.

