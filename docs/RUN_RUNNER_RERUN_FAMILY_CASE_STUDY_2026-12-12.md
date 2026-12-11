# Run / runner / rerun family case study

**Date:** 2026-12-12  
**Status:** Research-only. No graph edges, seed forms, POS records, human decisions, approvals, or production data were changed.

## Historical evidence and POS

| Form | POS | Source-supported history | Boku treatment |
|---|---|---|---|
| run | verb | Old English; modern verb is a merger of two related Old English verbs, including intransitive *rinnan/irnan* and transitive *ærnan/earnan*. | Inherited verb with complex historical merger; preserve source note. |
| run | noun | Seed family includes the noun; exact lexical entry not checked in this pass. | Separate noun POS node; hold for source verification. |
| runner | noun | c. 1300, agent noun from *run* (verb). | Strong English agent-noun relation run#verb → runner#noun. |
| running | participle / adjective / noun | Present participle of run; adjective and noun uses need separate lexical treatment. | Inflectional participle plus lexicalized adjective/gerund senses; do not treat as one derivational edge. |
| runny | adjective | Seed form; direct lexical source not checked in this pass. | Hold pending direct source/POS evidence. |
| rerun | verb / noun | 1804, re- “again” + run (verb); noun uses later. | Strong prefixal verb candidate; noun use is later conversion. |
| overrun | verb / noun | Middle English *overrennen*, from Old English *oferyrnan*, over- + run. | Historical prefixal formation; preserve old morphology and later noun sense. |
| outrun | verb | Early 14th century, out- + run; senses include flow out and later outstrip in running. | Strong prefixal candidate; preserve sense history. |
| underrun | verb / noun | Seed form; direct lexical source not checked in this pass. | Hold pending source and sense verification. |
| ran | verb form | Past tense of run. | Inflectional form only, not a derivational lemma. |
| running | noun | Verbal noun/gerund use; exact senses and lexicalization should be separated. | POS-specific lexical record, not a derivational family member by default. |

## Candidate relation map

| Target | POS | Proposed immediate base | Evidence status |
|---|---|---|---|
| rerun#verb | verb | run#verb | Explicit re- + run |
| rerun#noun | noun | rerun#verb | Later noun conversion |
| overrun#verb | verb | run#verb | Old English over- + run |
| outrun#verb | verb | run#verb | Explicit out- + run |
| runner | noun | run#verb | Explicit agent noun |
| running | participle/adjective | run#verb | Inflectional form; adjective senses separate |
| ran | verb form | run#verb | Inflection only, not derivation |
| runny | adjective | unresolved | Direct lexical evidence required |
| underrun | verb/noun | run | Direct lexical evidence required |

## Research conclusions

1. *Run* has a historically complex verb paradigm: the modern verb reflects a merger of related Old English verbs. This matters for inflectional data and should not be hidden by a simple lemma-only graph.
2. *Rerun*, *overrun*, and *outrun* have clear prefixal histories, but their senses have expanded over time.
3. The past tense *ran* is an inflection, not a derivative. The past participle and gerund/participle *running* likewise require a dedicated inflectional layer.
4. *Runner* is an explicit agent noun from *run*. *Runny* and *underrun* need direct lexical-source verification before any relationship is accepted.
5. No graph edge is approved for production.

## Sources

Online Etymology Dictionary, accessed 2026-12-12:

- [run](https://www.etymonline.com/word/run)
- [rerun](https://www.etymonline.com/word/rerun)
- [overrun](https://www.etymonline.com/word/overrun)
- [outrun](https://www.etymonline.com/word/outrun)
- [runner](https://www.etymonline.com/word/runner)
