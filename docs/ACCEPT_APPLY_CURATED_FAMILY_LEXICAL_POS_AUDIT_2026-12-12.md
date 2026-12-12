# Accept and apply curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The five curated *accept* forms and five curated *apply* forms, with immediate-base and exact active-dataset checks.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Accept family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| accept | verb | Borrowed from Old French *accepter* or directly from Latin *acceptare*, frequentative of *accipere* | Preserve the Latin borrowing path; Latin *ad-* + *capere* is deeper morphology, not a modern English prefix analysis. |
| acceptable | adjective | Borrowed from Old French *acceptable* and directly from Latin *acceptabilis* | Historically based on Latin *acceptare*; do not assume it was newly formed in English from *accept + -able*. |
| acceptance | noun | Borrowed from French *acceptance*, from *accepter* | Etymonline records an earlier English *acception* from Latin; current *acceptance* is a French borrowing, not an unambiguous English *accept + -ance* formation. |
| unacceptable | adjective | *un-* + *acceptable* | Explicit layered negative formation. |
| unacceptably | adverb | *unacceptable* + *-ly* | Adverb formed from the negative adjective. |

## 2. Apply family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| apply | verb | Borrowed through Old French *aploiier* and Latin *applicare* | Latin *ad-* + *plicare* (“fold”) is historical morphology; do not present it as a productive English prefix/suffix decomposition. |
| application | noun | Borrowed from Old French *aplicacion* and Latin *applicatio*, a noun of action from *applicare* | Preserve the borrowed nominal formation. Do not force a modern English *apply + -ation* edge. |
| applicant | noun | Borrowed from Latin *applicantem*, present participle of *applicare* | Historically an agent/participant noun; not necessarily a modern English *apply + -ant* formation. |
| applicable | adjective | Latin stem of *apply* + *-able* | Etymonline explicitly gives this formation. |
| inapplicable | adjective | *in-* + *applicable* | Explicit negative-prefix formation. Keep *applicable* as the immediate base. |

## Source evidence

1. **Accept / acceptable:** Etymonline traces *accept* to Old French / Latin *acceptare* and *acceptable* to Old French *acceptable* and Latin *acceptabilis*.  
   Sources: [Etymonline: accept](https://www.etymonline.com/word/accept), [Etymonline: acceptable](https://www.etymonline.com/word/acceptable).

2. **Acceptance:** Etymonline traces the current noun to French *acceptance*, from *accepter*, and contrasts the earlier English *acception* from Latin.  
   Source: [Etymonline: acceptance](https://www.etymonline.com/word/acceptance).

3. **Unacceptable:** Etymonline explicitly derives it from *un- + acceptable* and lists *unacceptably* as a related adverb.  
   Source: [Etymonline: unacceptable](https://www.etymonline.com/word/unacceptable).

4. **Apply / application:** Etymonline traces *apply* through Old French to Latin *applicare*, and *application* through Old French to Latin *applicatio*, a noun of action from *applicare*.  
   Sources: [Etymonline: apply](https://www.etymonline.com/word/apply), [Etymonline: application](https://www.etymonline.com/word/application).

5. **Applicant:** Etymonline traces the noun to Latin *applicantem*, the present participle of *applicare*.  
   Source: [Etymonline: applicant](https://www.etymonline.com/word/applicant).

6. **Applicable / inapplicable:** Etymonline explicitly derives *applicable* from the Latin stem of *apply* + *-able*, and *inapplicable* from *in- + applicable*.  
   Sources: [Etymonline: applicable](https://www.etymonline.com/word/applicable), [Etymonline: inapplicable](https://www.etymonline.com/word/inapplicable).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for all ten curated spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| accept | Present | verb |
| acceptable | Present | adjective |
| acceptance | Present | noun |
| unacceptable | Present | adjective |
| unacceptably | Absent | None |
| apply | Present | verb |
| application | Present | noun |
| applicant | Present | noun |
| applicable | Present | adjective |
| inapplicable | Absent | None |

Eight of ten curated spellings are active, and all eight have POS metadata. *Unacceptably* and *inapplicable* are absent from both active vocabulary and POS metadata. Absence is a coverage observation, not an import recommendation.

## Derivation graph and WordCard safeguards

- Preserve *accept*, *acceptable*, and *acceptance* as historically related borrowed forms; do not flatten the noun into a confirmed modern English *accept + -ance* derivation.
- Keep *unacceptable* under *acceptable* and *unacceptably* under *unacceptable*.
- Preserve *apply* and *application* as a borrowed verb/noun pair with Latin source morphology.
- Keep *applicant* as a Latin-derived participial noun rather than a simplistic English *-ant* child.
- Keep *applicable* under the Latin stem of *apply* + *-able*, and *inapplicable* under *applicable*.
- All inclusion and relation decisions remain pending human review. No word, POS, or graph edge is approved by this report.
