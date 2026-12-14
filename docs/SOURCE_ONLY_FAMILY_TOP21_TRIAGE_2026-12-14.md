# Model-assisted triage of the 21 strongest source-only family leads

Date: 2026-12-14  
Research branch: `research/dataset-integration-2026-12-12`  
Evidence checkpoint: [Etymology-DB acquisition and audit run 49207843911](https://github.com/Bukoooooo/Boku/actions/runs/49207843911)

## Scope and decision boundary

> **Historical ranking note:** This document records the first 21 leads before the OEWN adjective-label correction. All 21 candidates remain within the expanded 32-lead set, but the current ranking and expanded review set are in [SOURCE_ONLY_FAMILY_TOP32_TRIAGE_2026-12-14.md](SOURCE_ONLY_FAMILY_TOP32_TRIAGE_2026-12-14.md).


This is a model-assisted linguistic triage of the first 21 rows in `source-only-family-review-oewn-priority.csv`. Each row has a direct Open English WordNet derivation relation plus a full POS match, either to the curated family base (10 rows) or to a known Boku family anchor (11 rows).

All 21 are MorphyNet-derived candidate/family links. They are not 21 Etymology-DB confirmations. Etymology-DB and MorphyNet share Wiktionary lineage, and OEWN is a separate WordNet-lineage source.

The notes below are preliminary reviewer guidance only:
- No `review_decision`, reviewer identity, or review timestamp is assigned.
- No row is accepted, rejected, or imported.
- Existing Boku headwords are distinguished from new vocabulary candidates.
- Sense glosses are paraphrased rather than copied. OEWN and Princeton WordNet attribution must remain with the source evidence packet.
- A candidate can be a valid derivation and still be too rare, technical, polysemous, or editorially unsuitable for Boku.

## Triage

| Candidate | Boku status | Immediate anchor → family base | Preliminary morphology | Human-review focus |
|---|---|---|---|---|
| `acceptation` | New vocabulary candidate | accept → accept | `-ation` noun from a verb | Plausible derivation. Check whether the intended sense is current and useful; the source records several senses, including specialized or uncommon uses. |
| `comforter` | New vocabulary candidate | comfort → comfort | `-er` agent/instrument noun | Strong formation. Separate the person-who-comforts sense from the bedding sense; do not attach every sense indiscriminately. |
| `creature` | Already in Boku | create → create | Lexicalized `-ure` noun | Family link is plausible but less transparent synchronically. This is a family-link review, not a new headword addition. |
| `dependant` | New vocabulary candidate | depend → depend | `-ant` person noun | Plausible noun formation. Check regional spelling and distinguish the noun `dependant` from adjective `dependent`; avoid duplicate spelling treatment. |
| `dependency` | New vocabulary candidate | dependent → depend | `-ency/-cy` abstract noun | Strong family candidate. Check which senses belong in a learner dictionary; the word has technical and political uses as well as general dependence. |
| `governance` | New vocabulary candidate | govern → govern | `-ance` abstract noun | Strong and productive-looking relation. Confirm the intended meaning is administration or exercise of governing authority. |
| `knower` | New vocabulary candidate | know → know | `-er` agent noun | Morphologically clear, but relatively formal/rare. Check learner usefulness and whether a definition adds value beyond `person who knows`. |
| `mover` | New vocabulary candidate | move → move | `-er` agent noun | Strong formation. Polysemous; distinguish a person who moves something, a person who moves house, and specialized senses. |
| `succession` | Already in Boku | success → succeed | `-ion` noun with stem/meaning history | Family relationship is plausible but needs careful sense review. The common sequence/following sense should not be confused with the modern meaning of `success`. |
| `variance` | Already in Boku | vary → vary | `-ance` abstract noun | Strong derivation. Check general and mathematical senses separately; this is a family-link review. |
| `reactant` | New vocabulary candidate | react → act | `-ant` noun within the `act/react` family | Morphologically plausible. It is a chemistry term, so label its domain and assess whether technical vocabulary belongs in the intended Boku tier. |
| `applicability` | Already in Boku | applicable → apply | `-ity` noun from an adjective | Strong derivation. The source and OEWN evidence connect the adjective and noun; keep the path through `applicable` visible. |
| `inapplicability` | New vocabulary candidate | inapplicable → apply | `in-` + adjective + `-ity` | Strong nested derivation. Preserve the negative prefix and the intermediate adjective; do not reduce it to a simple `apply + -ity` edge. |
| `believability` | New vocabulary candidate | believable → believe | `-able` + `-ity` | Strong nested derivation. Preserve the intermediate adjective and review the distinction between believability and credibility. |
| `unfriendliness` | New vocabulary candidate | unfriendly → friend | `un-` + `-ly` + `-ness` | Strong nested derivation. Preserve the intermediate adjective and all three word-building steps. |
| `helplessness` | New vocabulary candidate | helpless → help | `-less` + `-ness` | Strong nested derivation. Preserve the adjective `helpless` as the immediate base. |
| `knowledgeability` | New vocabulary candidate | knowledgeable → know | `-able` + `-ity` | Morphologically plausible but uncommon. Verify standalone lexical status and learner usefulness before accepting. |
| `mismanagement` | New vocabulary candidate | mismanage → manage | `mis-` + `-ment` | Strong nested derivation. Preserve the intermediate verb `mismanage`; check that the intended sense is poor or incorrect management. |
| `immovability` | New vocabulary candidate | immovable → move | `im-` + `-able` + `-ity` | Strong nested derivation. Preserve the adjective `immovable`; distinguish literal inability to move from legal/property uses. |
| `impossibility` | New vocabulary candidate | impossible → possible | `im-` + `-ity` | Strong nested derivation. Preserve the negative adjective as the immediate base. |
| `unpredictability` | New vocabulary candidate | unpredictable → predict | `un-` + `-able` + `-ity` | Strong nested derivation. Preserve the intermediate adjective and distinguish unpredictability from uncertainty. |

## Aggregate interpretation

- 21 strongest direct-relation/full-POS leads: 10 linked directly to curated family bases and 11 linked to known family anchors.
- 17 are new vocabulary candidates in the current queue.
- 4 are already in Boku and therefore need family-link review only: `creature`, `succession`, `variance`, and `applicability`.
- All 21 have a MorphyNet suffix relation and no common inflection-pattern flag. That flag is heuristic and does not prove derivation.
- OEWN relation/POS agreement raises review priority but does not prove that the relevant senses are identical or that a word is suitable for Boku.

## Recommended human-review order

1. Review the 4 existing-headword family links first; this avoids confusing family graph expansion with vocabulary growth.
2. Review the straightforward, high-utility derivations next: `governance`, `dependency`, `believability`, `helplessness`, `mismanagement`, `impossibility`, and `unpredictability`.
3. Give explicit editorial attention to rare, specialized, polysemous, or spelling-sensitive items: `acceptation`, `comforter`, `dependant`, `knower`, `mover`, `reactant`, and `knowledgeability`.
4. Keep multi-step derivations as paths through their intermediate forms rather than flattening every word directly to the oldest family base.

This report is not a completed human review. The official decision CSV must remain blank until a reviewer makes and records each decision under the documented review process.
