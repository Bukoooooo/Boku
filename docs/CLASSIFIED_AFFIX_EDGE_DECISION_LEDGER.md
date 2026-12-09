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
