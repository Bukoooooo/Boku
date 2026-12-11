# 2026-12-11: Directed-path membership validation

## Validator rule

The research-only artifact-aware validator checks that a membership decision based on `derivational_network` or `mixed` has a directed path from at least one declared anchor node to the member node. The path may use only edge IDs listed in that membership record, and every listed edge must independently have an accepted edge decision.

This prevents an unrelated but independently accepted edge from being used to justify a family membership. Shared-etymological-base memberships remain separate: they rely on etymological evidence and do not fabricate a directed derivation path. Mixed memberships require both kinds of support.

## Test coverage

The schema and validator suites include 20 dedicated test methods. The latest full research workflow ran **254 repository tests**, all passing, and the Python syntax check also passed. The corrected directed-path fixtures explicitly use the derivational-network basis, including:
- rejection of an unrelated accepted edge;
- acceptance of a valid multi-anchor/multi-parent route.

The workflow also completed all research build steps and uploaded the full artifact successfully.

## Verified run

- Workflow run: 48716320295 (run #1066)
- Commit tested: 25929ac75ddb141b987ebd29af40584709bd97ab
- Result: success
- Artifact: boku-word-family-research, ID 16489640671, size 472282191 bytes
- Branch: `research/word-family-expansion-2026-12-09`

## Scope and limits

This remains research-only. A schema-valid accepted research decision is not production approval. The validator does not automatically approve words, edges, or memberships. No human review ledger has been populated by this work, and no production graph or live website has been changed.
