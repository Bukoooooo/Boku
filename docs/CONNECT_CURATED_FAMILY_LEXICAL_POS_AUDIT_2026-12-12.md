# Connect curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Fifteen unique seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS metadata |
|---|---:|---|
| `connect` | Yes | verb |
| `connected` | Yes | adjective, verb |
| `connecting` | No | None |
| `connection` | Yes | noun |
| `connective` | Yes | adjective, noun |
| `connectivity` | Yes | noun |
| `connector` | No | None |
| `connectable` | No | None |
| `disconnect` | No | None |
| `disconnection` | No | None |
| `disconnected` | Yes | adjective, verb |
| `reconnect` | No | None |
| `reconnection` | No | None |
| `interconnect` | No | None |
| `interconnection` | No | None |

Six of fifteen unique forms are active, all with POS metadata. Nine are absent from both active vocabulary and POS metadata. The seed list repeated `connectivity`; it is counted once here.

## Historical and morphological findings

1. **`connect`** entered English in the mid-15th century from Latin `conectere`, formed from assimilated `com-` ("together") + `nectere` ("bind, tie"). It was temporarily displaced by `connex` and re-established in English in the late 17th century. It is a borrowing, not a native English root formed from `con-` plus an independently active English `nect`.
2. **`connection`** entered through Old French `connexion` from Latin `connexionem`, a noun of action from `conectere`. The spelling shifted from `connexion` to `connection` under influence from `connect` and analogous `-ection` spellings. It is historically a borrowing, not safely modeled as a newly coined English `connect + -ion` edge.
3. **`connected`** is the past participle of `connect`, also lexicalized as an adjective meaning joined or linked. Keep its verbal inflection distinct from its adjective lexeme/sense.
4. **`connecting`** is the present participle/gerund form of `connect`; it is absent from Boku's active vocabulary and POS metadata. Do not count it as a derivational family member merely because it is a word form.
5. **`connective`** is an English formation from `connect + -ive`, attested in the 1650s. Its adjective and noun uses should be kept distinct. Historical sources explicitly distinguish it from a hypothetical Latin-based `connexive`.
6. **`connectivity`** is formed from `connective + -ity`, attested in 1872. Its immediate base is `connective`, not directly `connect`.
7. **`connector`** is an agent/instrument noun formed from `connect + -or`; absent from Boku. Its technical device sense is especially relevant to vocabulary coverage but should not be assumed to be present.
8. **`connectable`** is the regular adjective `connect + -able`; absent from Boku.
9. **`disconnect`** is formed with the negative/separative prefix `dis- + connect`; absent from Boku. The verb is attested later than the noun `disconnection` in some accounts, so chronology should not be reduced to an assumed verb-first chain.
10. **`disconnection`** is attested in the 18th century, initially often spelled `disconnexion`, and analyzed as `dis- + connection`. It is absent from Boku.
11. **`disconnected`** is the past participle of `disconnect`, also lexicalized as an adjective. Keep its verbal inflection distinct from its adjective use.
12. **`reconnect`** is `re- + connect`, "connect again or anew", recorded in the 18th century. It is absent from Boku.
13. **`reconnection`** is the corresponding noun of action from `reconnect`; absent from Boku.
14. **`interconnect`** is `inter- + connect`, "connect mutually or intimately", attested in the 19th century. It is absent from Boku.
15. **`interconnection`** is the noun associated with `interconnect`, attested earlier than the verb in some historical records. Preserve this chronology rather than forcing a universal verb-to-noun sequence.

## Provisional relation map

- Historical borrowing: Latin `conectere → connect`.
- Historical borrowing: Old French/Latin `connexion/connexio → connection`.
- English derivation: `connect → connective → connectivity`.
- English derivation: `connect → connector`.
- English derivation: `connect → connectable`.
- English prefixation: `dis- + connect → disconnect`; `dis- + connection → disconnection`.
- English prefixation: `re- + connect → reconnect → reconnection`.
- English prefixation: `inter- + connect → interconnect → interconnection`.
- Inflection/participle: `connect → connected/connecting`; `disconnect → disconnected`.

These are research conclusions, not approved graph edges. In particular, `connection` and `disconnection` have historical borrowing/formation pathways that should not be flattened into simplistic suffix chains. Participles are not derivational edges unless a separate lexicalized adjective sense is being modeled.

## Sources

- Etymonline, [connect](https://www.etymonline.com/word/connect): Latin source, history of `connect`, and related forms.
- Etymonline, [connection](https://www.etymonline.com/word/connection): Old French/Latin borrowing and spelling history.
- Etymonline, [connective](https://www.etymonline.com/word/connective): English `connect + -ive` formation.
- Etymonline, [connectivity](https://www.etymonline.com/word/connectivity): `connective + -ity` immediate-base analysis.
- Etymonline, [disconnection](https://www.etymonline.com/word/disconnection): `dis- + connection` and historical spelling.
- Etymonline, [reconnect](https://www.etymonline.com/word/reconnect): `re- + connect` formation.
- Etymonline, [interconnect](https://www.etymonline.com/word/interconnect): `inter- + connect` formation and interconnection history.
- Oxford English Dictionary extract, [connection/connexion](https://files.pca-cpa.org/pcadocs/2019-28/Ukraine%20-%20Consolidated%20Legal%20authorities/UAL-49.pdf#page=25): Latin noun-of-action and French comparison.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report preserves the borrowing history of `connection`, distinguishes participles from lexicalized adjectives, and records chronology cautions for the negative and reciprocal branches.
