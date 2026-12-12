# Make-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Core make/made/making forms, agent nouns, prefixal verbs, compounds, and selected phrase-derived words.  
**Status:** Research-only. No production vocabulary, metadata, family memberships, graph edges, human decisions, approvals, or `main` changes.

## Exact Boku reconciliation

Snapshot: 10,865 vocabulary entries and 11,423 metadata records.

| Spelling | Active vocabulary | POS metadata |
|---|---:|---|
| make | yes | noun, verb |
| made | yes | adjective, verb |
| making | yes | noun, verb |
| maker | yes | noun |
| makeable | no | absent |
| makeup | yes | noun |
| remake | no | absent |
| remade | no | absent |
| remaking | no | absent |
| unmade | no | absent |
| unmaking | no | absent |
| makeshift | no | absent |
| makeweight | no | absent |
| make-believe | no | absent |
| makework / make-work | no | absent |
| makeover | no | absent |
| makable | no | absent |
| makeability | no | absent |
| homemade | no | absent |
| handmade | no | absent |
| well-made | no | absent |
| makepeace | no | absent |
| newcomer / mademoiselle | no | absent; not make-family derivatives |

**Result:** 23 distinct lexical spellings/variants checked; 5 active vocabulary entries, all five with POS metadata; 18 absent from both vocabulary and metadata. No metadata-only candidates were found in this checked set. Inflected plurals and orthographic variants are recorded separately from lemmas.

## Historical and morphological findings

### Core forms and agent noun

- **make** is inherited through Middle English from Old English `macian`, with related Germanic forms. It has both noun and verb uses.
- **made** is the irregular past tense and past participle of `make`; it is also lexicalized as an adjective. Treat the verbal inflection and adjectival lexical use as distinct POS/sense data, not as a regular suffixal derivative.
- **making** is the `-ing` form of `make`, used as a participle/gerund and as a noun. Boku currently records noun and verb; it should not be treated as a purely derived noun.
- **maker** is a well-established agent noun formed from `make + -er`. It is active in Boku as a noun.
- **makers** is the plural inflection of `maker`, not a separate derivational family member.
- **makeable** and variant **makable** are adjective candidates meaning capable of being made. Their status and spelling preference should be determined from current dictionaries and Boku's inclusion policy before addition.

### Prefixal verb branch

- **remake** is transparently `re- + make`; **remade** is its irregular past/participle form and **remaking** its `-ing` form. Preserve the distinction between the derivative lemma and its inflections.
- **unmake** is a historically attested verb formed with `un- + make`; **unmade** and **unmaking** are its inflectional forms or participial/adjectival uses depending on context.
- The active dataset contains none of these forms in this exact lookup, so they remain coverage candidates, not approved additions.

### Compounds and phrase-derived formations

- **makeup / make-up** is a noun historically derived from the phrasal verb `make up`, “put together / compose.” Its modern senses include composition and cosmetics. Boku has the closed spelling `makeup`; the hyphenated form is an orthographic variant, not a separate derivation.
- **makeover** is a noun from the phrasal verb `make over`, “refashion/reconstruct.” It should be represented as phrase-derived/compound formation rather than a simple suffixal derivative.
- **makeshift** is historically `make + shift`; its noun and adjective senses developed over time. Treat as a lexicalized compound.
- **makeweight** is `make + weight`, originally a quantity added to bring something to a required weight. It is a compound, not a derivative with a suffix.
- **make-work / makework** comes from the verbal expression `make work`; it is a phrase-derived compound with a distinct modern “busy-work” sense.
- **make-believe** derives from the verbal phrase `make believe`; it can be a noun/adjective and should remain separate from simple `make` inflection.
- **makepeace** is historically recorded as a compound/person designation and as an early surname; its modern lexical status needs separate verification.
- **homemade** and **handmade** are compounds with `home` or `hand` plus the participial adjective `made`; do not model them as ordinary `make + suffix` derivatives.
- **well-made** is a phrase/compound adjective with a hyphen; normalization should preserve its orthographic form and not silently collapse it into `made`.

### Exclusions and caution

- **mademoiselle** is French `ma demoiselle`, unrelated to English `make`; spelling resemblance is not evidence of a family edge.
- **newcomer** belongs to the `come` family, not `make`.
- **makeability** is a possible abstract noun from `makeable`, but should not be included without direct lexical evidence and a decision about whether the base adjective is admitted.
- **makerly** and **makeress** are not assumed to be standard productive derivatives; require authoritative evidence before considering them.

## Candidate relationship outline

| Form | Relationship | Relation class / handling |
|---|---|---|
| made (verb) | irregular past/participle of make | Inflection |
| made (adjective) | lexicalized participial adjective | POS/sense distinction |
| making | present participle/gerund of make | Inflection / lexicalized noun |
| maker | make + -er | Agentive derivation |
| remake | re- + make | Prefixal derivation |
| remade | irregular past/participle of remake | Inflection |
| remaking | -ing form of remake | Inflection / gerund |
| unmake | un- + make | Prefixal derivation |
| unmade | unmake inflection or adjective | Inflection / participial adjective |
| unmaking | unmake -ing form | Inflection / gerund |
| makeup | make up verbal phrase | Phrase-derived noun |
| makeover | make over verbal phrase | Phrase-derived noun |
| makeshift | make + shift | Compound |
| makeweight | make + weight | Compound |
| make-believe | make believe verbal phrase | Phrase-derived compound |
| make-work | make work verbal expression | Phrase-derived compound |
| homemade | home + made | Compound adjective |
| handmade | hand + made | Compound adjective |
| well-made | well + made | Compound adjective |
| makeable / makable | make + -able | Adjectival derivation; spelling/source review |
| makeability | makeable + -ity | Layered candidate; direct lexical evidence needed |

## Data-quality observations

1. All five active rows (`make`, `made`, `making`, `maker`, `makeup`) have POS metadata.
2. The core inflectional forms are irregular and POS-ambiguous across use: `made` is adjective/verb; `making` is noun/verb. Do not let a one-POS-per-spelling model erase those distinctions.
3. Boku has `maker` and `makeup`, but the sampled transparent prefixal forms `remake` and `unmake` are absent. This is a coverage observation only.
4. Orthographic variants such as `make-up` and `makework/make-work` should be handled under a documented normalization policy rather than treated as independent derivational lemmas.
5. The family includes many compounds and phrasal formations. A flat family list should not imply that all items are direct suffixal derivatives of `make`.

## Sources consulted

- Etymonline, **make**: https://www.etymonline.com/word/make
- Etymonline, **made**: https://www.etymonline.com/word/made
- Etymonline, **unmade**: https://www.etymonline.com/word/unmade
- Etymonline, **make-up**: https://www.etymonline.com/word/make-up
- Etymonline, **makeweight**: https://www.etymonline.com/word/makeweight
- Etymonline, **makeshift**: https://www.etymonline.com/word/makeshift
- Etymonline, **makeover**: https://www.etymonline.com/word/makeover
- Etymonline, **maker**: https://www.etymonline.com/word/maker
- Etymonline, **handmade**: https://www.etymonline.com/word/handmade
- TextProject, *Making, building, & buying (K-1)*, word-family map: https://textproject.org/wp-content/uploads/cvp/Making-and-building-CVC-K-1.pdf
- *Origins: An Etymological Dictionary of Modern English*, entry “make”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Review boundary

This report is an evidence note, not an approval. Keep candidate forms and edges pending human adjudication. Preserve inflection, derivation, compounds, phrase-derived formations, and orthographic variants as separate relation/normalization concerns. Do not add any absent form to production vocabulary or the graph solely because it appears in this report.
