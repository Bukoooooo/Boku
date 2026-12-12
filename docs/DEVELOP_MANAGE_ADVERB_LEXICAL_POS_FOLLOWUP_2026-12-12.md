# Develop / manage families: adverb lexical and POS follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only lexical/POS follow-up. No graph edges, seed memberships, vocabulary rows, metadata, human decisions, approvals, or production data were changed.

## Scope

This note addresses two explicit open items in the named-family audit: `developmentally` and `managerially`. Both are dictionary-attested adverbs. Their immediate bases are adjectives, not the root verbs or nouns.

## Evidence and candidate relations

| Form | POS | Immediate base | Evidence and treatment |
|---|---|---|---|
| developmental | adjective | development | Oxford Learner's Dictionaries lists the adjective as the base form adjacent to `developmentally`; retain the adjective as its own lexical node. |
| developmentally | adverb | developmental#adjective | Oxford Learner's Dictionaries and Cambridge confirm adverb POS and the sense “in a way related to development.” Wiktionary explicitly gives `developmental + -ly`. Candidate edge only. |
| manager | noun | manage#verb | Agent noun; retain as a distinct noun node, not an inflection of manage. |
| managerial | adjective | manager#noun | Collins and Dictionary.com identify adjective POS and give `manager + -ial`. |
| managerially | adverb | managerial#adjective | Cambridge and Collins confirm adverb POS and the relation to managerial; Wiktionary explicitly gives `managerial + -ly`. Candidate edge only. |

## Directed morphology implications

The appropriate candidate paths are:

- `developmental#adjective → developmentally#adverb`
- `manage#verb → manager#noun → managerial#adjective → managerially#adverb`

Do not shortcut `manage → managerially`: the immediate base is the adjective `managerial`. Likewise, do not attach `developmentally` directly to `develop` or `development`; its immediate base is `developmental`.

The seed's presence of a form does not establish that the exact lemma is already in Boku's active vocabulary. This note only verifies dictionary status, POS, and immediate-base evidence. It does not approve import or graph membership.

## Sources

- Oxford Learner's Dictionaries, [developmentally](https://www.oxfordlearnersdictionaries.com/definition/english/developmentally): adverb POS and sense.
- Cambridge Dictionary, [developmentally](https://dictionary.cambridge.org/us/dictionary/english/developmentally): adverb POS and contemporary use.
- Wiktionary, [developmentally](https://en.wiktionary.org/wiki/developmentally): explicit `developmental + -ly` analysis.
- Collins Dictionary, [managerial](https://www.collinsdictionary.com/us/dictionary/english/managerial): adjective POS, `manager + -ial`, and derived adverb.
- Cambridge Dictionary, [managerially](https://dictionary.cambridge.org/us/dictionary/english/managerially): adverb POS and sense.
- Wiktionary, [managerially](https://en.wiktionary.org/wiki/managerially): explicit `managerial + -ly` analysis.
- Dictionary.com, [managerial](https://www.dictionary.com/browse/managerial): adjective POS, formation from manager, and managerially as an adverb.
- Historic Dictionary, [managerially](https://historicdictionary.com/word/managerially): historical and modern dictionary POS attestations.

## Review status

- Both adverb lemmas have direct dictionary evidence and confirmed POS.
- Both immediate-base relationships are supported by explicit word-formation evidence.
- These remain research candidates; no graph edge or human decision is approved.
- No vocabulary, metadata, curated family, or production file was changed.
