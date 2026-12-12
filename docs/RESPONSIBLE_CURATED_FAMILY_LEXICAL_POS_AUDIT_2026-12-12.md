# Responsible curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The five curated forms *responsible, responsibly, responsibility, irresponsible,* and *irresponsibly*, plus *irresponsibility* as a related derivative.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or main.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| responsible | adjective | Borrowed from obsolete French *responsable*, ultimately from Latin *respons-* (past-participle stem of *respondere*) | Treat as a borrowing, not a modern English *re- + sponsible* construction. Its Latin history includes *re-* + *spondere*, but that is an earlier Latin formation. |
| responsibly | adverb | *responsible* + *-ly* | A regular adjective-to-adverb derivative. |
| responsibility | noun | *responsible* + *-ity* | Etymonline and the OED identify the English formation from the adjective plus *-ity*. Keep the adjective as immediate base. |
| irresponsible | adjective | assimilated negative prefix *ir-* + *responsible* | Etymonline explicitly identifies the assimilated form of *in-* before *r*. This is not the unrelated spelling *unresponsible*. |
| irresponsibly | adverb | *irresponsible* + *-ly* | Layered adverb formation from the negative adjective. |
| irresponsibility | noun | *irresponsible* + *-ity* | Etymonline explicitly identifies this immediate base. Keep it distinct from *responsibility*, which is formed directly from *responsible*. |

## Source evidence

1. **Responsible:** Etymonline traces the adjective through obsolete French *responsable* to Latin *respons-* from *respondere* “respond, answer to, promise in return.” The Latin verb contains *re-* + *spondere*, but this historical structure should not be projected as a modern English segmentation of *responsible*.  
   Source: [Etymonline: responsible](https://www.etymonline.com/word/responsible).

2. **Responsibility:** Etymonline explicitly gives *responsible + -ity*. The Oxford English Dictionary entry reproduced by the First Circuit confirms that the word is “formed within English, by derivation” from *responsible* + *-ity*.  
   Sources: [Etymonline: responsibility](https://www.etymonline.com/word/responsibility), [Oxford English Dictionary: responsibility](https://www.ca1.uscourts.gov/sites/ca1/files/citations/OED_responsibility.pdf).

3. **Irresponsible:** Etymonline dates the adjective to the 1640s and analyzes it as the assimilated form of *in-* “not” + *responsible*. The negative prefix takes the form *ir-* before *r*.  
   Source: [Etymonline: irresponsible](https://www.etymonline.com/word/irresponsible).

4. **Irresponsibility:** Etymonline explicitly derives the noun from *irresponsible + -ity*. This confirms that the negative noun is based on the adjective, rather than formed by prefixing *ir-* directly to *responsibility*.  
   Source: [Etymonline: irresponsibility](https://www.etymonline.com/word/irresponsibility).

5. **Adverb forms:** Wiktionary explicitly gives *responsibly* from *responsible + -ly* and *irresponsibly* from *irresponsible + -ly*.  
   Sources: [Wiktionary: responsibly](https://en.wiktionary.org/wiki/responsibly), [Wiktionary: irresponsibly](https://en.wiktionary.org/wiki/irresponsibly).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| responsible | Present | adjective |
| responsibly | Absent | None |
| responsibility | Present | noun |
| irresponsible | Present | adjective |
| irresponsibly | Absent | None |
| irresponsibility | Absent | None |

Three of the five curated spellings are active (*responsible, responsibility,* and *irresponsible*); *responsibly* and *irresponsibly* are absent. The related noun *irresponsibility* is also absent. Absence is a coverage observation, not an import recommendation.

## Derivation graph and WordCard safeguards

- Preserve *responsible* as a French borrowing with a Latin historical source; do not segment it as a modern English *re-* prefix plus *sponsible*.
- Keep *responsibility* directly under *responsible*.
- Keep *irresponsible* as *ir-* + *responsible*.
- Keep *irresponsibly* under *irresponsible*, not directly under *responsible*.
- Keep *irresponsibility* under *irresponsible*; do not create a direct *ir-* + *responsibility* edge as the primary formation.
- The curated POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
