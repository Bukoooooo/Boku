# Hope curated-family lexical/POS and derivation-chain audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** The five curated forms *hope, hopeful, hopefully, hopeless,* and *hopelessly*, plus the related abstract nouns *hopefulness* and *hopelessness*.  
**Status:** Research-only. No active vocabulary, POS metadata, curated membership, graph edge, approval, or `main` change.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| hope | noun, verb | Historical English noun and verb; the adjective formations select the noun sense | Keep noun and verb as distinct POS nodes. Morphological evidence for *hopeful* specifically selects the noun, not the homophonous verb. |
| hopeful | adjective; also noun | `hope#noun + -ful` | Etymonline dates adjective use to c. 1200 and explicitly gives *hope (noun) + -ful*. The noun use is separately recorded from 1720 and must not be merged with the adjective. |
| hopefully | adverb | `hopeful#adjective + -ly` | Etymonline records the adverb from the 1630s and gives the adjective as its base. The sentence-adverb use “it is hoped” is a later semantic/pragmatic development (attested 1932), not a different morphological formation. |
| hopeless | adjective | `hope#noun + -less` | Etymonline records it from the 1560s and explicitly gives *hope (noun) + -less*. |
| hopelessly | adverb | `hopeless#adjective + -ly` | A direct adjective-to-adverb chain; Etymonline lists it as a related form under *hopeless*. |
| hopefulness | noun | `hopeful#adjective + -ness` | Wiktionary and WebDictionary explicitly give this immediate base. |
| hopelessness | noun | `hopeless#adjective + -ness` | Etymonline lists it as a related form under *hopeless*; Wiktionary gives the transparent adjective-plus-*ness* analysis. |

## Morphological evidence and source notes

- Etymonline directly analyzes *hopeful* as *hope (noun) + -ful*, *hopefully* as *hopeful + -ly*, and *hopeless* as *hope (noun) + -less*. It dates the key forms and distinguishes the later sentence-adverb use of *hopefully*.  
  Sources: [Etymonline: hopeful](https://www.etymonline.com/word/hopeful), [Etymonline: hopefully](https://www.etymonline.com/word/hopefully), [Etymonline: hopeless](https://www.etymonline.com/word/hopeless).

- The morphological selection rule is important: the suffix *-ful* attaches to nouns, and a university morphology teaching resource uses *hopeful* as an example and explicitly says the base is the noun *hope*, not the homophonous verb.  
  Source: [Introduction to Morphology, University of Western Ontario](https://instruct.uwo.ca/french/813b/Chapter2.pdf#page=5).

- Wiktionary explicitly analyzes *hopefulness* as *hopeful + -ness*. WebDictionary independently gives the same origin and records that the word is uncommon in contemporary British books.  
  Sources: [Wiktionary: hopefulness](https://en.wiktionary.org/wiki/hopefulness), [WebDictionary: hopefulness](https://www.webdictionary.co.uk/words/hopefulness).

- Historical Etymonline evidence lists *hopelessly* and *hopelessness* as derivatives related to *hopeless*. The curated family contains the adverb *hopelessly*, but not the abstract noun *hopelessness*.  
  Source: [Etymonline: hopeless](https://www.etymonline.com/word/hopeless).

## Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked for exact spellings:

| Lemma | In curated group | Active vocabulary | Boku POS |
|---|---:|---|---|
| hope | Yes | Present | noun, verb |
| hopeful | Yes | Absent | None |
| hopefully | Yes | Present | adverb |
| hopeless | Yes | Present | adjective |
| hopelessly | Yes | Absent | None |
| hopefulness | No | Absent | None |
| hopelessness | No | Absent | None |

Only three of the five curated forms are active Boku entries. *Hopeful* is an important missing intermediate base for *hopefully*, while *hopelessly* is a missing derivative of the active adjective *hopeless*. The related nouns are source-attested but absent and are not proposed for automatic inclusion.

## Graph and WordCard safeguards

1. Preserve `hope#noun → hopeful#adj → hopefully#adv`; do not connect *hopefully* directly to the verb *hope*.
2. Preserve `hope#noun → hopeless#adj → hopelessly#adv`.
3. Keep the noun sense of *hopeful* separate from the adjective node if the dataset later adds that POS.
4. Treat *hopefulness* and *hopelessness* as separate adjective-to-noun derivatives, not as synonyms or inflections.
5. The missing *hopeful* base means Boku should not render a complete family chain as if all cards currently exist. A future WordCard may show a clearly labelled missing/intermediate lexical relation only if the product supports that state.
6. The evidence confirms source-led analyses, not automatic inclusion or approval of graph edges. All decisions remain pending.
