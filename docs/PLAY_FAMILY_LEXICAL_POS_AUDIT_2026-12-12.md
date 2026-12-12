# Play-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Play-family forms reconciled against exact active Boku vocabulary/POS metadata, with immediate-base and POS distinctions from the existing case study.  
**Status:** Research-only. No words, POS metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot: `vocabulary.json` (10,865 entries) and `word-metadata.json` (11,423 records), fetched from this branch.

| Spelling | Active vocabulary | POS metadata | POS |
|---|---:|---:|---|
| play | yes | yes | noun, verb |
| player | yes | yes | noun |
| playful | no | no | — |
| playfully | no | no | — |
| playfulness | no | no | — |
| playable | no | no | — |
| playability | no | no | — |
| replay | no | no | — |
| replayable | no | no | — |
| playing | yes | yes | noun, verb |
| played | yes | yes | adjective, verb |
| playmate | no | no | — |
| playhouse | no | no | — |
| playwright | no | no | — |

Five of fourteen checked forms are active, and all five have POS metadata. Nine are absent from both active vocabulary and metadata. Absence is not an import recommendation.

## Source-led lexical and morphological findings

1. **play:** The inherited English verb comes from Old English *plegan/plegian*; the noun is historically related but must remain a separate POS node. The verb and noun serve as different immediate bases for later derivatives. [Etymonline](https://www.etymonline.com/word/play).
2. **player:** An agent noun from the verb *play*. It is active in Boku as a noun. Keep it based on *play#verb*, not the noun. [Etymonline](https://www.etymonline.com/word/player).
3. **playful:** Formed from *play#noun + -ful*, not the verb. [Etymonline](https://www.etymonline.com/word/playful).
4. **playfully / playfulness:** Both are formed from the adjective *playful*: *playful + -ly* (adverb) and *playful + -ness* (noun). They are absent from Boku. [Wiktionary: playfully](https://en.wiktionary.org/wiki/playfully) · [Wiktionary: playfulness](https://en.wiktionary.org/wiki/playfulness).
5. **playable:** Formed from *play#verb + -able*. Its earlier “playful/sportive” sense is obsolete; the modern “capable of being played” sense developed later. Preserve the sense history. [Etymonline](https://www.etymonline.com/word/playable).
6. **playability:** Wiktionary records competing analyses: *play + -ability* or *playable + -ity*. Preserve both until a source- and sense-specific decision can be made. Do not flatten the form to *play + -ity*. [Wiktionary](https://en.wiktionary.org/wiki/playability).
7. **replay:** The verb is *re- + play#verb*; the noun is a later conversion from the verb. Keep the verb and noun nodes separate. [Etymonline](https://www.etymonline.com/word/replay).
8. **replayable:** Explicitly *replay + -able*; a candidate adjective derivative from the verb *replay*. [Wiktionary](https://en.wiktionary.org/wiki/replayable).
9. **playmate:** A compound of *play + mate*, not a suffixal derivative. [Etymonline](https://www.etymonline.com/word/playmate) · [Wiktionary](https://en.wiktionary.org/wiki/playmate).
10. **playing / played:** Active Boku metadata records multiple POS. Preserve verbal participle/inflectional forms separately from lexicalized noun/adjective senses. Do not infer a derivational edge merely because these forms appear in a word-family group.

## Candidate relation map and status

| Target | Proposed immediate base | Relation type | Status |
|---|---|---|---|
| player | play#verb | agent noun | Strong |
| playful | play#noun | suffixation (-ful) | Strong |
| playfully | playful#adjective | suffixation (-ly) | Strong |
| playfulness | playful#adjective | suffixation (-ness) | Strong |
| playable | play#verb | suffixation (-able) | Strong; sense history retained |
| playability | play#verb OR playable#adjective | competing suffixal analyses | Keep both pending |
| replay | play#verb | prefixation (re-) | Strong |
| replay#noun | replay#verb | conversion | Strong |
| replayable | replay#verb | suffixation (-able) | Source-supported |
| playmate | play#verb + mate#noun | compound | Not affixation |
| playing / played | play#verb | inflection / participle / lexicalized POS | Sense-aware typing |

## Review outcomes

- Maintain separate noun and verb nodes for *play*.
- Preserve the different base POS: *playful* comes from the noun; *playable*, *player*, and *replay* come from the verb.
- Keep the two documented *playability* analyses visible.
- Treat *playmate* as a compound and *replay#noun* as conversion from the verb.
- Active *playing* and *played* need sense-aware treatment, not a single undifferentiated morphology edge.
- No graph edge or family membership is approved for production. All 31 primary evidence-ledger human decisions remain pending.

## Sources

- [Etymonline: play](https://www.etymonline.com/word/play)
- [Etymonline: player](https://www.etymonline.com/word/player)
- [Etymonline: playful](https://www.etymonline.com/word/playful)
- [Etymonline: playable](https://www.etymonline.com/word/playable)
- [Etymonline: replay](https://www.etymonline.com/word/replay)
- [Etymonline: playmate](https://www.etymonline.com/word/playmate)
- [Wiktionary: playfully](https://en.wiktionary.org/wiki/playfully)
- [Wiktionary: playfulness](https://en.wiktionary.org/wiki/playfulness)
- [Wiktionary: playability](https://en.wiktionary.org/wiki/playability)
- [Wiktionary: replayable](https://en.wiktionary.org/wiki/replayable)
