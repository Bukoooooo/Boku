# 2026-12-11: Review schema acceptance-gate audit

## Finding and correction

A follow-up inspection of the first schema revisions found that the edit which introduced the separate learner-facing approval gate had removed the original `decision=accept` conditional block. JSON parsing alone did not catch this semantic regression.

The acceptance conditions have now been restored in both schemas and the final files were fetched and parsed again.

## Directed edge acceptance

An accepted edge must have:
- immediate-base status `direct` or `layered_intermediate`;
- morphology status `derivation` or `lexicalized_form`;
- semantic status `meaning_preserved_or_predictable`;
- at least one lexical evidence reference;
- non-empty rationale, reviewer, and review timestamp;
- `learner_facing_review_status=pending` at the moment the research decision is first accepted;
- `display_default=false` until a separate learner-facing review explicitly approves it.

Inflection-only, shared-root-only, unrelated, and unresolved edge candidates cannot pass this acceptance rule.

## Family membership acceptance

An accepted membership must have a non-empty boundary rationale, reviewer, and timestamp. If the basis is `shared_etymological_base` or `mixed`, at least one etymological evidence reference is required. Initial acceptance remains pending learner-facing review and cannot display by default.

## Display and production gates

A true `display_default` requires both `decision=accept` and `learner_facing_review_status=approved`. Both schemas hard-code `production_approved=false`; production authorization is outside these research schemas.

## Verification limits

Both files were fetched from the research branch and parsed as JSON after correction. The conditional logic was inspected structurally. A standards-compliant Draft 2020-12 validator and positive/negative fixture suite are still required before runtime use. In particular, cross-record artifact identity, source-row equality, duplicate decision IDs, and conflicts cannot be enforced by these per-record schemas alone.

## Scope

Research branch only. No workflow run, decision-ledger edits, production export, `main` change, or live deployment.
