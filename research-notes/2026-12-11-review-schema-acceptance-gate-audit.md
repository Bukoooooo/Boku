# 2026-12-11: Review schema acceptance-gate audit

## Finding and correction

A follow-up inspection found that an earlier schema edit had removed the original `decision=accept` conditional block. A subsequent gate design also briefly made accepted records impossible to display because the acceptance rule required `display_default=false` while the display rule required an accepted record. JSON parsing alone cannot catch these semantic contradictions.

Both schemas now have distinct stages:
1. Research decision acceptance, with its own reviewer, rationale, and timestamp.
2. Separate learner-facing approval, with a different reviewer field and its own timestamp.
3. Display eligibility, which requires an accepted decision plus learner-facing approval.
4. Production authorization, which is not granted by these research schemas.

## Directed edge acceptance

An accepted edge must have:
- immediate-base status `direct` or `layered_intermediate`;
- morphology status `derivation` or `lexicalized_form`;
- semantic status `meaning_preserved_or_predictable`;
- at least one lexical evidence reference;
- non-empty rationale, reviewer, and review timestamp.

An accepted edge may remain pending learner-facing review. It can become display-eligible only after the separate learner-facing reviewer and timestamp are supplied and `learner_facing_review_status=approved`.

Inflection-only, shared-root-only, unrelated, and unresolved immediate-base candidates cannot pass the edge acceptance rule.

## Family membership acceptance

An accepted membership must have a non-empty boundary rationale, reviewer, and timestamp. If the basis is `shared_etymological_base` or `mixed`, at least one etymological evidence reference is required.

Membership display eligibility also requires separate learner-facing approval metadata. Membership acceptance does not imply acceptance of any directed edge.

## Display and production gates

A true `display_default` requires `decision=accept`, `learner_facing_review_status=approved`, a non-empty learner-facing reviewer, and a valid learner-facing review timestamp. A learner-facing rejection also requires its own reviewer and timestamp. Learner-facing approval is permitted only on a research-accepted record. Both schemas hard-code `production_approved=false`; production authorization is outside these research schemas.

## Automated tests

Added `tests/test_review_decision_schemas.py`, using Draft 2020-12 validation and format checking. Ten test groups cover:
- valid research accept records;
- rejection of inflection and missing edge evidence;
- display blocked until separate learner-facing approval metadata exists;
- shared-root membership requiring etymological evidence;
- mixed membership requiring both accepted-edge and etymological evidence;
- shared-root-only candidates rejected as directed derivation edges;
- derivational-network membership requiring at least one accepted edge reference;
- learner-facing rejection requiring its own review record;
- membership display blocked until separate approval metadata exists;
- production approval always rejected.

The workflow installs pinned `jsonschema==4.23.0` before running the existing unittest discovery command, so these tests join the normal research test suite. The workflow has not yet been run with these new tests; do not describe them as CI-passing until a run completes.

## Verification limits

Both schema files and the test file were fetched back from the research branch. Schema files parse as JSON, and their conditionals were structurally inspected. A successful CI run is still required to establish Draft 2020-12 conformance and test execution.

Cross-record artifact identity, exact source-row equality, duplicate decision IDs, stale edge references, and conflicting decisions cannot be enforced by these per-record schemas alone. Those require a later artifact-aware validator.

## Scope

Research branch only. No workflow execution, decision-ledger edits, production export, `main` change, or live deployment was performed as part of this audit.
