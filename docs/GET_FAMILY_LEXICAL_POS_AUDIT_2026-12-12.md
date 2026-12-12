# Get-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** `get`, its irregular forms, inherited Old English compounds, and selected phrasal formations.  
**Status:** Research-only. No production vocabulary, metadata, family memberships, graph edges, human decisions, approvals, or `main` changes.

## Exact Boku reconciliation

Snapshot: 10,865 vocabulary entries and 11,423 metadata records.

| Spelling | Active vocabulary | POS metadata |
|---|---:|---|
| get | yes | noun, verb |
| gets | no | absent |
| got | no | absent |
| gotten | no | absent |
| getting | no | absent |
| getter | no | absent |
| gettable | no | absent |
| forget | yes | verb |
| forgot | no | absent |
| forgotten | no | absent |
| forgetting | no | absent |
| forgettable | no | absent |
| unforgettable | no | absent |
| unforgettably | no | absent |
| forgetful | no | absent |
| forgetfully | no | absent |
| forgetfulness | no | absent |
| forgetter | no | absent |
| beget | no | absent |
| begot | no | absent |
| begotten | no | absent |
| begetting | no | absent |
| misget | no | absent |
| getaway | no | absent |
| getup | no | absent |
| get-together | no | absent |
| getalong / getback / getdown / getoff / geton / getout / getover / getthrough | no | absent |
| target | yes | noun, verb |
| together | yes | adjective, adverb |
| fidget | no | absent |

**Result:** 32 distinct spellings/expressions checked; 4 active vocabulary entries (`get`, `forget`, `target`, `together`), all with POS metadata; 28 absent from both vocabulary and metadata. `target` and `together` are lexical controls, not members of the get family.

## Historical and morphological findings

### Core verb and inflection

- **get** entered Middle English from Old Norse `geta`, with past `got` and participle `getenn`. Its Old English cognate survives indirectly in inherited compounds such as `beget` and `forget`, and in the participial form `gotten`.
- **got** is the ordinary past form and is also used as a past participle in many varieties of English. **Gotten** survives especially in North American English and in compounds such as **begotten** and **forgotten**. Keep dialect and inflection information rather than treating these as unrelated derivations.
- **getting** is the present participle/gerund of `get`; **gets** is the third-person singular present. These are inflections, not derivational lemmas.
- **getter** is a possible agent noun from `get + -er`, but it is specialized and needs direct lexical/POS evidence before inclusion.
- **gettable** is an adjective candidate, but requires a dictionary and usage check before admission.

### Inherited compounds: beget and forget

- **beget** is historically `be- +` the Old English cognate `gietan`; the verb originally meant obtain/acquire and later developed the procreation sense. Its irregular forms are **begot** and **begotten**. It is a genuine historical relative of `get`, but not simply a modern productive `be- + get` word.
- **forget** is from Old English `forgietan`, with `for-` expressing privation/failure and the Old English cognate `gietan`. It is historically related to `get`, but modern speakers should not be taught it as a transparent compositional `for- + get` word.
- **forgot** and **forgotten** are irregular forms of `forget`; **forgetting** is its present participle/gerund.
- **forgetful** is an adjective from `forget + -ful`; **forgetfully** is based on `forgetful + -ly`; **forgetfulness** is based on `forgetful + -ness`. **forgettable** is an adjective from `forget + -able`; **unforgettable** is `un- + forgettable`; **unforgettably** is `unforgettable + -ly`. Each layered base should be represented explicitly.
- **forgetter** is a possible agent noun, but its status and current use require direct dictionary confirmation.

### Phrase-derived formations

- **getaway** is a noun from the phrasal verb `get away`, originally “an escape.” Treat as a phrase-derived noun.
- **get-together** is a noun from the phrasal verb `get together`, meaning a gathering. Hyphenation is part of the standard spelling and should be preserved in display/search normalization.
- **getup** is a noun for clothing/appearance, historically from `get up`; verify exact spelling and dictionary status before including.
- Verbal phrases such as **get along**, **get back**, **get down**, **get off**, **get on**, **get out**, **get over**, and **get through** are multiword phrasal verbs. They should not be silently fused into single-word vocabulary entries. A separate phrasal-verb data model may be more appropriate.
- **misget** is not assumed to be a standard English derivative. Do not infer it from the productive prefix `mis-`.

### Exclusions

- **target** is unrelated to `get`; its spelling contains the sequence by coincidence.
- **together** is not a derivative of `get`; its history is separate despite the visible ending.
- **fidget** is unrelated. String matching must not create a family relation.

## Candidate relationship outline

| Form | Relationship | Relation class / handling |
|---|---|---|
| got / gotten | irregular past / participle of get | Inflection; dialect-aware |
| getting / gets | inflectional forms of get | Inflection |
| getter | get + -er | Candidate agentive derivation |
| beget | Old English be- + cognate gietan | Historical compound/cognate |
| begot / begotten | irregular forms of beget | Inflection |
| forget | Old English for- + cognate gietan | Historical compound/cognate |
| forgot / forgotten / forgetting | inflectional forms of forget | Inflection |
| forgetful | forget + -ful | Derivation |
| forgetfully | forgetful + -ly | Layered derivation |
| forgetfulness | forgetful + -ness | Layered derivation |
| forgettable | forget + -able | Derivation |
| unforgettable | un- + forgettable | Layered prefixation |
| unforgettably | unforgettable + -ly | Layered derivation |
| getaway | get away phrase | Phrase-derived noun |
| get-together | get together phrase | Phrase-derived noun |
| getup | get up phrase | Phrase-derived noun; verify spelling |
| target / together / fidget | no relation | Exclude |

## Data-quality observations

1. The active `get` and `forget` rows both have POS metadata; `target` and `together` also have metadata but are not members of this family.
2. Boku currently lacks the high-frequency inflectional forms `got`, `gotten`, `getting`, and `forgot` as active vocabulary entries. Whether inflections receive separate WordCards is a product-policy decision, not an automatic data change.
3. `forget` should be documented as historically related to the Old English cognate of `get`, not as a transparent modern `for- + get` derivation.
4. The family requires explicit irregular morphology: `get → got/gotten`, `beget → begot/begotten`, and `forget → forgot/forgotten`.
5. Phrasal verbs and their lexicalized nouns need a distinct representation from single-word derivational families.
6. No missing-POS defect was found among the active checked rows.

## Sources consulted

- Etymonline, **get**: https://www.etymonline.com/word/get
- Etymonline, **got**: https://www.etymonline.com/word/got
- Etymonline, **forget**: https://www.etymonline.com/word/forget
- Etymonline, **beget**: https://www.etymonline.com/word/beget
- Etymonline, **getaway**: https://www.etymonline.com/word/get-away
- *Origins: An Etymological Dictionary of Modern English*, entry “get”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf
- Dabouis & Fournier, **Opaque morphology and phonology: historical prefixes in English**, *Journal of Linguistics* 61 (2025), irregular forms table: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/76CDACB87E53D2AB3C2D6E921F3D15F0/S002222672400015Xa.pdf

## Review boundary

This report is an evidence note, not an approval. Preserve historical compounds/cognates, irregular inflection, productive derivation, and phrase-derived nouns as separate relation types. Keep all candidates pending human adjudication; do not add absent forms to production vocabulary or graph data.
