# Classified-affix edge decision ledger

**Status:** research-only. All missing decisions default to pending. No production approval is possible through this ledger.

## Scope

This ledger tracks edge-by-edge preliminary assessments and future human decisions for the clean classified-affix queue. The queue currently excludes the separate clean combining-form edge queue so the two ledgers do not duplicate edge IDs.

## Decision model

Preliminary assessments:

- `pending`
- `likely_valid_derivational_formation`
- `needs_sense_review`
- `likely_inflectional_or_non_derivational`
- `likely_wrong_analysis`
- `unresolved`

Human decisions:

- `pending`
- `approve_as_direct_derivation`
- `approve_as_layered_derivation`
- `retain_as_related_not_direct`
- `reject_as_false_analysis`
- `unresolved`

An approved edge requires an explicit human decision to approve it as direct or layered derivation, plus reviewer, date, and notes. A completed review is not itself production approval. `production_approved` must remain false.

## Validation

The compiler checks duplicate IDs, stale IDs, source/target/affix identity, source-row provenance, decision enums, required human-review metadata, and approval consistency. Edges missing from the ledger remain pending by default. The generated queue remains authoritative for the current review set.

## Safeguards

- The ledger does not change MorphyNet source relationships.
- Preliminary assessment is not a human decision.
- Form-level affix classification is not edge-level proof.
- No edge is automatically approved.
- No production vocabulary or application file is modified.


## Automated preliminary triage

The workflow runs `scripts/preassess_classified_affix_edges.py` before compiling the ledger. It applies a conservative table of reviewed affix senses and source-to-target POS transitions. Only explicit, expected combinations receive a positive preliminary candidate label. Ambiguous, layered, comparative, mixed-function, or unsupported transitions are routed to sense review or left pending.

This is not human review. Every generated entry keeps `human_decision: pending`, `human_review_status: pending`, `edge_approved: false`, and `production_approved: false`. The committed manual ledger overrides generated triage for matching edge IDs. New manual decisions must retain the exact affix ID, source, target, and source rows.


## First compiled triage snapshot

The generated classified-affix queue contains 6,799 edge records. The first automated triage snapshot records 5,392 likely derivational formation candidates, 991 sense-review cases, 412 pending cases, and 4 likely inflectional/non-derivational comparative-`-er` cases. All 6,799 human decisions remain pending and the compiled ledger reports zero edge approvals. This snapshot is generated from the queue and the committed manual override ledger; it is not a human-approved family dataset.


## Expanded classified-affix ledger snapshot

After adding the 31 ordinary-prefix classifications, the clean queue and generated ledger now contain 8,857 edges across 59 prefix and 34 suffix/final-combining-form labels. The conservative triage counts are 6,759 likely candidates, 1,201 sense-review cases, 893 pending, and 4 likely inflectional/non-derivational cases. All human decisions remain pending and the compiled ledger reports zero edge approvals. Prefix `in-` remains deliberately routed to sense review because of its negative and locative homonymous senses.


## Latest 10,205-edge compilation snapshot

The inventory overlay now covers 186 form labels (109 prefix, 77 suffix) and leaves 1,576 labels unclassified. The clean classified-affix queue and compiled ledger contain 10,205 edges. Automated preliminary assessments: 7,153 likely derivational candidates, 1,694 sense review, 1,353 pending, and 5 likely inflectional/non-derivational. All human decisions remain pending and zero edges are approved.


## Medical/scientific form expansion snapshot

The latest inventory overlay covers 216 labels (139 prefix, 77 suffix). The generated queue and compiled ledger contain 10,251 edges. Preliminary triage remains 7,153 likely candidates, 1,694 sense-review, 1,399 pending, and 5 likely inflectional/non-derivational. All human decisions remain pending and no edge is approved.


## Latest 10,555-edge snapshot

The current form overlay covers 269 labels (190 prefix, 79 suffix), leaving 1,493 unclassified. The generated clean queue and compiled ledger contain 10,555 edges. Automated preliminary statuses: 7,184 likely candidates, 1,847 sense review, 1,519 pending, and 5 likely inflectional/non-derivational. All human decisions remain pending and no edge is approved.


## 10,644-edge compilation snapshot

The inventory now covers 281 labels (199 prefix, 82 suffix), leaving 1,481 unclassified. The clean queue and generated ledger contain 10,644 edges. Preliminary statuses: 7,184 likely derivational candidates, 1,847 sense review, 1,608 pending, and 5 likely inflectional/non-derivational. All human decisions remain pending; no edge is approved.


## 10,693-edge ledger snapshot

The current inventory contains 316 reviewed labels (229 prefix, 87 suffix), leaving 1,446 unclassified. The generated queue and compiled ledger contain 10,693 edges. Preliminary statuses: 7,184 likely candidates, 1,924 sense review, 1,580 pending, and 5 likely inflectional/non-derivational. All human decisions remain pending; no edge is approved.
