# Necessary-family lexical and POS spot check

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only lexical verification. No word, POS, edge, family membership, or production record is approved.

## Scope

This follow-up checks three forms named in the current validation queue: `necessitous`, `necessitously`, and `unnecessariness`. It also rechecks the immediate-base warning for `necessitate`.

## Findings

| Lemma | POS | Lexical evidence | Immediate-base interpretation |
|---|---|---|---|
| `necessitous` | adjective | Collins gives the adjective and defines it as needy/destitute; its entry also lists the derived forms `necessitously` and `necessitousness`. Dictionary.com independently gives adjective senses including needy, essential, and urgent. | The historical formation is associated with French `nécessiteux`; reference works also analyze it as `necessity + -ous`. Keep the French borrowing pathway visible rather than treating it as an unambiguous productive modern English suffixation. |
| `necessitously` | adverb | Collins explicitly lists `necessitously` as the adverbial derived form of `necessitous`. The Routledge Dictionary of Pronunciation for Current English separately records the headword and its adverb pronunciation. | `necessitous + -ly` is supported as the immediate English formation. It is rare/low-frequency and should not be treated as a core learner word without a separate inclusion decision. |
| `unnecessariness` | noun | Dictionary.com explicitly describes it as a word derived from `unnecessary` and supplies contemporary published examples. Historic Dictionary records it as a noun in four historical dictionaries from 1755 to 1860, with the definition “the state of being unnecessary; needlessness.” | `unnecessary + -ness` is the supported immediate-base path. It is a genuine lexical item, but rare and absent from Open English WordNet according to the historical-dictionary comparison. |
| `necessitate` | verb | Oxford Learner's Dictionaries identifies the verb and gives its origin as Medieval Latin `necessitat-`, from `necessitare`, based on Latin `necesse`. Etymonline traces the same Medieval Latin pathway and separately traces English `necessity` through Old French `necessité` from Latin `necessitas`. | Do not infer that the English noun `necessity` is the immediate English parent of `necessitate`. The MorphyNet `necessity → necessitate` record remains a source-attested candidate whose Latin pathway does not establish direct modern English derivation. |

## Sources

- Collins English Dictionary, [necessitous](https://www.collinsdictionary.com/dictionary/english/necessitous): adjective entry and derived forms `necessitously` and `necessitousness`; its American entry gives the origin as French `nécessiteux` or `necessity + -ous`.
- Dictionary.com, [necessitous](https://www.dictionary.com/browse/necessitous): adjective senses and word forms.
- Collins English Dictionary, [necessitous (American)](https://www.collinsdictionary.com/us/dictionary/english/necessitous): adjective, derived adverb and noun forms, and origin.
- Routledge, *Dictionary of Pronunciation for Current English*, [PDF entry page](https://ebis.waterboard.lk/documentation/agmdoc/Nilmini/Data_I/Desktop%20Data/Prounounciation%20Dic%202.pdf#page=918): records `necessitously` as an adverb headword.
- Dictionary.com, [unnecessariness](https://www.dictionary.com/browse/unnecessariness): explicitly identifies the word as derived from `unnecessary` and supplies contemporary usage examples.
- Historic Dictionary, [unnecessariness](https://historicdictionary.com/word/unnecessariness): four historical noun entries dated 1755–1860; also notes that Open English WordNet does not list the word.
- Oxford Learner's Dictionaries, [necessitate](https://www.oxfordlearnersdictionaries.com/us/definition/english/necessitate): verb POS, inflectional forms, definition, and Medieval Latin origin.
- Online Etymology Dictionary, [necessitate](https://www.etymonline.com/word/necessitate) and [necessity](https://www.etymonline.com/word/necessity): distinct English borrowing pathways from Medieval Latin/Latin and Old French/Latin.

## Boku implications

1. Preserve `necessitous` as an adjective and `necessitously` as an adverb; do not merge them as spelling variants.
2. If included in a learner-facing family, show `necessitously` under `necessitous`, while labelling the pair rare.
3. Preserve `unnecessariness` as a noun candidate under `unnecessary`; its historical and contemporary attestations support lexical existence, but do not establish that it belongs in the core vocabulary.
4. Keep `necessity` and `necessitate` historically related through Latin `necessitas`, but do not display the MorphyNet edge as a confirmed direct English derivation.
5. All four forms and relationships remain pending human review. No source row or raw POS annotation is rewritten by this note.


## Exact Boku dataset reconciliation

The following spellings were checked case-sensitively against the research branch's current `vocabulary.json` and `word-metadata.json`:

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `necessary` | Present | adjective, noun |
| `necessarily` | Present | adverb |
| `unnecessary` | Present | adjective |
| `necessity` | Present | noun |
| `necessitate` | Absent | None |
| `necessitous` | Absent | None |
| `necessitously` | Absent | None |
| `unnecessariness` | Absent | None |
| `necessitousness` | Absent | None |

This confirms that the four source-attested rare forms discussed above are not current searchable Boku entries. The four core forms shown as present already have POS metadata. `necessitate` is also absent, so no family card or graph node should be implied by its appearance in the external evidence ledger. `necessitousness` is included because Collins lists it as a derived form of `necessitous`; it remains a research candidate only.
