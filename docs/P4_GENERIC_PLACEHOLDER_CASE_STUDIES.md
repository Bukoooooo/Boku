# P4 generic-prefix placeholder case studies: current run #887

**Status:** diagnostic reconstruction only. The original source endpoint is unresolved in every row below; no source lemma is restored or approved.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** workflow #887, artifact `16426052095`; MorphyNet source SHA-256 `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`.  
**Current scope:** 11 P4 proposals with a generic prefix-source placeholder.

## Guardrail

The source endpoint in these records is a generic placeholder, not a usable lexical lemma. The candidate bases below are reconstructed from independent target etymologies. They are **not** replacements for the source endpoint and do not establish that the original MorphyNet proposal was correctly formed. Keep every raw source row, prefix annotation, POS code, and placeholder status unchanged until the exact upstream source row is recovered.

## Case studies

| Exact recorded proposal | MorphyNet row | Independent evidence | Candidate-base interpretation |
|---|---:|---|---|
| `[unresolved generic prefix source] → asweat#adjective` | 195100 | [Wiktionary](https://en.wiktionary.org/wiki/asweat) analyses *asweat* as `a-` (“at; in; on”) + *sweat*, with the dated sense “in a sweat; covered or soaked with sweat.” | Candidate base: *sweat*. This is a genuine historical adjectival formation, but the original source lemma is absent. The target's etymology cannot be used to rewrite the generic source placeholder. |
| `[unresolved generic prefix source] → befezzed#adjective` | 168483 | [Wiktionary](https://en.wiktionary.org/wiki/befezzed) analyses *befezzed* as `be-` + *fezzed*. The intermediate *fezzed* is itself *fez* + `-ed`. | Candidate base: *fezzed*, with deeper base *fez*. This is a layered formation, not simply `be-` + *fez*. Keep the intermediate participial form and do not reconstruct it into the missing source field. |
| `[unresolved generic prefix source] → bering#verb` | 144408 | [Wiktionary](https://en.wiktionary.org/wiki/bering) analyses *bering* as `be-` + *ring*, meaning to encircle something with a ring or similar circular object; a dated example occurs in Kipling's *Kim*. | Candidate base: *ring*. A historical/dialectal verb formation is supported. The target has multiple POS assignments in the lexical overlays, so preserve the run's verb annotation and its POS-review flag. |
| `[unresolved generic prefix source] → forehold#noun` | 82215 | [Wiktionary](https://en.wiktionary.org/wiki/forehold) analyses the nautical noun as `fore-` + *hold*, where *hold* means a ship's cargo compartment. | Candidate base: *hold* (noun, cargo-compartment sense). This is a direct compound with a specialized nautical sense. Keep separate from the verb proposal below. |
| `[unresolved generic prefix source] → forehold#verb` | 82216 | [Wiktionary](https://en.wiktionary.org/wiki/forehold) gives a separate verb sense from `fore-` + *hold* (“maintain; consider; believe”), meaning to hold or believe something beforehand. | Candidate base: *hold* (verb). This is a separate POS/sense pathway from the nautical noun. Do not merge the noun and verb source rows merely because the target spelling is identical. |
| `[unresolved generic prefix source] → heterodont#adjective` | 5162 | [Wiktionary](https://en.wiktionary.org/wiki/heterodont) analyses *heterodont* as `hetero-` + the combining form `-odont` (“tooth”). | Candidate structure: `hetero-` + `-odont`, not the naive remainder *dont*. This is a combining-form construction; the source placeholder cannot be reconstructed by stripping letters from the target. |
| `[unresolved generic prefix source] → megadiverse#adjective` | 107025 | [Wiktionary](https://en.wiktionary.org/wiki/megadiverse) analyses the adjective as `mega-` + *diverse*, possibly modelled after *biodiverse*. | Candidate base: *diverse*. A transparent modern prefixal formation, but the original source endpoint is still a generic placeholder. |
| `[unresolved generic prefix source] → petrodollar#noun` | 22085 | [Wiktionary](https://en.wiktionary.org/wiki/petrodollar) analyses *petrodollar* as `petro-` + *dollar*, referring to money earned from petroleum exports. | Candidate base: *dollar*. This is a technical/economic compound using the combining form `petro-`; do not treat the candidate base as recovered source data. |
| `[unresolved generic prefix source] → preformative#noun` | 102758 | [Wiktionary](https://en.wiktionary.org/wiki/preformative) analyses the grammatical term as `pre-` + *formative*, modelled after Late Latin *praeformativus*. [Webster's 1828 dictionary](https://www.1828.mshaffer.com/d/word/preformative) records the noun sense “a formative letter at the beginning of a word.” | Candidate base: *formative*. Preserve the grammatical/linguistic sense and note that later dictionaries also record *preformative* as a possible misspelling in other contexts. The missing source endpoint remains unresolved. |
| `[unresolved generic prefix source] → telenursing#noun` | 105943 | [Wiktionary](https://en.wiktionary.org/wiki/telenursing) analyses *telenursing* as `tele-` + *nursing*, referring to nursing services delivered through telecommunications. | Candidate base: *nursing*. This is a modern technical compound. The exact source lemma is absent and cannot be recovered from the target alone. |
| `[unresolved generic prefix source] → unforget#verb` | 148254 | [Wiktionary](https://en.wiktionary.org/wiki/unforget) analyses *unforget* as `un-` + *forget*, meaning not to forget or to remember again after forgetting. | Candidate base: *forget*. This is an informal verb formation with a reversal/negative sense. Preserve its informal label and do not treat the target etymology as a recovered MorphyNet source row. |

## Findings

- All 11 current P4 generic-prefix placeholder targets have independently documented candidate structures.
- The candidates range from transparent prefixation to layered derivation and combining-form construction.
- Two separate `forehold` rows have different POS values and different senses; they must remain distinct.
- `heterodont` is `hetero-` + `-odont`, not `hetero-` + *dont*.
- `befezzed` is layered through *fezzed*, itself *fez* + `-ed`.
- None of these notes identifies or repairs the missing source lemma.

## Decision status

- Current P4 generic-prefix placeholders researched: 11 / 11.
- Source rows modified: 0.
- Human decisions changed: 0.
- Approvals: 0.
- Rejections: 0.
- Production family edges created: 0.
