# 2026-12-11: Directed-path validation for family membership decisions

## Change

The artifact-aware review validator now checks that a membership decision based on a derivational network or a mixed basis is actually connected to at least one declared anchor by a directed path.

The path may use only edge IDs explicitly listed in that membership record, and each referenced edge must independently have an accepted edge decision. This prevents a valid but unrelated edge elsewhere in the graph from being cited as support for a family membership.

Shared-etymological-base memberships remain distinct: they require their own etymological evidence and do not need or create a synthetic directed derivation path. Mixed memberships require both the directed path and etymological evidence through the existing schema and validator gates.

## Tests

The validator test suite now covers:
- a valid anchor-to-member directed path;
- rejection when the membership cites an unrelated accepted edge;
- acceptance of a multi-parent target when at least one declared anchor has a valid cited path;
- source-row exact-set matching;
- stale edge and anchor identifiers;
- artifact provenance mismatch;
- refusal to reuse a pending edge;
- missing graph endpoints and non-object decision records.

The schema and validator test modules together contain 20 test methods. The full research workflow is used to execute them with the pinned Draft 2020-12 dependency. This is still a research-only validator. It does not produce production approval, and no decision ledger has been populated.

## Scope

Changes are limited to the research branch. No edits to `main`, the website development branch, production data, or the live site.
