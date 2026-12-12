# Develop-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Targeted develop-family forms reconciled against exact active Boku vocabulary and POS metadata, with immediate-base distinctions from the existing source-led case study.  
**Status:** Research-only. No words, POS metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot: `vocabulary.json` (10,865 entries) and `word-metadata.json` (11,423 records), fetched from this branch. Eighteen unique spellings were checked.

| Spelling | Active vocabulary | POS metadata | POS |
|---|---:|---:|---|
| develop | yes | yes | verb |
| development | yes | yes | noun |
| developer | yes | yes | noun |
| developed | yes | yes | adjective, verb |
| developing | yes | yes | adjective, noun, verb |
| developmental | yes | yes | adjective |
| developmentally | no | no | — |
| redevelop | no | no | — |
| redevelopment | no | no | — |
| redeveloped | no | no | — |
| underdeveloped | no | no | — |
| undeveloped | no | no | — |
| developmentalism | no | no | — |
| developable | no | no | — |
| developability | no | no | — |
| overdevelop | no | no | — |
| overdevelopment | no | no | — |

Six forms are active and all six have POS metadata. Eleven are absent from both active vocabulary and metadata. Absence is not an import recommendation.

## Source-led lexical and morphological findings

1. **develop:** Entered English through French *développer* / Old French *desveloper*, replacing an earlier form *disvelop*. Treat it as a borrowed English verb, not as a native English prefix-root combination. [Etymonline](https://www.etymonline.com/word/develop).
2. **development:** Explicitly formed in English from *develop + -ment*. The active Boku noun has POS metadata. [Etymonline](https://www.etymonline.com/word/development).
3. **developer:** An English agent noun from *develop*. The active Boku noun has POS metadata. [Etymonline](https://www.etymonline.com/word/developer).
4. **developmental:** Formed from the noun *development + -al*, not directly from the verb *develop*. It is active in Boku with adjective POS metadata. [Etymonline](https://www.etymonline.com/word/developmental).
5. **developmentally:** Explicitly formed from *developmental + -ly*. It is absent from the active vocabulary and metadata. Keep the immediate base as the adjective, not *development* or *develop*. [Wiktionary](https://en.wiktionary.org/wiki/developmentally).
6. **redevelopment:** Historical evidence records *re- + development* and dates the noun earlier than the verb *redevelop*. If included, it should branch from the noun *development*, not be forced under *redevelop*. [Etymonline](https://www.etymonline.com/word/redevelopment).
7. **redevelop:** Explicit *re- + develop*. Keep this verb branch distinct from the earlier noun *redevelopment*. [Etymonline](https://www.etymonline.com/word/redevelop).
8. **undeveloped / underdeveloped:** These are separate prefix-plus-participle forms: *un-* + the past participle of *develop* versus *under-* + the past participle. Preserve their separate meanings and lexicalized adjective senses. Neither is an ordinary suffixal derivation. [Etymonline: undeveloped](https://www.etymonline.com/word/undeveloped) · [Etymonline: underdeveloped](https://www.etymonline.com/word/under-developed).
9. **developed / developing:** Active Boku metadata assigns multiple POS values. These spellings must not be treated as a single undifferentiated derivative: verb inflection, participle, adjective, and lexicalized noun uses require POS/sense distinctions.
10. **developable / developability / overdevelop / overdevelopment / developmentalism:** These were checked for exact Boku presence, but this pass did not establish sufficient direct lexical-source evidence for their exact immediate-base analyses. Keep them outside approved edges pending separate lexical and sense review.

## Candidate relation map and status

| Target | Proposed immediate base | Relation type | Status |
|---|---|---|---|
| development | develop#verb | English suffixation (-ment) | Strong |
| developer | develop#verb | English agent noun (-er) | Strong |
| developmental | development#noun | English suffixation (-al) | Strong |
| developmentally | developmental#adjective | English suffixation (-ly) | Strong |
| redevelop | develop#verb | English prefixation (re-) | Strong |
| redevelopment | development#noun | English prefixation (re-) | Strong; historically earlier than verb |
| undeveloped | develop#verb participle | prefix + participle (un-) | Strong |
| underdeveloped | develop#verb participle | prefix + participle (under-) | Strong |
| developed / developing | develop#verb | inflection / participle / lexicalized POS | Sense-aware typing required |
| developable / developability | unresolved | suffixal derivation | Direct lexical source pending |
| overdevelop / overdevelopment | unresolved | prefixal derivation | Direct lexical source pending |

## Review outcomes

- Preserve the branching structure: *develop → development → developmental → developmentally*, alongside *develop → developer*.
- Keep *redevelop* and *redevelopment* as separate verb- and noun-based prefix branches.
- Do not collapse *undeveloped* and *underdeveloped*.
- The active *developed* and *developing* rows need sense-aware POS treatment; their presence does not prove a derivational family edge.
- Missing forms remain candidates, not import approvals.
- No graph edge or family membership is approved for production. All 31 primary evidence-ledger human decisions remain pending.

## Sources

- [Etymonline: develop](https://www.etymonline.com/word/develop)
- [Etymonline: development](https://www.etymonline.com/word/development)
- [Etymonline: developer](https://www.etymonline.com/word/developer)
- [Etymonline: developmental](https://www.etymonline.com/word/developmental)
- [Etymonline: redevelop](https://www.etymonline.com/word/redevelop)
- [Etymonline: redevelopment](https://www.etymonline.com/word/redevelopment)
- [Etymonline: undeveloped](https://www.etymonline.com/word/undeveloped)
- [Etymonline: underdeveloped](https://www.etymonline.com/word/under-developed)
- [Wiktionary: developmentally](https://en.wiktionary.org/wiki/developmentally)
