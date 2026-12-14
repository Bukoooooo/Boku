# Model-assisted triage of the 32 strongest source-only family leads

Date: 2026-12-14  
Research branch: `research/dataset-integration-2026-12-12`  
Evidence checkpoint: [Etymology-DB acquisition and audit run 49209382437](https://github.com/Bukoooooo/Boku/actions/runs/49209382437)

## Scope and POS correction

The compact shortlist contains 221 single-token source-only candidate/anchor pairs. Thirty-two rows now have both a direct OEWN derivation relation and a full POS match:
- 19 direct candidate-to-curated-family-base matches.
- 13 direct candidate-to-known-anchor matches.

This increased from 21 after correcting the OEWN adjective mapping. Boku's MorphyNet POS `J` is satisfied by either OEWN adjective label `a` or satellite-adjective label `s`; both are not required. Extra OEWN POS values do not invalidate a match. A candidate with source POS `N;V` and only OEWN noun POS remains partial, as expected.

All 32 are MorphyNet-derived candidate/family links. They are not 32 Etymology-DB confirmations. MorphyNet and Etymology-DB share Wiktionary lineage; OEWN has a distinct WordNet lineage.

The earlier [top-21 triage](SOURCE_ONLY_FAMILY_TOP21_TRIAGE_2026-12-14.md) remains valid for those 21 candidates, all of which are included here. Their relative order changed when the 11 partial-POS leads were promoted; use this top-32 document for the current ranking. This document adds the 11 newly promoted leads.

## Additional 11 leads

| Candidate | Boku status | Immediate anchor → family base | Source POS → candidate POS | Preliminary morphology | Human-review focus |
|---|---|---|---|---|---|
| `acting` | Already in Boku | act → act | N → J | `-ing` adjective from `act` | Existing headword, so review the family link only. OEWN adjective sense supports a lexicalized adjective; keep it separate from gerund/participle senses. |
| `educative` | New vocabulary candidate | educate → educate | V → J | `-ive` adjective | Plausible formation meaning educational or producing education. Less common than `educational`; check whether Boku needs both. |
| `informatory` | New vocabulary candidate | inform → inform | V → J | `-atory` adjective | Plausible but uncommon/specialized. Compare with the more familiar `informative`; verify standalone current usage. |
| `moveable` | New vocabulary candidate | move → move | N → J | `-able` adjective | Spelling variant of `movable`. Prefer a variant/alias policy over duplicating a separate family node if Boku already has the standard form. |
| `reliant` | New vocabulary candidate | rely → rely | V → J | `-ant` adjective | Strong family candidate. Preserve the spelling change from `rely` and distinguish `reliant` from `reliable`. |
| `successive` | New vocabulary candidate | successor → succeed | N → J | `-ive` adjective | Strong lexical relation, but clarify the path through `successor/succession`; its sequence/following sense is not the same as being successful. |
| `usable` | New vocabulary candidate | use → use | V → J | `-able` adjective | Strong and transparent derivation. |
| `useable` | New vocabulary candidate | use → use | N → J | `-able` adjective | Variant spelling of `usable`; do not create a duplicate family member if the standard form is already represented. |
| `wondrous` | New vocabulary candidate | wonder → wonder | N → J | `-ous` adjective | Strong formation, but literary or elevated in register. Check learner-level usefulness. |
| `reactionary` | New vocabulary candidate | reaction → act | N → J | `-ary` adjective | Strong link through `reaction`, not directly from `act`. The political/social sense is specialized; preserve the immediate anchor path and review register. |
| `differential` | Already in Boku | difference → differ | N → J | `-ial` adjective | Existing headword, so review the family link only. Multiple general and mathematical senses should not be conflated. |

## Updated aggregate interpretation

- 32 direct-relation/full-POS leads: 19 family-base links and 13 anchor-pair links.
- 26 are new vocabulary candidates.
- 6 are already in Boku and need family-link review only: `creature`, `succession`, `variance`, `applicability`, `acting`, and `differential`.
- The previous 11 partial-POS relation leads are now full matches after the adjective-label correction.
- One non-relation headword-only row, `believing`, remains partial because MorphyNet supplies both noun and verb POS while OEWN attests only the noun POS.
- OEWN relation/POS evidence remains a prioritization signal, not proof of sense identity, derivational correctness, or learner suitability.

## Human-review boundary

These are model-assisted notes, not human decisions. Do not copy them into `review_decision`, `reviewed_by`, or `reviewed_at`. The official review CSV remains blank until a human reviewer checks the lexical status, spelling, immediate derivational path, POS, sense, and learner suitability. No vocabulary or family data is imported by this triage.


## Excluded borderline case: `believing`

`believing` is deliberately not in the 32-row pack. MorphyNet supplies candidate POS `N;V` with the `-ing` suffix and flags `possible_inflection_or_gerund`; OEWN attests only the noun POS, and no direct OEWN derivation pair is present. It is already in Boku. Treat this as an existing-word family-link question, likely gerund/participle or lexicalized noun, not a new derivational family addition. Any acceptance would require explicit human explanation and the documented inflection override; the current evidence does not justify promotion.


## Linguabase core cross-check

The latest enriched packet finds 30 of these 32 candidates in Linguabase core v1.1. The two absent candidates are `acceptation` and `informatory`. This is only a weak familiarity/editorial signal; it does not validate a derivation or guarantee learner suitability. Core presence also includes uncommon or specialized words, so inspect the actual familiarity score/rank and sense evidence rather than treating a core hit as approval.
