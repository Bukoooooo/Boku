# 2026-12-11: Edge and membership review decision record contract

## Status

Research-only contract for future human review tooling. It does not approve any candidate, change source evidence, or authorize production export. The existing empty decision ledgers remain unchanged.

## Why two decision ledgers are required

Boku has two distinct questions:

1. **Directed edge decision:** Is this specific source lexical item a valid immediate derivational base of this specific target lexical item?
2. **Family membership decision:** Should this lexical item belong to this explicit learner-facing family group, even if no direct derivational edge connects it to the anchor?

These decisions must never be substituted for one another. A valid edge does not automatically approve a whole family boundary. Shared-root or dictionary relatedness may support membership without proving a direct English derivation.

## Stable review identity

An edge decision must key to the exact graph `edge_id`, not a word pair alone. The graph exporter computes a stable ID from normalized endpoints, POS, relation type, morpheme, source rows, and evidence label. Because the ID is source-record-sensitive, a changed source row set or annotation creates a different edge identity and requires a new review record.

Required provenance snapshot on every decision:
- repository branch and commit SHA;
- workflow run ID and artifact ID;
- graph artifact filename and SHA-256;
- graph `edge_id`;
- exact source and target node IDs;
- all original source row IDs;
- source dataset name, version/hash, and license.

If any provenance field is unavailable, the decision remains pending. Never manufacture a row ID or silently substitute a newer artifact.

## Edge decision record

Recommended fields:

| Field | Requirement | Notes |
|---|---|---|
| `decision_id` | required | Stable ID for the review event, separate from graph edge ID |
| `edge_id` | required | Exact graph edge ID |
| `provenance` | required | Snapshot listed above |
| `source_node_id`, `target_node_id` | required | Exact graph node IDs |
| `source_lemma`, `target_lemma` | required | Display values copied from the artifact |
| `source_pos`, `target_pos` | required | Preserve unknown; never silently resolve |
| `source_rows` | required, may be empty only for curated evidence | Exact original row identifiers |
| `immediate_base_status` | required | `direct`, `layered_intermediate`, `shared_root_only`, `not_immediate_base`, `unresolved` |
| `morphology_status` | required | `derivation`, `inflection`, `compound_or_combining_form`, `lexicalized_form`, `other`, `unresolved` |
| `semantic_status` | required | `meaning_preserved_or_predictable`, `related_but_sense_mismatch`, `unrelated_or_false_friend`, `unresolved` |
| `lexical_evidence_refs` | required | Source + version + sense/entry identifier + concise relevant evidence |
| `decision` | required | `pending`, `accept`, `reject`, `quarantine`, `needs_sense_split` |
| `display_default` | required | Boolean; true only after accept and learner-facing review |
| `rationale` | required for non-pending | Concise explanation tied to evidence |
| `reviewer`, `reviewed_at` | required for non-pending | Human reviewer identity and timestamp |
| `second_review` | conditional | Required for disputed, high-impact, or policy-exception cases |

An `accept` decision is invalid unless immediate-base, morphology, semantic, lexical-evidence, and provenance fields are complete. An accepted inflection-only edge is invalid. A `shared_root_only` result cannot be accepted as a directed derivational edge. `display_default` must remain false for pending, rejected, quarantined, or sense-split records.

## Family membership decision record

Membership decisions use a separate identity: `family_id + node_id`. They must record:
- explicit family ID and display anchor(s);
- exact lexical node ID, lemma, and POS;
- membership basis: `derivational_network`, `shared_etymological_base`, or `mixed`;
- accepted edge IDs that connect the member, if any;
- etymological evidence and historical form/language when the basis is shared-root or mixed;
- boundary rationale and exclusions/near-neighbours considered;
- decision, reviewer, timestamp, and provenance snapshot.

A member may belong to more than one family only with explicit evidence and a separate membership decision for each family. A family may have multiple anchors. Shared-root membership must not generate a synthetic direct edge between anchors.

## Multi-parent target handling

A target with several incoming edges receives several independent edge decisions. Do not store one target-level accept/reject value that cascades to every parent.

A target-level summary may be derived after review, but it is not an authoritative decision ledger. The summary must retain:
- all incoming edge IDs;
- each edge's individual decision;
- any POS/sense split;
- unresolved paths;
- the derived summary outcome and the artifact revision from which it was calculated.

The target remains one lexical node/card even when it has multiple accepted formation paths.

## Validation invariants

Before a decision ledger can be consumed by a later pipeline:

1. Every non-pending decision resolves to exactly one edge or membership candidate in the cited artifact.
2. Artifact SHA, commit SHA, and workflow run are recorded and internally consistent.
3. Every edge decision preserves the exact full source-row set from the graph artifact.
4. A source-row mismatch invalidates the decision for automated use and returns it to review.
5. Accepted edge endpoints and POS exactly match the artifact; no silent endpoint substitution.
6. Accepted directed edges cannot be inflection-only, shared-root-only, or unresolved.
7. Rejected and quarantined edges remain in the research graph for auditability.
8. Membership approval does not imply edge approval, and edge approval does not imply membership approval.
9. Every production-facing item must pass an explicit, separate production approval gate. This research contract grants none.
10. Duplicate decision IDs and conflicting active decisions for the same candidate are validation errors, not last-write-wins updates.

## Current implementation gap

The current research branch contains:
- a directed graph exporter with deterministic edge IDs and source-row provenance;
- an empty family-boundary decision ledger;
- an empty classified-affix decision ledger;
- review documents describing edge and membership gates.

The checked-in ledgers do not yet provide a unified, versioned schema for edge decisions and family membership decisions. The exporter also assigns graph edge identity from the normalized source-row list, so the downstream review process must pin the exact artifact before decisions are recorded. A future implementation should add JSON Schema validation and fixture tests before generating any review worksheet.

## Required test fixtures before implementation

Use synthetic or extracted, provenance-preserving fixtures for:
- two valid alternate parents to one target;
- one valid parent plus one false/improper immediate-base parent;
- a layered derivation where the target's immediate base is another derived form;
- an inflectional participle incorrectly proposed as a derivational parent;
- same spelling with different POS;
- a shared-etymological-root membership with no direct edge;
- missing or changed source-row provenance;
- one node explicitly approved in two separate family groups.

Expected behavior: every edge decision remains independent, family membership remains independent, and no pending or invalid record can enter a learner-facing export.
