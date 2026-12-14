# Model-assisted review priority for the 32 source-only family leads

Date: 2026-12-14  
Research branch: `research/dataset-integration-2026-12-12`  
Basis: the focused 32-row OEWN/MorphyNet review pack and the top-32 triage report.

## Purpose and decision boundary

This document prioritizes the order of human review. It does **not** make linguistic decisions, fill the official review CSV, approve vocabulary, or authorize production imports. The tiers are editorial triage only.

The focused pack contains 32 direct OEWN relation/full-POS leads:
- 26 new-headword candidates;
- 6 existing Boku headwords needing family-link review only;
- 19 direct candidate-to-curated-family-base relations and 13 direct candidate-to-known-anchor relations.

OEWN relation and POS evidence improves review priority but does not establish sense identity, current usage, derivational transparency, or learner suitability. MorphyNet and Etymology-DB share Wiktionary lineage; do not count them as independent corroboration.

## Suggested review order

### Tier A — inspect first

These have relatively transparent formations and plausible general-English value. This is a queue order, not an acceptance recommendation.

| Candidate | Review focus |
|---|---|
| `governance` | Confirm the intended general sense and relation to `govern`. |
| `dependency` | Confirm immediate base/path through `dependent`; separate general from technical/political senses. |
| `reliant` | Verify the `rely → reliant` spelling change and keep distinct from `reliable`. |
| `usable` | Transparent `use + -able` formation; confirm preferred headword spelling. |
| `believability` | Preserve the intermediate adjective `believable`; distinguish from `credibility`. |
| `helplessness` | Preserve `helpless` as the immediate base. |
| `mismanagement` | Preserve `mismanage` as the immediate base and verify the negative/poor-management sense. |
| `impossibility` | Preserve `impossible` as the immediate base. |
| `unpredictability` | Preserve `unpredictable` as the immediate base. |
| `inapplicability` | Preserve `inapplicable` as the immediate base and the nested negative formation. |
| `comforter` | Strong formation, but separate the person and bedding senses. |
| `mover` | Transparent formation; review its multiple common senses. |

### Tier B — review with explicit lexical or sense checks

| Candidate | Review focus |
|---|---|
| `unfriendliness` | Valid-looking nested formation; assess whether the full form is useful at Boku's target level. |
| `immovability` | Preserve `immovable`; distinguish ordinary and legal/property senses. |
| `educative` | Compare usefulness with the more familiar `educational`; confirm contemporary usage. |
| `successive` | Trace the path through `successor`/related forms; do not conflate sequence with being successful. |
| `wondrous` | Literary/elevated register; consider learner value. |
| `reactionary` | Trace through `reaction`; political/social sense may be specialized. |
| `dependant` | Check regional noun spelling and distinguish noun `dependant` from adjective `dependent`. |
| `reactant` | Chemistry terminology; decide whether technical vocabulary belongs in the intended tier. |
| `succession` (existing) | Family-link review only; distinguish sequence/succession from modern `success`. |
| `variance` (existing) | Family-link review only; separate general and mathematical senses. |
| `applicability` (existing) | Family-link review only; preserve the path through `applicable`. |
| `differential` (existing) | Family-link review only; keep mathematical and general senses distinct. |

### Tier C — defer, alias, or require stronger lexical evidence

| Candidate | Reason to defer or special handling |
|---|---|
| `acceptation` | Uncommon/specialized senses; also one of the two top-32 candidates absent from Linguabase core. Core absence is not proof of invalidity. |
| `informatory` | Uncommon and less familiar than `informative`; absent from Linguabase core. Verify standalone contemporary use. |
| `knower` | Morphologically clear but formal/rare; demonstrate learner value. |
| `knowledgeability` | Uncommon; verify independent lexical status and usage before considering inclusion. |
| `moveable` | Spelling variant of `movable`; use an alias/variant policy rather than duplicate family membership. |
| `useable` | Variant of `usable`; do not create a duplicate family node. |
| `creature` (existing) | Family-link review only; lexicalized `-ure` relation is less transparent synchronically. |
| `acting` (existing) | Family-link review only; separate lexicalized adjective senses from gerund/participle uses. |

The six existing Boku headwords in the pack are `creature`, `succession`, `variance`, `applicability`, `acting`, and `differential`. They must not be counted as new vocabulary additions.

## Editorial safeguards

1. Review the six existing headwords separately from new vocabulary growth.
2. Do not count spelling variants as distinct family nodes. In particular, review `usable/useable` and `movable/moveable` under a consistent canonical-spelling policy.
3. Keep nested derivations as paths through their immediate intermediate forms; do not flatten every candidate to the oldest family root.
4. Do not accept a row solely because OEWN attests a headword or a derivation edge.
5. Require a human reviewer, timestamp, accepted family base, POS/morphology/sense rationale, and an explicit inflection assessment before an `accept_derivational` decision.
6. Keep all 32 in review-only status until the official decision template is completed and validated.

## Next dependency

The next meaningful milestone is a completed, attributable human review of the 32-row packet. Automated research can rank and enrich candidates, but it cannot supply the reviewer's identity or make the final editorial decision. No vocabulary, family graph, website, or `main` branch changes are authorized by this report.
