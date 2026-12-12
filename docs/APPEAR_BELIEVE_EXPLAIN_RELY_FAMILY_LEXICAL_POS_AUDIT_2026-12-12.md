# Appear, believe, explain, and rely families: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** Four curated families and their immediate derivational, borrowing, and inflectional relationships.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Appear family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| appear | verb | Borrowed through Old French *aparoir* from Latin *apparere* | Preserve borrowing history; Latin *ad-* + *parere* is deeper Latin morphology, not a modern English prefix parse. |
| appearance | noun | Borrowed from Anglo-French / Old French *apparaunce / aparance*, from Latin *apparentia* | Historical abstract noun from the participial stem of *apparere*. Do not force a direct modern English *appear + -ance* edge. |
| disappear | verb | *dis-* + *appear* | Etymonline explicitly gives this English prefix formation. |
| disappearance | noun | *disappear* + *-ance* | Etymonline explicitly gives this immediate base and suffix. |

## 2. Believe family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| believe | verb | Native English continuation from Old English *belyfan* / *gelȳfan* | Historically Germanic; preserve its relation to the noun *belief* without assuming a straightforward modern English suffixal direction. |
| belief | noun | Old English / West Germanic *geleafa*; spelling altered by analogy with *believe* | The noun historically predates or develops independently of the modern verb spelling. The *be-* shape was influenced by the verb; do not derive it mechanically as *believe* minus final letters. |
| believable | adjective | *believe* + *-able* | Etymonline explicitly gives this formation. |
| unbelievable | adjective | *un-* + *believable* | Layered negative formation; immediate base is the adjective. |
| believably | adverb | *believable* + *-ly* | Adverb from the adjective, not directly from *believe*. |

## 3. Explain family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| explain | verb | Borrowed from Latin *explanare* | Preserve the Latin borrowing and its *ex-* + *planus* history as Latin morphology. |
| explained | verb past / participle; adjective by context | *explain* + inflectional *-ed* | Treat as inflectional unless an independently lexicalized adjective sense is evidenced. |
| explanation | noun | Borrowed from Latin *explanatio*, a noun of action from *explanare* | Historically related, but not a straightforward modern English *explain + -ation* coinage. |
| explanatory | adjective | Borrowed or modeled on Late Latin *explanatorius*, from the participial stem of *explanare* | Keep its learned Latin pathway visible; do not assume English *explanation + -ary*. |

## 4. Rely family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| rely | verb | Borrowed from Old French *relier*, from Latin *religare* | The modern sense “depend on” developed from an earlier “fasten, attach” sense. Do not misanalyze as English *re- + lie*. |
| reliable | adjective | *rely* + *-able* | Etymonline explicitly gives this English formation and notes its originally Scottish use. |
| reliably | adverb | *reliable* + *-ly* | Adverb from the adjective. |
| reliability | noun | *reliable* + *-ity* | Etymonline explicitly gives this immediate base. |
| unreliable | adjective | *un-* + *reliable* | Layered negative adjective. |
| unreliability | noun | *unreliable* + *-ity* | Layered adjective-to-noun formation. Keep the negative adjective as immediate base. |

## Source evidence

1. **Appear / appearance:** Etymonline traces *appear* through Old French to Latin *apparere*, and *appearance* through Anglo-French / Old French to Latin *apparentia*, an abstract noun from the participial stem of *apparere*.  
   Sources: [Etymonline: appear](https://www.etymonline.com/word/appear), [Etymonline: appearance](https://www.etymonline.com/word/appearance).

2. **Disappear / disappearance:** Etymonline explicitly gives *dis-* + *appear* for *disappear* and *disappear + -ance* for *disappearance*.  
   Sources: [Etymonline: disappear](https://www.etymonline.com/word/disappear), [Etymonline: disappearance](https://www.etymonline.com/word/disappearance).

3. **Believe / belief / believable:** Etymonline traces *believe* and *belief* through Old English / West Germanic forms, noting the noun's spelling was altered by analogy with the verb. It explicitly derives *believable* from *believe + -able* and *believability* from *believable + -ity*.  
   Sources: [Etymonline: believe](https://www.etymonline.com/word/believe), [Etymonline: believable](https://www.etymonline.com/word/believable).

4. **Explain / explanation / explanatory:** Etymonline traces *explain* to Latin *explanare*, *explanation* to Latin *explanatio*, and *explanatory* to or modeled on Late Latin *explanatorius*. These are historically related learned forms, not necessarily modern English suffixation.  
   Sources: [Etymonline: explain](https://www.etymonline.com/word/explain), [Etymonline: explanation](https://www.etymonline.com/word/explanation), [Etymonline: explanatory](https://www.etymonline.com/word/explanatory).

5. **Rely / reliable / reliability / unreliable:** Etymonline traces *rely* through Old French to Latin *religare*, gives *reliable = rely + -able*, *reliability = reliable + -ity*, and *unreliable = un- + reliable*.  
   Sources: [Etymonline: rely](https://www.etymonline.com/word/rely), [Etymonline: reliability](https://www.etymonline.com/word/reliability), [Etymonline: unreliable](https://www.etymonline.com/word/unreliable).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for all curated spellings:

| Family | Lemma | Active vocabulary | Boku POS |
|---|---|---|---|
| Appear | appear | Present | verb |
| Appear | appearance | Present | noun |
| Appear | disappear | Present | verb |
| Appear | disappearance | Present | noun |
| Believe | believe | Present | verb |
| Believe | belief | Present | noun |
| Believe | believable | Absent | None |
| Believe | unbelievable | Absent | None |
| Believe | believably | Absent | None |
| Explain | explain | Present | verb |
| Explain | explained | Absent | None |
| Explain | explanation | Present | noun |
| Explain | explanatory | Present | adjective |
| Rely | rely | Absent | verb (metadata-only) |
| Rely | reliable | Present | adjective |
| Rely | reliably | Absent | None |
| Rely | reliability | Absent | None |
| Rely | unreliable | Absent | None |
| Rely | unreliability | Absent | None |

All active entries in these checks have POS metadata. The spelling *rely* has a verb metadata record but no active vocabulary row, so it must not be treated as an active dictionary entry. The absent spellings remain research candidates only.

## Derivation graph and WordCard safeguards

- Preserve *appearance* as a borrowed Latin/French formation, while keeping *disappearance* as the English *disappear + -ance* formation.
- Keep *disappear* under *dis-* + *appear*.
- Preserve the historical relationship and spelling analogy between *believe* and *belief*; do not invent a direct English suffix edge.
- Keep *believably* downstream of *believable*, and *unbelievable* as *un-* + *believable*.
- Preserve *explanation* and *explanatory* as learned Latin formations related to *explain*, not simplistic English suffix chains.
- Keep *reliably* and *reliability* under *reliable*; keep *unreliable* as *un-* + *reliable* and *unreliability* under *unreliable*.
- No word inclusion, POS change, family membership, or graph edge is approved by this report.
