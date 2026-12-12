# Give-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Core give forms, irregular inflections, forgiveness derivatives, historical gift relationship, and selected phrase-derived forms.  
**Status:** Research-only. No production vocabulary, metadata, family memberships, graph edges, human decisions, approvals, or `main` changes.

## Exact Boku reconciliation

Snapshot: 10,865 vocabulary entries and 11,423 metadata records.

| Spelling | Active vocabulary | POS metadata |
|---|---:|---|
| give | yes | noun, verb |
| gave | no | absent |
| given | yes | adjective, noun, verb |
| giving | yes | adjective, noun, verb |
| giver | yes | noun |
| givable / giveable | no | absent |
| forgive | yes | verb |
| forgave | no | absent |
| forgiven | no | absent |
| forgiving | no | absent |
| forgivable | no | absent |
| forgivably | no | absent |
| forgiveness | yes | noun |
| forgiver | no | absent |
| forgivingness | no | absent |
| misgive | no | absent |
| misgiving | no | absent |
| misgivings | no | absent |
| giveaway | no | absent |
| giveback | no | absent |
| give-and-take | no | absent |
| gift | yes | noun, verb |
| gifted | no | absent |
| giftless | no | absent |
| giftable / giftability | no | absent |
| outgive / ungive / upgive / giveover | no | absent |

**Result:** 29 spellings/variants checked; 7 active entries, all with POS metadata; 22 absent from both vocabulary and metadata. No metadata-only entries were found in this sample.

## Historical and morphological findings

### Core verb and irregular inflections

- **give** is inherited from Old English `giefan/gifan`, with Middle English influence from Old Norse `gefa`. It is a strong verb.
- **gave** is the irregular past tense; **given** is the past participle and also lexicalized as adjective and noun; **giving** is the present participle/gerund with adjective and noun uses. These are inflections and lexicalized POS uses, not separate suffixal derivatives.
- **giver** is a direct agent noun from `give + -er`; Boku has it as a noun.
- **givable/giveable** are competing spellings for a possible adjective “capable of being given.” Keep orthographic variation separate from morphology and verify lexicographic preference before inclusion.

### Forgive and its derivatives

- **forgive** is an inherited Old English compound `for- + give`, where the prefix historically means “completely” or “away,” not a modern negative “not.” The verb developed the sense “pardon” through a Germanic loan-translation of Latin `perdonare`.
- **forgave** and **forgiven** are irregular inflections of `forgive`; **forgiving** is its participle and can be an adjective.
- **forgiveness** is historically from Old English `forgiefnes`, based on the past participle of `forgive` plus `-ness`. It is a layered abstract noun, not a direct `forgive + -ness` attachment to the bare verb.
- **forgiving** as an adjective supports **forgivingness** as a possible further noun, but its current lexical status requires direct dictionary evidence.
- **forgivable** is an adjective from `forgive + -able`; **forgivably** is based on `forgivable + -ly`. These are plausible, but must remain pending source verification and inclusion review.
- **forgiver** is an agent noun candidate. Do not assume its frequency or inclusion based on productive `-er`.

### Misgive and misgiving

- **misgive** is an attested verb formed with `mis- + give`, in an older sense of “cause doubt/apprehension.” Its modern use is archaic/limited.
- **misgiving** is a verbal noun from `misgive`, attested from around 1600, and **misgivings** is its plural. Do not confuse it with the ordinary participle of `give`.
- This is a useful sense-aware derivation: the relevant base is the specialized verb `misgive`, not the everyday verb `give` directly.

### Gift branch and historical relationship

- **gift** is historically related to `give` and derives from a Scandinavian noun `gift/gipt`, ultimately from the same Germanic root. It is not a modern English suffixal derivative of `give`.
- **gift** also developed a verb meaning “bestow a gift” from the noun; the direction is noun-to-verb conversion.
- **gifted** is an adjective from the verb `gift`, originally a past-participial adjective, with the modern “talented” sense. It should not be automatically analyzed as `give + -ed`.
- **giftedness** is a possible abstract noun from `gifted + -ness`; **giftless** and **giftable** require direct dictionary evidence before inclusion.

### Phrase-derived forms

- **giveaway** is a noun from the phrasal verb `give away`, with senses including a free item and an inadvertent clue/revelation.
- **give-and-take** is a lexicalized compound expression built from the coordinated verbs `give` and `take`; keep it separate from a one-word derivative of `give`.
- **giveback** is used in some contexts for a return/contribution, but requires dictionary evidence and a spelling/usage policy.
- Other phrases such as `give in`, `give out`, and `give up` belong in a phrasal-verb system, not as fused single-word family members.

## Candidate relationship outline

| Form | Relationship | Relation class / handling |
|---|---|---|
| gave / given / giving | inflections of give | Inflection; given/giving also lexicalized POS |
| giver | give + -er | Agentive derivation |
| forgive | historical for- + give | Inherited prefixal compound |
| forgave / forgiven / forgiving | inflections of forgive | Inflection |
| forgiveness | forgive participle + -ness | Historical layered derivation |
| forgivingness | forgiving + -ness | Candidate layered derivation |
| forgivable | forgive + -able | Adjectival derivation |
| forgivably | forgivable + -ly | Layered adverb |
| forgiver | forgive + -er | Candidate agent noun |
| misgive | mis- + give | Prefixal derivation with specialized sense |
| misgiving | misgive verbal noun | Derivation |
| gift | Scandinavian cognate noun from same Germanic root | Historical relation, not modern derivation |
| gift (verb) | conversion from gift noun | Zero derivation |
| gifted | gift verb participle/adjective | Participial adjective |
| giveaway | give away phrase | Phrase-derived noun |
| give-and-take | coordinated phrase | Lexicalized compound expression |

## Data-quality observations

1. All seven active entries (`give`, `given`, `giving`, `giver`, `forgive`, `forgiveness`, `gift`) have POS metadata.
2. Boku lacks the core irregular past form `gave` and lacks the common forgiveness forms `forgave`, `forgiven`, and `forgiving` as active vocabulary entries. Whether inflections receive separate WordCards is a product-policy decision.
3. The active `forgiveness` noun should retain its historically participial base and not be simplified to a direct bare-verb suffix edge.
4. `gift` is a related historical word, but its noun origin is Scandinavian and its verb is a conversion from the noun. It should not be flattened into a direct `give → gift` English derivation.
5. `misgiving` needs its specialized base `misgive`; the family graph should preserve the semantic and immediate-base distinction.
6. No missing-POS defect was found among the active checked rows.

## Sources consulted

- Etymonline, **give**: https://www.etymonline.com/word/give
- Etymonline, **gave**: https://www.etymonline.com/word/gave
- Etymonline, **forgive**: https://www.etymonline.com/word/forgive
- Etymonline, **forgiveness**: https://www.etymonline.com/word/forgiveness
- Etymonline, **misgiving**: https://www.etymonline.com/word/misgiving
- Etymonline, **gift**: https://www.etymonline.com/word/gift
- *Origins: An Etymological Dictionary of Modern English*, entry “give”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf
- Dictionaries of the Older Scottish Tongue, **misgif**: https://dsl.ac.uk/entry/dost/misgif

## Review boundary

This is an evidence note, not an approval. Preserve irregular inflection, inherited prefixal compounds, layered derivation, noun/verb conversion, historical cognacy, and phrase-derived expressions as distinct relation types. Keep all candidates pending human adjudication; do not add absent forms to production vocabulary or graph data.
