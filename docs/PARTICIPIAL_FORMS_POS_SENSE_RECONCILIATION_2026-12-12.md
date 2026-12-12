# Participial forms: POS and sense reconciliation

**Date:** 2026-12-12  
**Scope:** *educated*, *differentiated*, *unread*, *underwritten*, and *recreated*.  
**Boku snapshot:** Exact case-sensitive lookup against the research branch's active vocabulary and POS metadata.  
**Status:** Research-only. This report identifies a POS coverage difference but does not change any record or approve an edge.

## Findings

| Form | External lexical/POS evidence | Boku active status | Boku POS |
|---|---|---|---|
| educated | Past tense and past participle of *educate*; also a lexicalized adjective with senses such as having attained education, based on relevant information, or knowledgeable. | Present | adjective, verb |
| differentiated | Past tense and past participle of *differentiate*; also an adjective, including specialized biological and figurative senses. | Present | adjective |
| unread | Adjective, verb, and noun; the adjective has “not read” and “uneducated” senses, the verb means undo reading/mark as unread, and the noun is a computing term. | Absent | None |
| underwritten | Irregular past participle of *underwrite*. | Absent | None |
| recreated | Simple past and past participle of *recreate*. The verb has two homographic histories/senses (refresh/restore vs create again). | Absent | None |

## Evidence and implications

1. **Educated:** Wiktionary explicitly gives *educate + -ed*, with separate adjective and verb sections. Etymonline dates the participial adjective to the 1660s and distinguishes the later “educated guess” sense. Boku currently records both adjective and verb POS, which is appropriate for a form that is both an inflection and a lexicalized adjective.  
   Sources: [educated (Wiktionary)](https://en.wiktionary.org/wiki/educated), [educated (Etymonline)](https://www.etymonline.com/word/educated).

2. **Differentiated:** Wiktionary gives both the verb form (simple past and past participle) and an adjective with lexicalized senses. Boku currently records only adjective POS. This is a specific metadata coverage difference: the active spelling exists, but the verb-form POS is not represented in the current POS array. Do not silently rewrite it; queue a human-reviewed POS decision with examples and morphology policy.  
   Source: [differentiated](https://en.wiktionary.org/wiki/differentiated).

3. **Unread:** Wiktionary records adjective, verb, and noun sections. Etymonline traces the adjective to *un-* plus the past participle of *read*. The same spelling has different pronunciations for the adjective/noun and the verb, and the verb's “undo reading” sense is not the adjective's negated sense. Keep separate POS/sense nodes if it is ever included.  
   Sources: [unread (Wiktionary)](https://en.wiktionary.org/wiki/unread), [unread (Etymonline)](https://www.etymonline.com/word/unread).

4. **Underwritten:** Wiktionary lists it as the irregular past participle of *underwrite*. It is not a separate English lemma in that entry. If used as a participial adjective in a sentence, that contextual function should not automatically create a lexical adjective record.  
   Source: [underwritten](https://en.wiktionary.org/wiki/underwritten).

5. **Recreated:** Wiktionary lists it as the simple past and past participle of *recreate*. Since *recreate* has two homographic English verbs (refresh/restore vs create anew), examples and sense linkage must disambiguate which verb is meant. Do not create one undifferentiated family edge based only on spelling.  
   Sources: [recreated](https://en.wiktionary.org/wiki/recreated), [recreate](https://en.wiktionary.org/wiki/recreate).

## Boku dataset result

| Form | Active vocabulary | Metadata |
|---|---|---|
| educated | Present | adjective, verb |
| differentiated | Present | adjective |
| unread | Absent | None |
| underwritten | Absent | None |
| recreated | Absent | None |

The two active forms have POS metadata. The difference for *differentiated* is recorded as a review finding only; no metadata is modified. The other three forms remain external candidates, not active WordCard entries.

## Rules reinforced

- Separate inflectional verb forms from lexicalized participial adjectives, even when spelling is identical.
- Allow one spelling to have multiple POS records when the dictionary evidence supports them.
- Preserve irregular participles and homographs.
- Do not add absent forms or rewrite POS arrays from external sources without human review.
- No graph edge, inclusion decision, or production change is approved by this note.
