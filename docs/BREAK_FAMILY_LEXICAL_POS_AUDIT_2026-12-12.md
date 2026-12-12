# Break-family lexical and POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** 48 unique spellings checked against the branch snapshot of `vocabulary.json` (10,865 rows) and `word-metadata.json` (11,423 keys).  
**Boundary:** Research only. No vocabulary, metadata, family graph, approvals, or `main` changes.

## Dataset reconciliation

- **8/48** checked spellings are active vocabulary rows.
- Seven active rows are break-family forms; **brake** is an unrelated but etymologically adjacent spelling control.
- All eight active rows have POS metadata.
- **40/48** are absent from active vocabulary.
- No metadata-only records were found among these 48 spellings.

| Active spelling | POS metadata | Classification |
|---|---|---|
| break | noun, verb | Core lexeme |
| broke | adjective, verb | Irregular past form; adjective also lexicalized |
| broken | adjective, verb | Irregular participle; adjective also lexicalized |
| breakdown | noun | Compound / lexicalized noun |
| breakthrough | noun | Compound / lexicalized noun |
| breakfast | noun, verb | Phrase-derived compound; later verb conversion |
| outbreak | noun | Compound / lexicalized noun |
| brake | noun, verb | Related cognate/control, not a derivative of modern break |

## Absent spellings

The following 40 checked spellings have no active vocabulary row: `breaks`, `breaking`, `breaker`, `breakable`, `breakability`, `breakage`, `break-in`, `breakout`, `breakup`, `break-up`, `breakwater`, `breakneck`, `breakfasted`, `breakfasting`, `breakfastless`, `breakaway`, `breakawayism`, `unbreakable`, `unbreakably`, `unbreakability`, `unbroken`, `unbreak`, `heartbreak`, `heartbroken`, `heartbreaking`, `heartbreakingly`, `daybreak`, `windbreak`, `icebreaker`, `codebreaker`, `lawbreaker`, `rulebreaker`, `breakdance`, `breakdancer`, `breakpoint`, `break-even`, `break-even point`, `brakeable`, `braking`, and `braked`.

## Morphological and historical findings

### 1. break, broke, broken, breaking

The verb is inherited from Old English `brecan`, a strong verb. Its historical past was `bræc`, and its participle `brocen`; modern English has **broke** as the common past and **broken** as the participle. The older past form **brake** is now archaic/obsolete. `breaking` is an inflectional participle/gerund, not a separate derivational word. **Broke** also developed an adjective sense meaning insolvent, while **broken** has numerous lexicalized adjective senses. Do not collapse those adjective senses into the verb form without POS/sense information. [Etymonline: break](https://www.etymonline.com/word/break) [OUP: Break – Broke – Broken](https://blog.oup.com/2007/07/break/)

### 2. Derivatives: breaker, breakage, breakable

`breaker` is an agent/instrument noun formed with `-er`; it also has a lexicalized wave sense. `breakage` is formed from `break + -age`. `breakable` is formed from `break + -able`; further candidates `breakability`, `unbreakable`, `unbreakably`, and `unbreakability` require intermediate-base analysis (e.g. `breakable → breakability`; `unbreakable → unbreakably`), not direct flat links to `break`. These are absent from the active dataset and are not approved for import. [Etymonline: breaker](https://www.etymonline.com/word/breaker) [Etymonline: breakage](https://www.etymonline.com/word/breakage) [Etymonline: breakable](https://www.etymonline.com/word/breakable)

### 3. Compounds and phrasal formations

The checked forms include several transparent but lexically distinct compounds: `breakdown`, `breakthrough`, `breakout`, `breakup`, `break-in`, `breakaway`, `breakwater`, `breakneck`, `daybreak`, `windbreak`, `heartbreak`, and `outbreak`. Their semantic relations to the verb differ, and compounds should retain a compound/phrase-derived relation type rather than be treated as suffixal derivations. `breaker` compounds such as `icebreaker`, `codebreaker`, `lawbreaker`, and `rulebreaker` should be based on the agent noun `breaker` or the compound structure, not blindly attached to `break`.

### 4. breakfast is a phrase-derived compound

`breakfast` means the meal that “breaks the fast”; it arose from the verbal phrase `break fast`. The noun is active in Boku and also has a verb use, which developed later by conversion from the noun. The forms `breakfasted` and `breakfasting` are inflections of that verb, not derivatives of the verb `break`. The short vowel in the first element of `breakfast` reflects a common historical vowel pattern in compounds, also seen in `Christmas`, `holiday`, and `Monday`. [Etymonline: breakfast](https://www.etymonline.com/word/breakfast)

### 5. brake, breach, and brittle: related history, not straightforward modern derivation

`brake` (the stopping device) is historically related to `break`, and the older past form `brake` of the verb break creates an additional homographic ambiguity. The noun `brake` is not a modern inflection or derivative of `break`; it should be handled as a related historical cognate/lexeme. `breach` is historically related but entered English through French, while `brittle` has a separate Old English history associated with another verb `breotan` and should not be generated as a modern `break + -le` form. [OUP: Break and Brake](https://blog.oup.com/2010/06/break-and-brake/) [OUP: Break – Broke – Broken](https://blog.oup.com/2007/07/break/)

## Review conclusions

1. Keep the strong-verb inflection set `break / broke / broken / breaking` separate from derivation.
2. Preserve the lexicalized adjective uses of `broke` and `broken`.
3. Use intermediate bases for suffixal forms such as `breakable → breakability` and `unbreakable → unbreakably`.
4. Treat compounds and phrase-derived forms as compounds, not as generic suffixal family members.
5. Model `breakfast` as a phrase-derived noun and later noun-to-verb conversion; its verb inflections belong to the breakfast lexeme.
6. Keep `brake` as a related historical cognate/control, not a modern derivation of `break`.
7. All absent forms remain research candidates only; no imports or graph edges are approved.

## Sources

- https://www.etymonline.com/word/break
- https://blog.oup.com/2007/07/break/
- https://www.etymonline.com/word/breaker
- https://www.etymonline.com/word/breakage
- https://www.etymonline.com/word/breakable
- https://www.etymonline.com/word/breakfast
- https://blog.oup.com/2010/06/break-and-brake/
