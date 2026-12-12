# Friend and comfort curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The five curated *friend* forms and five curated *comfort* forms, with exact Boku reconciliation and immediate-base checks.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Friend family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| friend | noun | Old English *freond*, historically a present-participial agent noun from a verb meaning “love” | Preserve its historical morphology and noun sense. |
| friendly | adjective; noun use in Boku | Old English *freondlic* = *friend* + *-ly* | The suffix here forms an adjective, not an adverb. Boku's noun POS is an additional sense/usage record and should not be silently removed. |
| friendship | noun | *friend* + *-ship* | A direct English suffixal formation. |
| friendliness | noun | *friendly* + *-ness* | Keep the adjective as immediate base, not *friend + -ness*. |
| unfriendly | adjective | *un-* + *friendly* | Layered negative formation; attach to *friendly*, not directly to *friend*. |

## 2. Comfort family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| comfort | noun; verb | Borrowed through Old French *confort* / *conforter* from Late Latin *confortare* | Preserve both English POS and the Latin historical structure. The verb and noun are closely related but retain separate senses. |
| comfortable | adjective | Borrowed from Anglo-French / Old French *confortable*, based on *conforter*; related to English *comfort* | Do not assume this was freshly coined in modern English by attaching *-able* to the English noun. The form was borrowed with its French morphology. |
| comfortably | adverb | *comfortable* + *-ly* | Direct adjective-to-adverb formation. |
| uncomfortable | adjective | *un-* + *comfortable* | Etymonline explicitly gives this immediate base. Its current main sense is “causing or feeling discomfort”; an older “inconsolable” sense is obsolete. |
| uncomfortably | adverb | *uncomfortable* + *-ly* | Adverb from the negative adjective, not directly from *comfort*. |

## Source evidence

1. **Friend / friendly:** Etymonline traces *friend* to Old English *freond* and *friendly* to Old English *freondlic*, explicitly identifying *friend + -ly*. The adjective's *-ly* must not be confused with the modern adverb-forming use of *-ly*.  
   Source: [Etymonline: friendly](https://www.etymonline.com/word/friendly).

2. **Unfriendly:** Etymonline explicitly analyzes *unfriendly* as *un- + friendly* and records *friendliness* as a related noun.  
   Source: [Etymonline: unfriendly](https://www.etymonline.com/word/unfriendly).

3. **Comfort:** Etymonline traces the noun and verb through Old French to Late Latin *confortare*, from an assimilated form of *com-* plus *fortis*.  
   Source: [Etymonline: comfort](https://www.etymonline.com/word/comfort).

4. **Comfortable / comfortably:** Etymonline traces *comfortable* to Anglo-French / Old French *confortable* and *comfortably* to *comfortable + -ly*.  
   Sources: [Etymonline: comfortable](https://www.etymonline.com/word/comfortable), [Etymonline: comfortably](https://www.etymonline.com/word/comfortably).

5. **Uncomfortable:** Etymonline explicitly gives *un- + comfortable* and records *uncomfortably* as a related adverb.  
   Source: [Etymonline: uncomfortable](https://www.etymonline.com/word/uncomfortable).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for the ten curated spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| friend | Present | noun |
| friendly | Present | adjective, noun |
| friendship | Present | noun |
| friendliness | Absent | None |
| unfriendly | Absent | None |
| comfort | Present | noun, verb |
| comfortable | Present | adjective |
| comfortably | Present | adverb |
| uncomfortable | Present | adjective |
| uncomfortably | Absent | None |

Seven of ten curated spellings are active, and all seven have POS metadata. The three absent forms (*friendliness, unfriendly,* and *uncomfortably*) are external lexical candidates only, not active Boku entries. Absence is not an import recommendation.

## Derivation graph and WordCard safeguards

- Keep *friendly* as an adjective derived from *friend*; its *-ly* is adjectival in this historical formation.
- Keep *friendliness* under *friendly* and *unfriendly* as *un- + friendly*.
- Keep *friendship* directly under *friend*.
- Preserve *comfortable* as an Anglo-French borrowing; keep *comfortably* under *comfortable*.
- Keep *uncomfortable* under *comfortable* and *uncomfortably* under *uncomfortable*.
- Preserve the separate noun and verb senses of *comfort*, and the adjective/noun POS records for *friendly*, pending human review.
- No word inclusion, POS change, family membership, or graph edge is approved by this report.
