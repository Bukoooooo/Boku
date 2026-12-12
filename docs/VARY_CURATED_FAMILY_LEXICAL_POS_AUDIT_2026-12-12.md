# Vary curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The seven curated forms *vary, varied, variety, various, variation, variable,* and *variability*, plus *variously, variance, variant, variate,* and inflectional forms.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or main.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| vary | verb | Borrowed through Old French *variier* and directly from Latin *variare* | Preserve the borrowing history. The deeper origin of Latin *varius* is uncertain; do not invent a secure Proto-Indo-European root. |
| varied | adjective; verb participle | *vary* + inflectional *-ed*, with adjective lexicalization | Keep the past-participial relation distinct from independent derivation. |
| variety | noun | Borrowed from French *variété* and directly from Latin *varietas*, from *varius* | Historically related to *vary* through the Latin root, but not simply an English *vary + -ity* formation. |
| various | adjective | Borrowed from Latin *varius* (via French forms) | Do not make it a direct English derivative of *vary*. *Variously* is formed from this adjective. |
| variation | noun | Borrowed from Old French *variacion* and Latin *variatio*, from the past-participle stem of *variare* | Historically related to *vary*, but the English noun is a borrowing, not a newly coined English *vary + -ation* formation. |
| variable | adjective; noun | Borrowed from Old French *variable* / Late Latin *variabilis*, from *variare* | Its noun use developed from the adjective. Keep both POS senses; do not assume the modern English verb is the direct immediate base. |
| variability | noun | *variable* + *-ity* | Etymonline explicitly identifies the adjective as the base. |
| variably | adverb | *variable* + *-ly* | Adverb from the adjective; candidate is absent from current Boku active data. |
| variance | noun | Borrowed from Old French *variance*, from Latin *variantia*, from *variare* | A separate historical nominal formation, not a modern English *vary + -ance* edge. |
| variant | adjective; noun | Borrowed from Old French *variant* and Latin *variantem*, present participle of *variare* | The noun use developed from the adjective. Preserve the two POS senses. |
| variate | noun; verb in technical usage | Learned formation from Latin *variatus*, past participle of *variare* | Specialized statistical terminology; do not treat as an ordinary productive English suffixal derivative. |
| invariant | adjective; noun | *in-* + *variant* | Etymonline explicitly gives the negative-prefix formation. Its noun use is technical and should be separately POS-tagged. |
| invariance | noun | *invariant* + *-ce* / learned abstract-noun formation | Keep the immediate-base analysis cautious; exact historical formation should be verified before approving a graph edge. |
| variously | adverb | *various* + *-ly* | Immediate base is *various*, not *vary*. |
| varying | verb participle; adjective | *vary* + inflectional *-ing* | Keep inflectional and adjective uses distinct from the noun *variation*. |

## Source evidence

1. **Vary:** Etymonline traces the verb to Old French *variier* and directly to Latin *variare*, “change, alter, make different,” from *varius*. It explicitly notes that the deeper origin of *varius* is uncertain.  
   Source: [Etymonline: vary](https://www.etymonline.com/word/vary).

2. **Variation:** Etymonline traces the noun to Old French *variacion* and Latin *variatio*, from the past-participle stem of *variare*. This supports historical relatedness while preserving the borrowed formation.  
   Source: [Etymonline: variation](https://www.etymonline.com/word/variation).

3. **Variety:** Etymonline traces *variety* to French *variété* and Latin *varietas*, from *varius*. This is not a direct English suffixation of *vary*.  
   Source: [Etymonline: variety](https://www.etymonline.com/word/variety).

4. **Various:** Etymonline traces *various* to Latin *varius* and lists *variously* as its related adverb.  
   Source: [Etymonline: various](https://www.etymonline.com/word/various).

5. **Variable and variability:** Etymonline traces *variable* to Old French / Late Latin *variabilis* from *variare*, and explicitly derives *variability* from *variable + -ity*.  
   Sources: [Etymonline: variable](https://www.etymonline.com/word/variable), [Etymonline: variability](https://www.etymonline.com/word/variability).

6. **Variant and invariant:** Etymonline traces *variant* to the Latin present participle *variantem* and analyzes *invariant* as *in-* + *variant*.  
   Source: [Etymonline: variant](https://www.etymonline.com/word/variant).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| vary | Present | verb |
| varied | Present | adjective, verb |
| variety | Present | noun |
| various | Absent | None |
| variation | Present | noun |
| variable | Present | adjective, noun |
| variability | Present | noun |
| variously | Absent | None |
| variably | Absent | None |
| variance | Present | noun |
| variant | Present | adjective, noun |
| variate | Absent | None |
| invariant | Absent | None |
| invariance | Absent | None |
| varying | Present | adjective, verb |
| varies | Absent | None |

Six of the seven curated forms are active (*vary, varied, variety, variation, variable,* and *variability*); *various* is absent. Related forms are reconciled separately. Absence is a coverage observation, not an import recommendation.

## Derivation graph and WordCard safeguards

- Preserve the shared Latin *varius / variare* history, but do not flatten all historically related words into direct modern English derivatives of *vary*.
- Keep *variability* directly under *variable*.
- Keep *variously* under *various*, not under *vary*.
- Keep *variety*, *variation*, *variance*, and *variant* as historically related borrowed formations with their own source morphology.
- Treat *varied* and *varying* as participial/inflectional forms, with adjective uses recorded separately.
- Do not infer a secure deeper root beyond Latin *varius*; Etymonline explicitly treats its origin as uncertain.
- Active POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
