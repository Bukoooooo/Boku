# Named-family case study: separate / separable / inseparable

Date: 2026-12-12

Status: research interpretation only. No edge, family, word, POS, or source record is approved by this note.

## Scope

The named-family seed for `separate` expects:

- separate
- separately
- separation
- separable
- inseparable
- inseparably
- separability
- inseparability

These forms are historically related, but they do not all represent transparent, present-day English derivations from the headword `separate`. The distinction matters for Boku: a broad etymological/related-word view may group them, while the directed derivation graph should contain only defensible English word-formation edges.

## Source evidence

### separate

The Online Etymology Dictionary dates the verb to the early 15th century, from Latin `separatus`, the past participle of `separare` (“to pull apart”), composed of `se-` (“apart”) and `parare` (“make ready, prepare”). The adjective is recorded around 1600, from the verb or Latin `separatus`. The adverb `separately` is recorded from the 1550s.

Source: Online Etymology Dictionary, [separate](https://www.etymonline.com/word/separate).

### separation

`Separation` is recorded around 1400, from Old French `separacion` and directly from Latin `separationem`, the noun of action from the past-participle stem of `separare`.

This is important: the historical evidence points to a borrowing pathway, not necessarily a productive English derivation `separate + -ation`. A modern learner-facing segmentation may be useful, but it must not overwrite the word's historical formation.

Source: Online Etymology Dictionary, [separation](https://www.etymonline.com/word/separation).

### separable and separability

`Separable` is recorded from the late 14th century, from Old French and directly from Latin `separabilis`, from `separare`. Etymonline lists `separably` and `separability` as related forms, but that short entry does not by itself establish the exact immediate historical parent or whether each form was coined productively in English.

Source: Online Etymology Dictionary, [separable](https://www.etymonline.com/word/separable).

### inseparable and inseparability

`Inseparable` is recorded from the mid-14th century, from Latin `inseparabilis`, built from negative `in-` + `separabilis`. This is an early borrowing of an already formed Latin word, so the historical record should not be simplified to a newly coined modern English `in- + separable` edge.

`Inseparability` is recorded from the 1620s, from Late Latin `inseparabilitas`, from `inseparabilis`. Again, the immediate historical formation is Latin, not automatically an English `inseparable + -ity` derivation.

Sources: Online Etymology Dictionary, [inseparable](https://www.etymonline.com/word/inseparable) and [inseparability](https://www.etymonline.com/word/inseparability).

### inseparably

Etymonline lists `inseparably` as a related form under `inseparable`. The likely synchronic analysis is adjective `inseparable` + adverb-forming `-ly`, but the entry retrieved here does not give an independent dated formation history. Treat the English derivational edge as a strong candidate, not as an independently dated historical fact.

Source: Online Etymology Dictionary, [inseparable](https://www.etymonline.com/word/inseparable).

## Proposed relation classification

| Form | POS | Evidence-based interpretation | Graph treatment |
|---|---|---|---|
| separate | verb; also adjective | English verb borrowed from Latin; adjective developed from the verb or Latin participle | Keep as separate lexical/POS nodes |
| separately | adverb | English adverb related to the adjective separate; likely adjective + -ly | Candidate English derivation: separate#adjective → separately#adverb |
| separation | noun | Borrowed through Old French and directly from Latin *separatio* | Shared historical base / borrowing relation; do not assume English -ation edge |
| separable | adjective | Borrowed from Old French and directly from Latin *separabilis* | Shared historical base / borrowing relation; do not assume English suffix edge |
| separability | noun | Listed as related to separable; exact immediate formation not established by the source excerpt | Keep parent unresolved; candidate relation only |
| inseparable | adjective | Borrowed from Latin *inseparabilis*, containing negative in- + separabilis | Historical borrowing and shared-root relation; do not automatically label as a modern English prefix edge |
| inseparably | adverb | Related form of inseparable; likely English -ly formation | Candidate English derivation: inseparable#adjective → inseparably#adverb |
| inseparability | noun | Borrowed from Late Latin *inseparabilitas* | Historical borrowing relation; do not assume English -ity edge |

## Family-boundary implications

1. The seed is a good example of why a single undirected “family” relation is insufficient. It combines English derivation, direct borrowing, and shared Latin morphology.
2. A broad WordCard related-words panel may include the whole set if it labels the relation type clearly.
3. The derivation graph should not manufacture `separate → separation`, `separate → separable`, `separable → inseparable`, or `inseparable → inseparability` as English derivational edges merely from spelling and present-day segmentability.
4. `separately` and `inseparably` are reasonable English derivation candidates, but should still be checked against the project's source rows, POS, and sense alignment before review decisions.
5. `separability` remains unresolved at the immediate-parent level in this note. The source's “related” list is not sufficient to choose between a historical Latin formation and a later English analogical formation.
6. Do not add unlisted forms, change seed membership, or create production family membership as a side effect of this analysis.

## Review checklist for later edge adjudication

- Verify the exact MorphyNet rows and POS annotations for every candidate edge.
- Distinguish source-language formation from English-language derivation.
- Check whether the target sense matches the proposed base sense.
- Preserve alternative analyses and source provenance.
- Keep borrowing, shared etymological root, derivation, and inflection as separate relation types.

## References

- Douglas Harper, Online Etymology Dictionary, [separate](https://www.etymonline.com/word/separate).
- Douglas Harper, Online Etymology Dictionary, [separation](https://www.etymonline.com/word/separation).
- Douglas Harper, Online Etymology Dictionary, [separable](https://www.etymonline.com/word/separable).
- Douglas Harper, Online Etymology Dictionary, [inseparable](https://www.etymonline.com/word/inseparable).
- Douglas Harper, Online Etymology Dictionary, [inseparability](https://www.etymonline.com/word/inseparability).
- Wiktionary, [separative](https://en.wiktionary.org/wiki/separative), [separatively](https://en.wiktionary.org/wiki/separatively), [separatory](https://en.wiktionary.org/wiki/separatory), [separatistic](https://en.wiktionary.org/wiki/separatistic), [separably](https://en.wiktionary.org/wiki/separably), [separableness](https://en.wiktionary.org/wiki/separableness), [separability](https://en.wiktionary.org/wiki/separability), and [separateness](https://en.wiktionary.org/wiki/separateness).


## Full curated-group membership extension

The current curated `separate` group contains 30 forms, substantially more than the original eight-form named-family seed. The following table classifies the additional membership items. This is a lexical and relation-type audit, not an approval of all 30 as learner-facing dictionary lemmas.

| Curated form | POS / status | Source-led classification | Review treatment |
|---|---|---|---|
| separate | verb / adjective | Borrowed from Old French/Latin; noun/adjective/verb uses need distinct POS nodes. | Family anchor with POS-specific senses. |
| separates | verb form / possible plural noun | Third-person singular present of separate; may also be a noun use meaning separate items. | Inflectional form by default; check exact POS in Boku. |
| separated | verb form / adjective | Past tense and past participle of separate; also lexicalized adjective use. | Keep inflectional and adjective senses distinct. |
| separating | verb form / gerund | Present participle and verbal noun of separate. | Inflectional/verbal-noun layer, not a new derivational lemma by default. |
| separation | noun | Old French/Latin borrowing from separatio. | Historical borrowing relation, not automatic English separate + -ation. |
| separations | noun plural | Plural inflection of separation. | Inflectional plural, not derivation. |
| separately | adverb | Separate#adjective + -ly. | Clear English adverb formation. |
| separateness | noun | Separate#adjective + -ness. | Clear English adjective-to-noun formation. |
| separableness | noun | Separable#adjective + -ness (Wiktionary). | Clear but uncommon/technical derivative; confirm dictionary inclusion policy. |
| separable | adjective | Entered through French/Latin separabilis. | Borrowing/history relation; do not automatically form from English separate. |
| separably | adverb | Separable#adjective + -ly (Wiktionary). | Clear adverb formation. |
| separability | noun | Means “property of being separable”; Wiktionary confirms the lexical item but does not state the exact immediate derivational segmentation in the entry. | Candidate separable + -ity; retain immediate-base status as provisional. |
| inseparable | adjective | Latin inseparabilis, in- + separabilis, via French/Latin history. | Historical borrowing with transparent prefix structure. |
| inseparably | adverb | Inseparable#adjective + -ly. | Clear adverb formation. |
| inseparability | noun | Noun denoting the state of being inseparable. | Candidate inseparable + -ity; verify exact source/formation before approval. |
| separatism | noun | English formation from separate + -ism. | Suffixal derivative; preserve political/social sense. |
| separatist | noun / adjective | English formation from separate + -ist. | Suffixal derivative; POS-specific. |
| separatists | noun plural | Plural inflection of separatist. | Inflectional plural, not derivation. |
| separator | noun | Latin-form agent noun from separare; historical borrowing/formation. | Do not assume it is a newly coined English separate + -or derivative. |
| separators | noun plural | Plural inflection of separator. | Inflectional plural. |
| separative | adjective | From Latin separativus (Wiktionary). | Latin borrowing, not an English separate + -ive formation. |
| separatively | adverb | Separative#adjective + -ly (Wiktionary); rare. | Valid but rare adverb; low priority for learner-facing inclusion. |
| separativeness | noun | Candidate separative#adjective + -ness. | Rare; keep pending direct lexical source confirmation. |
| separatory | adjective / noun | Wiktionary explicitly gives separate + -ory; noun use is obsolete/technical. | English derivative with technical/obsolete noun sense; do not merge POS. |
| separatistic | adjective | Wiktionary explicitly gives separatist + -ic. | Clear derivative of separatist, rare/technical. |
| separationist | noun | English formation from separation + -ist. | Noun based on the borrowed noun separation, not directly on separate. |
| separationists | noun plural | Plural inflection of separationist. | Inflectional plural. |
| separationism | noun | Related political/ideological formation in the separation branch; exact immediate base requires source/POS verification. | Keep pending; do not infer separationist + -ism from spelling alone. |
| separatrix | noun | Latin/late Latin feminine agent noun from separare; technical mathematical use. | Historical technical borrowing, not a modern English suffixal derivative. |
| separatenesses | noun plural | Plural inflection of separateness. | Inflectional plural; normally exclude from lemma-level family display. |

### What this reveals about the flat curated group

The group mixes English derivation, historical borrowing, prefixal/borrowed historical structure, inflections/participles, and rare/technical forms. A learner-facing family card should not show every item as an equal “family word.” It should prioritize current lemmas and transparent English derivatives, while placing inflections in grammar/word-form views and historical borrowings or technical forms in clearly labelled related-word sections. The family graph must preserve immediate bases and relation types.

Accessed 2026-12-12. These references support historical etymology, not automatic approval of Boku graph edges.
