# Multi-parent derivation audit: workflow #1116 artifact

**Date:** 2026-12-11  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Artifact:** `boku-word-family-research`, workflow run #1116, run ID `48765637984`, artifact ID `16512966487`  
**Scope:** Read-only structural analysis of the generated directed graph. This is not linguistic adjudication or approval.

## Executive result

The #1116 artifact contains **3,374 lexical nodes with more than one incoming relationship record**. These divide into:

- **2,765 nodes with at least two distinct parent nodes**.
- **609 nodes whose multiple incoming records repeat the same parent node**. These are multi-record cases, not multi-parent derivations; retain their source-row provenance but do not describe them as alternate parents.
- Of the 2,765 genuine multi-parent nodes, **77 have three or more incoming relationship records** (this is a record count, not necessarily a distinct-parent count).

This updates the older 2,696 multi-parent-target count in the earlier #48260082827 analysis. The artifact and generator snapshot differ, so the old count must not be reused as the current value.

## Exclusive structural partition of 2,765 multi-parent targets

Each target is assigned to one category using one representative edge per distinct source parent. The category describes source annotation shape only.

| Category | Targets |
|---|---:|
| Includes at least one curated-seed membership edge | 126 |
| Same affix type and exact affix label across distinct parents | 525 |
| Same affix type, different affix labels | 566 |
| Mixed affix types and/or other relation-kind combinations | 1,548 |
| **Total** | **2,765** |

The 126 curated-seed cases must not be treated as derivational multi-parent evidence. Curated seeds have no MorphyNet source row and remain a separate family-membership suggestion layer.

## Overlapping review-risk indicators

These counts overlap and must not be added together:

| Indicator | Targets |
|---|---:|
| At least one selected incoming edge is `review_required` | 2,061 |
| Distinct parents have more than one source-to-target POS transition | 2,133 |
| At least one selected edge uses a POS fallback because original POS is unknown | 259 |

A differing POS transition is not automatically wrong: convergent derivation can legitimately involve different source POS classes. It is a sense and formation review trigger. Likewise, `lexically_supported_candidate` is an automated lexical cross-reference status, not proof of derivation or learner suitability.

## Representative patterns to preserve for human review

- **Convergent suffixation / competing analyses:** `activation` has `activate → activation` and `active → activation` routes, alongside a curated seed from `act`. Preserve each route separately; do not treat the curated seed as a third proven derivation.
- **Distinct suffix labels / same target:** `absorbency` has candidate routes from `absorb`, `absorbance`, and a review-required route from `absorbent`. The source annotation and sense relation require separate checking.
- **Alternative morphological paths:** `circumnavigation` has a verb-to-noun `-tion` route from `circumnavigate` and a prefix route from `navigation`. These may describe different but related morphological analyses; retain both claims without flattening their direction.
- **Potentially misleading lexical resemblance:** `archduchess` has routes from `archduke`, `duchess`, and `duke`; the third route is flagged for review. Surface resemblance cannot decide which parent is linguistically appropriate.
- **Layered derivation:** `unacceptably` has a route through `acceptably` and another through `unacceptable`, plus a curated `accept` membership seed. The layered paths must remain distinct and should not be rendered as three equivalent direct parents.

These examples are selected to illustrate data-model requirements, not to endorse any individual edge.

## Implications for Boku and WordCard

1. The data model must support multiple incoming parent relationships for one canonical target word.
2. Store each directed edge independently with its own POS pair, morpheme, source rows, validation status, and evidence.
3. Deduplicate the target visually on a WordCard while retaining every approved path in the evidence layer.
4. Do not turn a curated seed into a directed derivation edge.
5. Do not treat multiple incoming records from one parent as multiple-parent derivation.
6. Do not automatically show all incoming edges. A lexical match, an automated candidate label, or graph connectivity is not human approval.
7. Distinguish direct derivations from layered paths. A two-step path must not be presented as a direct parent-child relationship.
8. Keep POS-specific lexical nodes separate, even when they share the same spelling.

## Artifact and pipeline qualification

The artifact's graph-generation and export stages completed successfully in run #1116. The overall workflow was later cancelled during the subsequent Linguabase audit step; later workflow stages were skipped. The figures in this memo are therefore specifically verified against the uploaded #1116 graph artifact, not a claim that the entire workflow completed.

## Decision and production safety

- No human edge or family-membership decisions were created by this analysis.
- No edge or family membership was approved or rejected.
- No production family graph, vocabulary, metadata, app runtime, or `main` branch was changed.
- All candidate edges and memberships remain review-only.
