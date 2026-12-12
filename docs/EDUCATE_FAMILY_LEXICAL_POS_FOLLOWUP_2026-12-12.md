# Educate-family lexical/POS follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only. No dictionary, POS, graph, approval, or production records are changed.

## 1. Scope

This note checks `educationally`, `re-education`, and the participial/adjectival form `uneducated`.

## 2. Findings

| Form | POS | Evidence and immediate-base interpretation |
|---|---|---|
| `educationally` | adverb | Cambridge Dictionary labels it an adverb and points to `educational`; English Wiktionary explicitly gives `educational + -ly`. Preserve the immediate base as the adjective `educational`, not directly `education` or `educate`. |
| `re-educate` / `reeducate` | verb | Etymonline dates the verb to 1808 and explicitly analyzes it as `re- + educate`; Dictionary.com and Collins likewise give `re- + educate`. It means educate again/anew, with later specialized senses. |
| `re-education` / `reeducation` | noun | Oxford labels it an uncountable noun; Collins explicitly says it is derived from `re-educate`; Wiktionary gives `re- + education`. The English derivational path supported by Collins is `re-educate → re-education` (verb → noun), while a compositional prefix analysis `re- + education` is also transparent. Preserve source-specific analysis rather than asserting both as separate confirmed parent edges. |
| `uneducated` | adjective | Oxford explicitly labels it adjective and gives the sense “having had little or no formal education.” It is historically a negative-prefix + past-participle/adjectival formation. Keep the adjective lexeme/sense distinct from a passive verb phrase such as “was uneducated by the tutor.” |

## 3. Interpretation

### Educationally

The evidence supports the immediate-base chain:

`education → educational → educationally`

Do not flatten this into `education → educationally`. The direct parent for the adverb is the adjective `educational`.

### Re-education

The verb `re-educate` is a clear English prefixal formation from `educate`. The noun `re-education` is explicitly listed by Collins as derived from `re-educate`; Wiktionary also parses it compositionally as `re- + education`. For a directed English derivation graph, retain the Collins immediate-base candidate `re-educate → re-education`, and store the `re- + education` parse as an alternative morphological decomposition rather than a second unqualified parent edge. Keep spelling variants `re-education` and `reeducation` as orthographic variants of one lexical item unless the underlying Boku dataset deliberately treats them separately.

### Uneducated

Oxford's adjective label confirms a lexicalized adjectival use. The form also occurs as a participle in verbal constructions, so Boku should distinguish:
- adjective/sense: “having little or no formal education”;
- verb-form use: past participle of `uneducate` if that verb is independently attested and present in the data, or a passive construction if not.

Do not create an `uneducate` verb merely by back-forming from the adjective. The prefixal morphological explanation should be represented over the participial/adjectival form of `educate`, with the lexicalized adjective sense separately typed.

## 4. Sources

- Cambridge Dictionary, [educationally](https://dictionary.cambridge.org/dictionary/english/educationally): adverb POS and sense.
- English Wiktionary, [educationally](https://en.wiktionary.org/wiki/educationally): explicit `educational + -ly` analysis and adverb POS.
- Online Etymology Dictionary, [re-educate](https://www.etymonline.com/word/re-educate): dates the verb and explicitly gives `re- + educate`.
- Dictionary.com, [reeducate](https://www.dictionary.com/browse/reeducate): verb POS, meanings, and `re- + educate` origin.
- Collins English Dictionary, [reeducate](https://www.collinsdictionary.com/us/dictionary/english/reeducate): verb and derived noun `reeducation`.
- Oxford Learner's Dictionaries, [re-education](https://www.oxfordlearnersdictionaries.com/definition/english/re-education): noun POS and sense.
- Collins English Dictionary, [re-education](https://www.collinsdictionary.com/us/dictionary/english/re-education): explicitly says the noun is derived from `re-educate`.
- English Wiktionary, [reeducation](https://en.wiktionary.org/wiki/reeducation): noun POS and alternative `re- + education` analysis.
- Oxford Learner's Dictionaries, [uneducated](https://www.oxfordlearnersdictionaries.com/definition/english/uneducated): explicit adjective POS and lexical meaning.

## 5. Boku implications and limitations

1. Preserve `educational → educationally` as the immediate-base relation.
2. Preserve `educate → re-educate` as a direct prefixal formation.
3. Prefer `re-educate → re-education` for the directed English derivative candidate; retain `re- + education` as an alternative decomposition.
4. Preserve the hyphenated and solid spellings as variants unless Boku's source data distinguishes them.
5. Keep `uneducated` as an adjective candidate and as a participial form where appropriate; do not generate a back-formed verb `uneducate`.
6. This pass checks public dictionary POS and morphology, not exact Boku raw lexical rows. Dataset alignment remains pending before any data changes.
7. All relationships remain research-only. No production, approval, graph, vocabulary, or `main` changes.
