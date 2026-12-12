# Communicate family: tele- forms and adverb follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only lexical/POS follow-up. No graph edges, seed memberships, vocabulary rows, metadata, human decisions, approvals, or production data were changed.

## Scope

This note resolves two open items in the named-family validation queue: `communicatively` and the `telecommunicate / telecommunicator` pair. It distinguishes exact English lexical formation from historical borrowing and preserves conflicting source analyses.

## Evidence and candidate relations

| Form | POS | Evidence | Treatment |
|---|---|---|---|
| communicative | adjective | Historically entered from French `communicatif`, from the Latin participial stem `communicat-`; the surface form alone does not establish a modern English `communicate + -ive` formation. | Keep its borrowing history distinct from any later English reanalysis. |
| communicatively | adverb | Wiktionary explicitly gives `communicative + -ly`; Cambridge independently confirms adverb POS and the sense “in a way that relates to communication or the ability to communicate.” | Strong candidate immediate-base relation `communicative#adjective → communicatively#adverb`. |
| telecommunication | noun | Entered English from French `télécommunication`, formed with `télé-` + `communication`; Etymonline dates the English word to 1932. | Borrowed technical noun. Do not treat it as evidence that the verb `telecommunicate` was formed first. |
| telecommunicate | verb | Dictionary.com and Collins classify it as a back-formation from `telecommunications`. Wiktionary instead analyzes the transparent English form as `tele- + communicate`. | Preserve both source analyses. Lexical status and verb POS are supported, but the immediate-base pathway remains disputed. Do not select a single derivational edge automatically. |
| telecommunicator | noun | American Heritage Dictionary lists the noun as a form of `telecommunicate`; Dictionary.com and Collins also list it as a derived form. | Candidate agent noun `telecommunicate#verb → telecommunicator#noun`; retain pending exact word-formation/source-row validation. |

## Decision notes

1. **Communicatively:** accept the lexical/POS evidence as strong support for the adverb and its immediate adjective base. This is still a candidate relationship, not a human-approved graph edge.
2. **Telecommunicate:** the word is a dictionary-listed verb, but sources disagree on whether its historical formation is a back-formation from `telecommunications` or a transparent `tele- + communicate` compound. Store the alternative analyses as source-attributed evidence rather than flattening them into one claim.
3. **Telecommunicator:** authoritative dictionary evidence confirms noun status and its association with `telecommunicate`. Keep the proposed agent-noun relation pending.
4. **Telecommunication:** its French borrowing history is a separate route. Do not infer `telecommunication → telecommunicate` solely from spelling, nor treat `telecommunicate` as the source of the older noun.
5. No new English derivational edge is approved by this note. Existing pending status remains unchanged.

## Sources

- Online Etymology Dictionary, [communicative](https://www.etymonline.com/word/communicative): French/Latin borrowing history.
- Wiktionary, [communicatively](https://en.wiktionary.org/wiki/communicatively): explicitly `communicative + -ly`.
- Cambridge Dictionary, [communicatively](https://dictionary.cambridge.org/dictionary/english/communicatively): adverb POS and contemporary sense.
- Online Etymology Dictionary, [telecommunication](https://www.etymonline.com/word/telecommunication): French borrowing and `tele- + communication` history.
- Dictionary.com, [telecommunicate](https://www.dictionary.com/browse/telecommunicate): verb POS and back-formation analysis from `telecommunications`.
- Collins Dictionary, [telecommunicate](https://www.collinsdictionary.com/us/dictionary/english/telecommunicate): verb POS, back-formation analysis, and derived noun `telecommunicator`.
- Wiktionary, [telecommunicate](https://en.wiktionary.org/wiki/telecommunicate): alternative transparent analysis `tele- + communicate`.
- American Heritage Dictionary, [telecommunicate](https://www.ahdictionary.com/word/search.html?q=telecommunicate): verb and noun `telecommunicator`.

## Reproducibility and scope

This is an evidence note, not an import list. It does not add `telecommunicate`, `telecommunicator`, or `communicatively` to Boku's active vocabulary. It does not alter `data/research/named_family_external_evidence.json`, the human-decision ledger, or any source annotation.
