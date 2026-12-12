# Separate family: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The curated *separate* family and closely related historical, derivational, and inflectional forms.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Curated family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| separate | verb, adjective, noun | Borrowed from Latin *separatus*, past participle of *separare* “pull apart” | Preserve its Latin borrowing history. The adjective is historically related to the participle and verb; the noun is a conversion/lexicalized use. Do not treat all POS labels as one undifferentiated node. |
| separately | adverb | *separate* + *-ly* | English adverb formed from the adjective. |
| separation | noun | Borrowed from Old French *separacion* and Latin *separatio*, a noun of action from the participial stem of *separare* | Historically related to *separate*, but not a straightforward modern English *separate + -ation* formation. |
| separable | adjective | Borrowed from Old French and/or directly from Latin *separabilis* | Preserve the historical borrowing. Its modern form is related to *separate*, but the source is Latin/Old French rather than a new English *-able* attachment. |
| inseparable | adjective | Borrowed from Latin *inseparabilis* = Latin *in-* “not” + *separabilis* | The negative formation already existed in Latin. Do not model it as a newly coined modern English *in- + separable* edge without marking the historical pathway. |
| inseparably | adverb | *inseparable* + *-ly* | Transparent English adverb from the adjective. |
| separability | noun | *separable* + *-ity* | Later English noun formed from the adjective. |
| inseparability | noun | Historically borrowed from Late Latin *inseparabilitas*, from Latin *inseparabilis* | Preserve the Latin borrowing pathway rather than treating it as an ordinary modern English *inseparable + -ity* formation. |

## 2. Related forms and boundary decisions

| Form | POS / status | Treatment |
|---|---|---|
| separated | adjective; verb past / participle | Inflectional participle of *separate*, also used adjectivally. |
| separating | verb form | Present participle of *separate*. |
| separateness | noun | English *separate + -ness* formation; attested as an alternative to *separation*, with emphasis on distinct character or state. |
| separatist | noun, adjective | Historical borrowing through French *séparatiste*, ultimately from Latin *separare*; do not assume a simple English *separate + -ist* formation. |
| separatism | noun | Related to *separatist*; preserve the ideological/political lexical pathway rather than creating a generic suffix edge from *separate* without evidence. |
| separative | adjective | Borrowed from French *séparatif*, from Late Latin *separativus*. |
| separator | noun | Agent noun in Latin form from *separate* or Late Latin *separator*. |
| unseparable | adjective | Historical *un- + separable* formation, now largely superseded by *inseparable*. Treat as an obsolete/rare related form, not a preferred modern equivalent. |
| separably | adverb | Related to *separable*; transparent *-ly* adverb formation. |

## 3. Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked by exact spelling.

| Lemma | Curated | Active vocabulary | Boku POS metadata |
|---|---:|---|---|
| separate | Yes | Present | adjective, noun, verb |
| separately | Yes | Present | adverb |
| separation | Yes | Present | noun |
| separable | Yes | Present | adjective |
| inseparable | Yes | Present | adjective |
| inseparably | Yes | Present | adverb |
| separability | Yes | Present | noun |
| inseparability | Yes | Present | noun |
| separated | Related | Present | adjective, verb |
| separating | Related | Present | verb |
| separateness | Related | Present | noun |
| separatist | Related | Present | noun, adjective |
| separatism | Related | Present | noun |

All eight curated spellings are active vocabulary rows and all have POS metadata. The related forms *separated* and *separating* are participial/inflectional, while *separatist* and *separatism* are distinct lexical formations. Keep these relationships separate in the graph. Presence in the active dataset does not itself approve any particular edge.

## 4. Source evidence

1. **Separate:** Etymonline traces the verb to Latin *separatus*, past participle of *separare*, from *se-* “apart” + *parare* “make ready, prepare.” The adjective is historically related to the participle/verb. [Etymonline: separate](https://www.etymonline.com/word/separate)
2. **Separation:** Etymonline traces the noun to Old French *separacion* and Latin *separatio*, a noun of action from the past-participle stem of *separare*. [Etymonline: separation](https://www.etymonline.com/word/separation)
3. **Separable:** Etymonline traces *separable* through Old French and directly to Latin *separabilis*, and records related forms including *separably* and *separability*. [Etymonline: separable](https://www.etymonline.com/word/separable)
4. **Inseparable / inseparability:** Etymonline traces *inseparable* to Latin *in- + separabilis* and *inseparability* to Late Latin *inseparabilitas*. [Etymonline: inseparable](https://www.etymonline.com/word/inseparable), [Etymonline: inseparability](https://www.etymonline.com/word/inseparability)
5. **Separateness / separatist / separatism:** Etymonline records *separateness* as an English alternative to *separation* and traces *separative* through French and Late Latin. [Etymonline: separation](https://www.etymonline.com/word/separation), [Etymonline: separative](https://www.etymonline.com/word/separative)

## 5. Research decisions

- Preserve the Latin/Old French borrowing history for *separate*, *separation*, *separable*, *inseparable*, and *inseparability*.
- Model *separately* and *inseparably* as English adjective-to-adverb formations.
- Model *separability* through *separable*, but retain the Latin pathway for *inseparability*.
- Keep *separated* and *separating* as participial forms, with adjective use recorded separately.
- Do not flatten *separatist*, *separatism*, *separative*, and *separator* into simplistic modern suffix chains.
- Do not add missing vocabulary, metadata, or family edges as part of this audit.
