# RUN Family Lexical and POS Audit (2026-12-12)

## Scope and exact reconciliation

Audited 79 unique candidate spellings/expressions against the research-branch snapshots. Active vocabulary entries and their POS metadata are listed below:

| Active entry | POS metadata |
|---|---|
| `run` | noun, verb |
| `running` | adjective, noun, verb |
| `runner` | noun |
| `runway` | noun |

## Lexical findings

- **run** is historically complex. The modern verb reflects a merger of related Old English verbs, notably intransitive `rinnan/irnan` “run, flow” and transitive `ærnan/earnan` “ride, run to, reach.” Their forms and histories interacted with Scandinavian cognates. The exact deeper Indo-European derivation is disputed, so do not state a certain PIE root.
- **ran** is the irregular past tense; **run** is the past participle. **running** is the inflectional -ing form, also lexicalized as noun/adjective. **runs** is third-person singular inflection.
- **runner** is a direct agent noun from run, attested in Middle English.
- **runway** is a lexicalized compound from run + way. It is a valid semantic family member but should be represented as a compound, not suffixal derivation.
- **rerun**, **outrun**, **overrun**, **underrun**, and **forerun** are prefixed/compound verb formations with their own inflectional paradigms. Preserve each lemma and its derived forms separately.
- **runaway**, **runabout**, **runaround**, **run-in**, **runoff**, **run-up**, **run-down**, and **run-through** are lexicalized compounds or phrase-derived formations. Treat them individually according to dictionary status and POS.
- **runic**, **rune**, **runestone**, **runology**, and **runologist** are not run-family derivations. The resemblance of rune/run is not evidence of a morphological relationship.
- **runnel** is a separate historically related form, but its precise route should be reviewed independently rather than auto-linked by spelling.
- Reject forms such as **runny** unless a reliable source establishes the intended derivation and sense. Do not generate edges from orthographic similarity.

## Exact inventory

run`, `runs`, `ran`, `running`, `runner`, `runners`, `runnable`, `runnability`, `runny`, `runlet`, `runless`, `runaway`, `runaways`, `runabout`, `runaround`, `run-in`, `run-in's`, `runoff`, `run-off`, `runout`, `run-out`, `run-through`, `run-up`, `run-up's`, `run-down`, `run-downs`, `run-downward`, `run-downwards`, `run-of-the-mill`, `run-of-river`, `run-of-river's`, `overrun`, `overruns`, `overran`, `overrunning`, `overruning`, `overrunner`, `overrunnable`, `underrun`, `underruns`, `underran`, `underrunning`, `outrun`, `outruns`, `outran`, `outrunning`, `outrunner`, `rerun`, `reruns`, `reran`, `rerunning`, `rerunnable`, `rerunner`, `misrun`, `misruns`, `misran`, `misrunning`, `forerun`, `foreruns`, `foreran`, `forerunning`, `runic`, `runestone`, `runology`, `runologist`, `runnel`, `runway`, `runways`, `runaroundish`, `runningly`, `runningness`, `runny-nosed`, `run-ins`, `run-ups`, `run-throughs`

## Review disposition

Active: `run`, `running`, `runner`, `runway`. All four have POS metadata. `runway` is compound-derived; `runner` is the direct agent noun; `running` includes inflectional and lexicalized uses. No metadata-only candidates; 75 candidates are absent from both files. No candidate is approved for import or graph membership by this audit.

## Sources

- Etymonline, [run](https://www.etymonline.com/word/run)
- Etymonline, [runner](https://www.etymonline.com/word/runner)
- Etymonline, [runway](https://www.etymonline.com/word/runway)
- Scholarly discussion of Old English and Middle English run/rennen forms: [University repository PDF](https://obirin.repo.nii.ac.jp/record/2083/files/AA12520681_9_1-12.pdf)

## Snapshot and safety boundary

Compared against `vocabulary.json` blob `24748b12af356bd3e65ab2fd35c411a7eadcfecb` and `word-metadata.json` blob `1ece540d0e49e6449339f90f694cc4792bdd6038`. Research-only. No production data or `main` changes.
