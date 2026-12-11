# 2026-12-11: Review decision schemas, gates, and implementation caveats

## Status

Two research-only JSON Schema files have been added under `schemas/`:

- `edge-review-decision.schema.json`
- `family-membership-review-decision.schema.json`

Both were fetched back from the research branch and parsed as JSON after the final update. This confirms file integrity and JSON syntax, not full JSON Schema conformance or runtime integration.

## Separation of decisions

The edge schema identifies one exact directed graph edge by its stable `edge_id`. The membership schema identifies one exact family/node membership candidate using `family_id + node_id`. Neither schema permits one decision to cascade into the other.

Both records require a provenance snapshot including branch, commit SHA, workflow run ID, artifact ID, artifact filename and SHA-256, source dataset name/version/hash, and license. Missing provenance must block a non-pending decision in the eventual validator.

## Safety gates represented

- Research decision values are explicit: pending, accept, reject, quarantine, and needs_sense_split.
- `display_default` is false for pending and non-accepted decisions.
- A true `display_default` requires an accepted decision and `learner_facing_review_status=approved`.
- `production_approved` is fixed to false in these research schemas. Production approval requires a separate future contract and process.
- Shared-etymological-root membership requires etymological evidence, but does not create a synthetic directed edge.
- Edge acceptance requires direct or layered-intermediate base status, derivational or lexicalized-form morphology, predictable/preserved meaning, lexical evidence, rationale, reviewer, and timestamp.
- Inflection-only, shared-root-only, and unresolved immediate-base candidates cannot be accepted as directed derivational edges.

## Known limitations and required next steps

1. The schemas are not yet wired into the workflow, review UI, or production importer.
2. JSON parsing is not a substitute for validating against a Draft 2020-12 implementation. Add a pinned validator dependency and automated schema tests before use.
3. The `format: date-time` keyword may be annotation-only in some validators. Configure format assertion or validate timestamps explicitly.
4. Add positive and negative fixtures for every decision state, including malformed provenance, source-row mismatches, duplicate decision IDs, multi-parent edges, shared-root membership, and attempted production approval.
5. Add cross-record validation that JSON Schema alone cannot express: referenced edge IDs must exist in the pinned graph artifact; all source rows must match the artifact's exact source-row set; node IDs/POS/endpoints must match; active decisions must not conflict; and membership/edge decisions must remain independent.
6. The current `production_approved=false` constraint is intentional. Do not relax it by editing these research schemas. A future production authorization schema must be separate, explicitly reviewed, and tested.

## Branch and scope

These files and this note are research-only on `research/word-family-expansion-2026-12-09`. No workflow execution was triggered by the docs/schema commits (`[skip ci]`). No code, decision ledger, `main`, production dataset, or live site was changed.
