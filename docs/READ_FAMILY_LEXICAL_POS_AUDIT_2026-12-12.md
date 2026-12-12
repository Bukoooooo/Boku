# READ Family Lexical and POS Audit (2026-12-12)

## Scope and exact reconciliation

Audited 71 unique spellings/expressions against the research-branch snapshots:
- `vocabulary.json`: 10,865 entries, blob `24748b12af356bd3e65ab2fd35c411a7eadcfecb`.
- `word-metadata.json`: 11,423 records, blob `1ece540d0e49e6449339f90f694cc4792bdd6038`.

Four candidates are active vocabulary entries, all with POS metadata. No metadata-only candidates were found; 67 are absent from both files.

| Active entry | POS metadata | Classification |
|---|---|---|
| `read` | noun, verb | Core verb and lexicalized noun |
| `reading` | noun, verb | Verbal inflection/gerund and lexicalized noun |
| `reader` | noun | Agent noun |
| `ready` | adjective, noun, verb | False-positive control; historical root differs |

## Historical and morphological findings

1. **read** descends from Old English `rǣdan`, whose senses included advise, counsel, interpret, explain, and read written text. Historical accounts describe a merger of two Old English verbs that had converged in form: a strong verb meaning advise/counsel and a weak verb meaning make ready. The ordinary modern reading sense developed within this complex history. Avoid assigning every historical sense to one uncomplicated derivational chain.
2. **Irregular inflection.** The present is `read` (pronounced /riːd/), while the past and past participle are also spelled `read` but pronounced /rɛd/. These are inflections, not derivational family members. Do not infer past tense from spelling alone.
3. **reading** is the `-ing` form of read, with verbal, gerund, and established noun uses. Keep inflectional and lexicalized noun senses distinct. The noun is historically attested as an Old English verbal noun.
4. **reader** is an agent noun from Old English `rǣdere`, historically “one who counsels” and “person who reads aloud.” This is a direct lexical family member and active in Boku.
5. **readable** is formed from read + `-able`; **readably** and **readableness** derive from readable. **readability** is historically recorded as a later noun associated with readable. Keep the immediate-base evidence for each item instead of flattening all to direct derivatives of read.
6. **unreadable** is a negative formation based on readable; **unreadably** and **unreadability** form downstream branches. **unread** is a participial/adjectival form, with verbal inflection distinct from its adjective uses.
7. **misread** is a prefixed verb formation and also has irregular forms that are spelled identically across present/past contexts. **misreading** can be inflectional/gerund or a lexicalized noun. Sense and POS must be tracked.
8. **reread** is a transparent `re- + read` verb. Its past tense is typically spelled `reread`, pronounced with the past-tense vowel, so it requires the same inflection/sound distinction.
9. **proofread** is a compound verb formed from proof + read. Its forms include proofreads, proofreading, and proofread (past/participle). **proofreader** is a derivative of proofread, but the whole branch should retain its compound base.
10. **lip-read** is a compound verb formed from lip + read. **lip-reading** and **lip-reader** belong to the compound-based branch. Preserve hyphenation and lexicalization policy.
11. **read-only** and **read-write** are technical compounds/expressions, not ordinary derivations. **readout** and **read-through** are lexicalized compound/phrase formations; confirm dictionary status and POS before import.
12. **ready** is not a derivative of modern read. Its adjective traces to Old English `rǣde/gerǣde` “prepared, ready,” and its verb derives from that adjective. The superficial historical resemblance reflects separate Old English material and sound/word-history complexity, not a direct modern read-family edge.

## Candidate inventory

`read`, `reads`, `reading`, `readings`, `reader`, `readers`, `readable`, `readably`, `readability`, `readableness`, `readless`, `readership`, `reread`, `rereads`, `rereading`, `rereadable`, `unread`, `unreadable`, `unreadably`, `unreadability`, `misread`, `misreads`, `misreading`, `misreadings`, `misreader`, `misreadable`, `misreadably`, `misreadability`, `proofread`, `proofreads`, `proofreading`, `proofreader`, `proofreaders`, `proofreadable`, `lipread`, `lipreads`, `lipreading`, `lipreader`, `mouthing`, `read-out`, `readout`, `read-through`, `readthrough`, `read-only`, `read-write`, `read-writeable`, `read-writeably`, `read-writeability`, `readjust`, `readjustment`, `readjustable`, `readmit`, `readmission`, `readmitted`, `readmitting`, `readopt`, `readoption`, `readopted`, `readopting`, `readapt`, `readaptation`, `readapted`, `readapting`, `readjusted`, `readjusting`, `readjusts`, `readymade`, `ready`, `readying`, `readied`, `readerly`, `readership`.

The inventory includes a deliberately broad set of prefixed lookalikes. In particular, `readjust`, `readmit`, `readopt`, and `readapt` begin with the letters read but are formations with `re- + adjust/admit/adopt/adapt`, not members of the read family. `ready` is likewise a historical false positive.

## Review disposition

- Keep `read` verb/noun, `reading` verb/noun, and homographic present/past forms sense-aware.
- Preserve `reader` as a direct agent noun.
- Keep derivation chains (readable → readability; unreadable → unreadability) layered where evidence supports them.
- Keep proofread and lip-read branches as compounds, not simple affixation.
- Exclude readjust/readmit/readopt/readapt and ready from the direct read family.
- No candidate is approved for import or graph membership by this audit.

## Sources

- Etymonline, [read](https://www.etymonline.com/word/read)
- Etymonline, [reader](https://www.etymonline.com/word/reader)
- Etymonline, [reading](https://www.etymonline.com/word/Reading)
- Etymonline, [readable](https://www.etymonline.com/word/readable)
- Etymonline, [ready](https://www.etymonline.com/word/ready)
- Etymonline, [readiness](https://www.etymonline.com/word/readiness)
- Wiktionary, [Old English rǣdan](https://en.wiktionary.org/wiki/r%C3%A6dan)
- Hines, “New Light on Literacy in Eighth-Century East Anglia: A Runic Inscription from Baconsthorpe, Norfolk,” *Anglia* (2011).

## Safety boundary

Research-only. No vocabulary, metadata, family membership, graph edges, approvals, production data, or `main` changes.
