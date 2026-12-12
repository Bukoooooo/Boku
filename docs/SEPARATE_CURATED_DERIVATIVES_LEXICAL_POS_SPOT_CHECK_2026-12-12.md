# Separate-family curated derivatives lexical/POS spot-check

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** *separateness, separableness, separably, separability, separatism, separatist, separatistic, separationist, separationism, separatrix, separative,* and *separatively*.  
**Boku snapshot:** Exact spelling lookup in the research-branch `vocabulary.json` and POS lookup in `word-metadata.json`.  
**Status:** Research-only. Existing vocabulary and POS values were observed, not edited. No relation edges or human decisions were approved.

## Lexical/POS findings and source-led relation treatment

| Lemma | POS | Evidence and immediate base | Relation classification |
|---|---|---|---|
| separateness | noun | Wiktionary gives `separate + -ness`; Oxford confirms noun POS and meaning. | English adjective-to-noun derivation. |
| separableness | noun | Etymonline lists it as a related form of *separable*; Wiktionary analyzes `separable + -ness`. | English derivation, uncommon; immediate base *separable*. |
| separably | adverb | Wiktionary explicitly gives `separable + -ly`. | English adjective-to-adverb derivation. |
| separability | noun | Oxford confirms noun POS; its Word Family links it with *separable*. The exact segmentation is less explicit in the consulted Oxford entry. | Candidate *separable + -ity*; retain as source-supported but not overstate the immediate historical pathway. |
| separatism | noun | Etymonline explicitly gives `separate + -ism`. | English derivation. |
| separatist | noun, adjective | Etymonline and Wiktionary give `separate + -ist`; Oxford confirms both POS. | English derivation; preserve both POS. |
| separatistic | adjective | Collins lists it as a derived form of *separatist*; the Century Dictionary explicitly gives `separatist + -ic`. | English derivation, formal/rare. |
| separationist | noun, adjective | Etymonline and Dictionary.com give `separation + -ist`; Collins confirms noun/adjective use. | English derivation from *separation#noun*, not directly from *separate*. |
| separationism | noun | Wiktionary explicitly gives `separation + -ism`; Collins confirms noun POS and synonymy with *separatism*. | English derivation from *separation#noun*, not directly from *separate*. |
| separatrix | noun | Etymonline traces it to Late Latin *linea separatrix*, feminine of *separator*. | Historical technical borrowing; not a modern English *separate + -trix* formation. |
| separative | adjective | Etymonline traces it through French *séparatif* from Late Latin *separativus*. | Borrowing/history relation, not a direct modern English suffix edge. |
| separatively | adverb | Wiktionary gives `separative + -ly`; the base adjective is historically borrowed. | English adverb derivation from *separative#adjective*. Rare. |

## Evidence notes

- **separateness / separableness / separably:** Oxford confirms *separateness* as a noun. Wiktionary gives *separate + -ness*. Etymonline lists *separableness* and *separably* as related forms under *separable*; Wiktionary supplies the explicit immediate-base analyses *separable + -ness* and *separable + -ly*. [Oxford: separateness](https://www.oxfordlearnersdictionaries.com/definition/english/separateness) · [Wiktionary: separateness](https://en.wiktionary.org/wiki/separateness) · [Etymonline: separable](https://www.etymonline.com/word/separable) · [Wiktionary: separably](https://en.wiktionary.org/wiki/separably).
- **separability:** Oxford confirms noun POS and its meaning, while listing it in the *separate* word family. The consulted entry does not itself settle a full historical segmentation. Keep *separable + -ity* as a plausible synchronic candidate rather than claiming a proven English coinage. [Oxford: separability](https://www.oxfordlearnersdictionaries.com/definition/english/separability).
- **separatism / separatist:** Etymonline explicitly gives *separate + -ism* for *separatism* and *separate + -ist* for *separatist*. The Century Dictionary independently analyzes *separatist* from *separate + -ist* and confirms noun/adjective use. [Etymonline: separatism](https://www.etymonline.com/word/separatism) · [Century Dictionary: separatist](https://en.wikisource.org/wiki/The_Century_Dictionary/Separatist) · [Oxford: separatist](https://www.oxfordlearnersdictionaries.com/definition/english/separatist_1).
- **separatistic:** Collins lists the adjective as a derived form of *separatist*; the Century Dictionary gives the explicit segmentation *separatist + -ic*. [Collins: separationism](https://www.collinsdictionary.com/dictionary/english/separationism) · [Century Dictionary: separatistic](https://en.wikisource.org/wiki/The_Century_Dictionary/Separatist).
- **separationist / separationism:** Etymonline gives *separation + -ist* for *separationist* and links *separationism* as related. Wiktionary explicitly gives *separation + -ism* for *separationism*; Collins confirms the noun and its relation to *separatism*. [Etymonline: separationist](https://www.etymonline.com/word/separationist) · [Wiktionary: separationism](https://en.wiktionary.org/wiki/separationism) · [Collins: separationism](https://www.collinsdictionary.com/dictionary/english/separationism).
- **separatrix / separative / separatively:** Etymonline traces *separatrix* to Late Latin *linea separatrix* and *separative* through French from Late Latin. Wiktionary gives *separative + -ly* for *separatively*. Preserve the borrowed base and the later English adverb formation as separate layers. [Etymonline: separate](https://www.etymonline.com/word/separate) · [Wiktionary: separatively](https://en.wiktionary.org/wiki/separatively).

## Exact Boku active-dataset reconciliation

All twelve spellings are present in the active vocabulary and all have POS metadata:

| Lemma | Boku POS |
|---|---|
| separateness | noun |
| separableness | noun |
| separably | adverb |
| separability | noun |
| separatism | noun |
| separatist | noun, adjective |
| separatistic | adjective |
| separationist | noun |
| separationism | noun |
| separatrix | noun |
| separative | adjective |
| separatively | adverb |

This confirms lexical coverage, not the correctness of every historical or derivational relation. In particular, *separatrix* and *separative* should not be represented as ordinary modern English suffixal children of *separate*. *Separationist* and *separationism* branch from *separation*, while *separatist* and *separatism* branch from *separate*.

## WordCard and graph safeguards

1. Keep the two branches distinct: `separate → separatist → separatistic` versus `separate → separation → separationist/separationism`.
2. Do not collapse *separative* and *separatist*: one is a historical French/Latin borrowing and the other is an English derivative of *separate*.
3. Preserve *separatrix* as a technical borrowing, not an English productive suffix example.
4. Label rare/technical items rather than presenting all twelve as core vocabulary.
5. The existing Boku POS arrays are recorded as-is; no spelling, POS, membership, or edge was changed.
6. All graph/human decisions remain pending.
