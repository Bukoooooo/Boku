# Beauty / happy family lexical and morphology follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research interpretation only. No dictionary entry, POS, family membership, relation, human decision, or production approval is created.

## 1. Scope

This note addresses two open items in the named-family validation queue:

- the competing immediate-base analyses for `beautification`;
- the competing morphological parses for `unhappily`.

The purpose is to keep historical etymology, present-day morphological analysis, and learner-facing word-family navigation distinct.

## 2. Beauty family

### Lexical/POS findings

| Lemma | POS | Evidence | Research treatment |
|---|---|---|---|
| `beauty` | noun | Etymonline traces it through Anglo-French/Old French `beute/biauté` to Vulgar Latin `bellitatem`. | Treat as the English noun base for transparent later English formations, but preserve its borrowed history. |
| `beautiful` | adjective | Etymonline explicitly gives `beauty + -ful`. | Strong direct English derivation candidate: `beauty → beautiful`. |
| `beautify` | verb | Etymonline and Collins give `beauty + -fy`; Collins lists `beautification` as a derived form of the verb. | Strong direct English derivation candidate: `beauty → beautify`. |
| `beautification` | noun | Etymonline (and the Etymonline-derived entry reproduced by Ellen G. White Writings) gives `beauty + -fication`; English Wiktionary gives `beautify + -ication`, and identifies the noun as “making beautiful.” | Preserve competing analyses. Do not force a single immediate base into the directed graph without a source-specific decision. |

### Why the beautification question remains open

The sources describe two compatible but non-identical levels of analysis:

1. **Historical/etymological segmentation:** Etymonline analyzes the word as `beauty + -fication`. Its explanation of `-fication` says that the element forms action nouns from verbs in `-ficare`, and connects it historically with `-fy`.
2. **Transparent English word-family analysis:** Wiktionary analyzes the word as `beautify + -ication`. Collins lists `beautification` among the derived forms of the verb `beautify`.

These do not justify flattening the item into two simultaneous, equally certain direct-parent edges. The historical analysis can describe the formation's components and deeper structure, while the verb-to-noun analysis captures a plausible immediate English derivational relation. The evidence reviewed here does not conclusively settle whether the 17th-century coinage was formed directly from the noun `beauty` with `-fication`, from the already-existing verb `beautify`, or was later reanalyzed in relation to that verb.

**Recommended graph treatment:** retain the candidate `beauty → beautification` with the Etymonline analysis and the candidate `beautify → beautification` with the Wiktionary/Collins analysis as competing source-linked hypotheses. Mark the immediate base unresolved pending stronger historical dictionary evidence (ideally OED entry text and dated citations). Do not count both as confirmed parents.

### Other beauty-family cautions

- `beautifully` is based on the adjective `beautiful`, not directly on `beauty`.
- `beautifier` is based on the verb `beautify`; its agent/instrument noun POS should be kept distinct from the verb.
- `beautification` is a noun of action/result. Do not confuse it with the inflectional forms `beautified` and `beautifying`.
- `beauteous` has a separate `beauty + -ous` analysis and is now largely poetic/rare; do not use it as an intermediate base for `beautiful`.

## 3. Happy family: unhappily

### Lexical/POS finding

`unhappily` is an adverb. Etymonline explicitly preserves two possible formations:

- `un- + happily`; or
- `unhappy + -ly`.

English Wiktionary independently gives the same two equivalent segmentations. Etymonline records the word from the late 14th century, with early senses including “by ill fortune” and “wretchedly,” and later uses including “not suitably or appropriately” and parenthetical “regrettably.”

### Recommended graph treatment

- Keep both analyses as source-attested competing hypotheses.
- Do not create two confirmed incoming derivation edges solely because a reference lists alternative parses.
- Preserve the POS transitions: `happy` adjective → `happily` adverb; `unhappy` adjective → `unhappily` adverb; and `happily` adverb → `unhappily` adverb under the alternative prefixal analysis.
- Keep `unhappy` itself as `un- + happy`, and `happily` as `happy + -ly`.
- Do not treat `unhappily` as a simple inflection or as an adverb directly derived from the noun `happiness`.

## 4. Evidence and limitations

Sources consulted:

- Online Etymology Dictionary, [beautification](https://www.etymonline.com/word/beautification): gives `beauty + -fication` and dates the noun to the 1630s.
- Online Etymology Dictionary, [beautify](https://www.etymonline.com/word/beautify): gives `beauty + -fy`.
- Online Etymology Dictionary, [beautiful](https://www.etymonline.com/word/beautiful): gives `beauty + -ful`.
- Online Etymology Dictionary, [beauty](https://www.etymonline.com/word/beauty): documents the Old French/Anglo-French borrowing history.
- Online Etymology Dictionary, [-fication](https://www.etymonline.com/word/-fication): explains the action-noun element and its relation to verbs in `-ficare`.
- Collins English Dictionary, [beautify](https://www.collinsdictionary.com/us/dictionary/english/beautify): verb POS, meaning, and derived forms including the noun `beautification`.
- English Wiktionary, [beautification](https://en.wiktionary.org/wiki/beautification): gives `beautify + -ication` and noun POS/meaning.
- Etymonline, [unhappily](https://www.etymonline.com/word/unhappily): explicitly gives both `un- + happily` and `unhappy + -ly`, with historical senses.
- English Wiktionary, [unhappily](https://en.wiktionary.org/wiki/unhappily): independently records the same alternative parses and adverb POS.
- Etymonline, [unhappy](https://www.etymonline.com/word/unhappy): gives `un- + happy`.

Limitations: the sources in this pass establish lexical category and alternative analyses, but do not provide a full OED historical entry or a direct inspection of Boku's current raw vocabulary/POS rows. The next exact-data pass should check the relevant spellings and POS labels against the pinned Boku vocabulary dataset before any inclusion or graph decision.

## 5. Boku implementation guidance

1. In the research graph, preserve both `beautification` hypotheses with source-specific provenance and an unresolved immediate-base status.
2. In a learner-facing WordCard, show `beautification` as a noun related to the beauty/beautify group, but do not visually imply that both direct-parent analyses are confirmed.
3. Show `unhappily` as an adverb with both parse explanations available in the morphology detail, while keeping the default family view uncluttered.
4. Preserve the directed and typed relationships for `beautifully`, `beautifier`, and the two `unhappily` analyses; never collapse them into one flat undirected family list.
5. Keep all findings pending human review. No source data or production files were changed.
