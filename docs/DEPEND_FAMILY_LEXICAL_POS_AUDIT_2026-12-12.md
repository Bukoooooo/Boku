# Depend-family lexical, POS, immediate-base, and spelling audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** All seven members of the curated `depend` group, plus high-value related derivatives and the dependent/dependant spelling distinction.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## Exact Boku dataset reconciliation

The machine-readable lexical coverage snapshot records all seven curated forms as present in active Boku vocabulary, with POS metadata:

| Form | Boku POS | Active vocabulary | Metadata |
|---|---|---:|---:|
| depend | verb | yes | yes |
| dependent | adjective, noun | yes | yes |
| dependence | noun | yes | yes |
| dependable | adjective | yes | yes |
| independent | adjective, noun | yes | yes |
| independence | noun | yes | yes |
| independently | adverb | yes | yes |

All seven rows have `human_decision: pending` and `review_status: not_adjudicated` in the snapshot. Presence and POS coverage are not morphology approval.

## Historical and morphological findings

### depend — verb

Etymonline dates the verb to the mid-15th century, from Old French `dependre` and directly from Latin `dependere`, from `de-` + `pendere` (“hang”). Its modern reliance sense is recorded from around 1500. The verb is a borrowed lexical item with Latin/French history; the family should not be reduced to an invented English prefix analysis.

### dependent — adjective and noun

The adjective entered English in the late 14th century from Old French `dependant`, the present-participle adjective of `dependre`; some uses are directly from Latin `dependentem`. The adjective sense “relying on” and later “subordinate / needing aid” should remain distinct in sense data.

The noun meaning a person who relies on another is attested from the 16th century. The noun spelling **dependant** is often used in British English, while **dependent** is the standard adjective spelling; dictionary and corpus records can use both spellings for nouns. Preserve the exact headword spelling rather than silently normalizing one into the other.

### dependence — noun

Etymonline records **dependence** from the early 15th century as an Old French / Medieval Latin borrowing, with spelling history affected by the competing French `-ance` and Latin `-ence` forms. It is not safe to treat it as a straightforward modern English `depend + -ence` coinage. The relation to `depend` is historically clear, but the edge type should preserve borrowing/formation history rather than asserting a productive English suffix operation.

### dependable — adjective

Etymonline explicitly analyzes **dependable** as English `depend + -able`, dated to 1735. Dictionary.com and Collins independently list adjective POS and the same `depend + -able` formation. This is a strong candidate for a direct English derivational relationship.

### independent — adjective and noun

Etymonline explicitly analyzes **independent** as `in- + dependent`, dated to the 1610s. It entered English with senses such as “not dependent on something else”; later person and political senses developed. Keep the adjective and noun uses distinct. Its immediate base is **dependent**, not directly **depend**.

### independence — noun

Etymonline explicitly analyzes **independence** as `independent + -ence`, dated to the 1630s. Its immediate base is the adjective **independent**, not **depend** or **dependence**. The related older form **independency** is recorded separately and should not be collapsed into this spelling.

### independently — adverb

Etymonline lists **independently** as a related form under **independent**. The immediate-base analysis is adjective **independent + -ly**. Retain adverb POS and avoid attaching it directly to the verb **depend**.

## Additional related derivative candidates

- **dependability** — noun; Dictionary.com gives `depend(able) + -ability`, and Cambridge confirms noun POS. This supports a layered relationship through **dependable**, but the source's parenthetical segmentation should be retained rather than silently choosing between `dependable + -ity` and a complex `depend(able) + -ability` analysis.
- **dependably** — adverb; Wiktionary explicitly gives **dependable + -ly**.
- **dependency** — noun; Etymonline dates it to the 1590s and analyzes it as **dependent + -cy**. It is a separate noun branch from **dependence**.
- **dependant** — noun spelling, especially British usage; retain as an orthographic/lexical variant where Boku's exact entry policy supports it, not as a different derivational base.
- **dependance** — historical spelling variant of **dependence**, now rare; do not merge silently without an orthographic-variant policy.

## Candidate relation map (not approved)

| Target | POS | Immediate base / history | Status |
|---|---|---|---|
| dependable | adjective | depend#verb + -able | Strong English derivation |
| dependent | adjective / noun | Old French / Latin borrowing history | Borrowing / historical relation; not a fresh English suffix edge |
| dependence | noun | Old French / Medieval Latin borrowing | Borrowing / historical relation |
| independent | adjective / noun | in- + dependent | Strong English prefixal formation |
| independence | noun | independent#adjective + -ence | Strong English suffixal formation |
| independently | adverb | independent#adjective + -ly | Strong English suffixal formation |
| dependability | noun | depend(able) + -ability; layered through dependable | Source segmentation requires preserving its complexity |
| dependably | adverb | dependable#adjective + -ly | Supported by Wiktionary |
| dependency | noun | dependent + -cy | Separate noun formation |
| dependant | noun | variant spelling/use of dependent | Orthographic/POS distinction |
| dependance | noun | historical variant of dependence | Orthographic variant |

## Sources

1. Online Etymology Dictionary, **depend**: https://www.etymonline.com/word/depend  
   Verb history and the linked dependable/dependence entries.
2. Online Etymology Dictionary, **independent**: https://www.etymonline.com/word/independent  
   Explicit `in- + dependent` analysis and `independent + -ence` analysis for independence.
3. Online Etymology Dictionary, **dependable**: https://www.etymonline.com/word/dependable  
   Explicit `depend + -able` formation.
4. Online Etymology Dictionary, **dependency**: https://www.etymonline.com/word/dependency  
   `dependent + -cy` and historical dependant/dependent spelling discussion.
5. Dictionary.com, **dependable**: https://www.dictionary.com/browse/dependable  
   Adjective POS, pronunciation, and `depend + -able` etymology; lists related derived forms.
6. Dictionary.com, **dependability**: https://www.dictionary.com/browse/dependability  
   Noun POS and `depend(able) + -ability` segmentation.
7. Cambridge English Dictionary, **dependability**: https://dictionary.cambridge.org/us/dictionary/english/dependability  
   Confirms noun POS and meaning.
8. Wiktionary, **dependably**: https://en.wiktionary.org/wiki/dependably  
   Gives the explicit `dependable + -ly` formation and adverb POS.
9. Etymonline, **reliable**: https://www.etymonline.com/word/reliable  
   Contrastive evidence: *reliable* is separately formed from `rely + -able`, despite its synonymy with *dependable*.

## Review boundary

This audit confirms exact active Boku coverage and documents source-supported POS/history/immediate bases. It does not approve any edge or alter the curated family. Keep every human decision pending. Do not infer that synonymy (*dependable* / *reliable*) implies derivational kinship, and do not conflate **dependence** with **dependency** or **dependent** with the noun spelling **dependant**.
