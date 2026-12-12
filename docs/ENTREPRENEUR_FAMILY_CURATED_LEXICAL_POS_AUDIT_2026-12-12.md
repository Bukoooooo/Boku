# Entrepreneur curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** The five curated forms *entrepreneur, entrepreneurial, entrepreneurialism, entrepreneurship,* and *entrepreneurially*, plus the attested variant *entrepreneurism*.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or `main`.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| entrepreneur | noun | Borrowed from French *entrepreneur*, agent noun of *entreprendre* “undertake” | Treat as the family anchor and historical borrowing. Do not treat it as an English suffixal formation from *enterprise* without preserving its French history. |
| entrepreneurial | adjective | `entrepreneur + -ial` | Etymonline dates it to 1915 and explicitly gives this formation. |
| entrepreneurially | adverb | `entrepreneurial + -ly` | Dictionary.com directly records adverb POS and meaning; Oxford-derived lexical sources list it as a derivative of *entrepreneur*. Its immediate base is the adjective, not the noun directly. |
| entrepreneurialism | noun | `entrepreneurial + -ism` | Wiktionary explicitly gives this formation; Cambridge independently confirms noun POS and defines it as the ability/skills associated with starting businesses. |
| entrepreneurship | noun | `entrepreneur + -ship` | Wiktionary gives this formation; a scholarly book preview describes the suffix *-ship* as added to *entrepreneur*. Etymonline records the word as related to *entrepreneur*. |
| entrepreneurism | noun | Variant synonym of *entrepreneurialism* | Dictionary.com records it as a noun meaning *entrepreneurialism*. It is not one of the curated spellings and should not be added to the group automatically. |

## Source evidence

1. **Entrepreneur:** Etymonline describes the modern English noun as a reborrowing of French *entrepreneur*, an agent noun from Old French *entreprendre*. Oxford Learner's Dictionaries independently gives the French origin and the noun sense.  
   Sources: [Etymonline: entrepreneur](https://www.etymonline.com/word/entrepreneur), [Oxford Learner's Dictionaries: entrepreneur](https://www.oxfordlearnersdictionaries.com/us/definition/english/entrepreneur).

2. **Entrepreneurial:** Etymonline explicitly analyzes the adjective as *entrepreneur + -ial* and dates the form to 1915. Dictionary.com independently identifies the adjective and its origin from *entrepreneur + -ial*.  
   Sources: [Etymonline: entrepreneurial](https://www.etymonline.com/word/entrepreneurial), [Dictionary.com: entrepreneurial](https://www.dictionary.com/browse/entrepreneurial).

3. **Entrepreneurially:** Dictionary.com classifies it as an adverb and gives the meaning “in an entrepreneurial way”; Collins lists it among the derived forms of *entrepreneur*. This supports the intermediate adjective node in the derivational chain.  
   Sources: [Dictionary.com: entrepreneurially](https://www.dictionary.com/browse/entrepreneurially), [Collins: entrepreneur](https://www.collinsdictionary.com/dictionary/english/entrepreneur).

4. **Entrepreneurialism:** Cambridge confirms noun POS, uncountable usage, and its business-related meaning. Wiktionary explicitly analyzes it as *entrepreneurial + -ism*. Dictionary.com also lists it among the forms associated with *entrepreneurial*.  
   Sources: [Cambridge: entrepreneurialism](https://dictionary.cambridge.org/dictionary/english/entrepreneurialism), [Wiktionary: entrepreneurialism](https://en.wiktionary.org/wiki/entrepreneurialism), [Dictionary.com: entrepreneurial](https://www.dictionary.com/browse/entrepreneurial).

5. **Entrepreneurship:** Wiktionary explicitly gives *entrepreneur + -ship*. A scholarly book preview discusses the historical formation as adding *-ship* to *entrepreneur*. Etymonline lists entrepreneurship as related to *entrepreneur*.  
   Sources: [Wiktionary-derived entry: entrepreneurship](https://bigdict.org/define/e/entrepreneurship), [The Persistence of Entrepreneurship Myths: Reclaiming Enterprise (preview)](https://s3-euw1-ap-pe-df-pch-content-store-p.s3.eu-west-1.amazonaws.com/9781003226338/36e5f6ed-29b9-4422-9493-25c706c8b927/preview.pdf), [Etymonline: entrepreneur](https://www.etymonline.com/word/entrepreneur).

6. **Entrepreneurism:** Dictionary.com records it as a noun synonymous with *entrepreneurialism*. Collins lists *entrepreneurialism or entrepreneurism* as noun forms. It is a spelling variant/lexical alternative, not an additional derivational stage.  
   Sources: [Dictionary.com: entrepreneurism](https://www.dictionary.com/browse/entrepreneurism), [Collins: entrepreneur](https://www.collinsdictionary.com/dictionary/english/entrepreneur).

## Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| entrepreneur | Present | noun |
| entrepreneurial | Present | adjective |
| entrepreneurialism | Present | noun |
| entrepreneurship | Present | noun |
| entrepreneurially | Present | adverb |
| entrepreneurism | Absent | None |

All five curated words are active Boku entries with POS metadata. The related spelling *entrepreneurism* is externally attested but absent from active vocabulary and metadata. This is not an import recommendation.

## Derivation graph and WordCard safeguards

- Keep the chain `entrepreneur#noun → entrepreneurial#adj → entrepreneurially#adv`.
- Keep `entrepreneurial#adj → entrepreneurialism#noun`; do not attach *entrepreneurialism* directly to the noun *entrepreneur* if the immediate-base evidence supports the adjective intermediary.
- Keep `entrepreneur#noun → entrepreneurship#noun` as a separate suffixal branch.
- Preserve the French borrowing history of *entrepreneur* independently of its English derivatives.
- Treat *entrepreneurism* as an unattached variant/synonym candidate for *entrepreneurialism*, not as another suffixal descendant.
- The five active POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
