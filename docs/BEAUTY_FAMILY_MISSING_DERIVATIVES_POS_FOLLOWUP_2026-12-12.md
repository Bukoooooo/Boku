# Beauty-family missing derivatives: lexical POS follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Follow up the four forms absent from active vocabulary in the named beauty-family audit: *beautify*, *beautification*, *beautician*, and *beauteous*.  
**Status:** Research-only. No vocabulary rows, POS metadata, curated memberships, graph edges, human decisions, approvals, or `main` changes.

## Findings

| Lemma | POS | Formation / immediate-base interpretation | Treatment |
|---|---|---|---|
| beautify | verb | beauty + -fy | Strong derivational relation. Etymonline and the World English Historical Dictionary explicitly give *beauty + -fy*. |
| beautification | noun | Historically described as beauty + -fication; also synchronically related to beautify + -ication | Preserve the competing analyses. Etymonline gives *beauty + -fication*, while Wiktionary explicitly derives the noun from *beautify + -ication*. Do not force a single edge without a source-specific decision. |
| beautician | noun | beauty + -ician, with the ending modeled on *technician* | Agent/professional noun, not a transparent *beauty + -ian* form. Its history is 20th-century American English; the source describes the ending as modeled on *technician*. |
| beauteous | adjective | beauty + -ous | Strong adjective formation, but largely poetic/literary in modern usage and often displaced by *beautiful*. |

## Lexical and POS distinctions

1. **Beautify** is a verb meaning to make or render beautiful. Its base is the noun *beauty*, not the adjective *beautiful*. The intransitive “become beautiful” use is also recorded, though rarer.
2. **Beautification** is a noun meaning the act or process of making something beautiful. The historical analyses differ: Etymonline segments *beauty + -fication*, while Wiktionary treats it as *beautify + -ication*. Keep both source-attributed analyses visible. The noun is semantically related to the verb, but a single immediate-base claim should not be silently selected.
3. **Beautician** is a noun for a person working professionally in beauty treatment. Etymonline describes it as *beauty* plus an ending modeled on *technician*. This is not a generic suffix pattern to apply productively to arbitrary nouns.
4. **Beauteous** is an adjective formed from *beauty + -ous*. Its register is literary/poetic; it is not interchangeable in learner-priority terms with the much more common *beautiful*.
5. All four forms are valid lexical candidates, but their different POS, register, derivational patterns, and frequency must remain explicit.

## Candidate relationship map

- `beauty#noun → beautify#verb` (suffixation with -fy)
- `beauty#noun → beautician#noun` (professional/agent noun, -ician pattern)
- `beauty#noun → beauteous#adjective` (suffixation with -ous)
- `beautification#noun`: preserve both `beauty + -fication` and `beautify + -ication` source analyses pending adjudication.

No relationship is approved for production. The *beautification* ambiguity must not be hidden by a convenient graph path.

## Boku reconciliation

The named-family coverage audit records *beautify*, *beautification*, *beautician*, and *beauteous* as absent from active vocabulary in its snapshot. This follow-up adds lexical/POS evidence only. It does not claim any of these forms is active or metadata-backed now, and it does not approve them for import.

## Sources

- Etymonline, [beautify](https://www.etymonline.com/word/beautify): verb POS, *beauty + -fy*, and historical senses.
- World English Historical Dictionary, [beautify](https://wehd.com/8/Beautify.html): Oxford historical evidence and explicit *beauty + -fy* analysis.
- Etymonline, [beautification](https://www.etymonline.com/word/beautification): noun POS and *beauty + -fication* analysis.
- Wiktionary, [beautification](https://en.wiktionary.org/wiki/beautification): noun POS and alternative *beautify + -ication* analysis.
- Etymonline, [beautician](https://www.etymonline.com/word/beautician): noun POS, first-attestation context, and modeled *technician* ending.
- Etymonline, [beauteous](https://www.etymonline.com/word/beauteous): adjective POS, *beauty + -ous*, and poetic/literary register.
- Etymologically, [beauteous](https://etymologically.com/en/beauteous): corroborating formation and early attestation.
- New Fowler's Modern English Usage, [beauteous / beautician](https://content.fimsschools.com/pdf/New%20Learn%20English/The%20New%20Fowlers%20Modern%20English%20Usage.pdf#page=125): literary register of *beauteous* and usage commentary on *beautician*.

## Review status

- POS is established for all four forms.
- The *beautification* immediate-base analysis remains explicitly unresolved between sources.
- *Beautician* is treated as a lexicalized professional noun, not an unrestricted suffix rule.
- *Beauteous* carries a literary register note.
- No import, vocabulary edit, metadata edit, family membership, graph edge, or human decision is approved.
