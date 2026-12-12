# Happy, run, and read family lexical/POS coverage audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Reconcile all 24 named expected lemmas in the happy, run, and read seed families against active Boku vocabulary and POS metadata; clarify immediate bases, sense distinctions, and inflection boundaries.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## 1. Exact Boku coverage reconciliation

The current lexical coverage snapshot reports:

| Family | Expected forms | Active in Boku | Missing |
|---|---:|---:|---:|
| happy | 6 | 4 | 2 |
| run | 8 | 3 | 5 |
| read | 10 | 3 | 7 |
| **Total** | **24** | **10** | **14** |

### happy

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| happy | adjective | yes | yes |
| happily | adverb | yes | yes |
| happiness | noun | yes | yes |
| unhappy | adjective | yes | yes |
| unhappily | — | no | no |
| unhappiness | — | no | no |

### run

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| run | noun, verb | yes | yes |
| runner | noun | yes | yes |
| running | adjective, noun, verb | yes | yes |
| overrun | — | no | no |
| rerun | — | no | no |
| runny | — | no | no |
| outrun | — | no | no |
| underrun | — | no | no |

### read

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| read | noun, verb | yes | yes |
| reader | noun | yes | yes |
| reading | noun, verb | yes | yes |
| readable | — | no | no |
| readability | — | no | no |
| unread | — | no | no |
| unreadable | — | no | no |
| reread | — | no | no |
| misread | — | no | no |
| readably | — | no | no |

The snapshot marks every expected lemma's human decision as pending. Absence from the active vocabulary is a coverage finding, not a recommendation to import automatically.

## 2. Happy family

### Word formation and POS

- **happy** is an adjective. Oxford traces the original “lucky” sense to Middle English **hap** (“good fortune”) + **-y**. Hap is historical/etymological context, not a modern direct family edge.
- **happily** is an adverb formed from **happy + -ly**.
- **happiness** is a noun formed from **happy + -ness**.
- **unhappy** is an adjective formed from **un- + happy**.
- **unhappiness** is a noun formed from **unhappy + -ness**. Preserve the layered immediate base; do not connect it directly to happy with a single -ness operation.
- **unhappily** is an adverb. Etymonline preserves two possible immediate-base analyses: **un- + happily** or **unhappy + -ly**. Keep both analyses in evidence and do not choose one without a project-level decision.

Oxford's word-family grouping independently confirms the adjective/adverb/noun POS pattern and contrasts happy/unhappy, happily/unhappily, and happiness/unhappiness. That is lexical/POS corroboration, not by itself proof of each derivational direction.

## 3. Run family

### Lexical history and branches

**run** is a verb and noun in Boku. Etymonline describes the modern verb as a merger of two related Old English verbs, *rinnan/irnan* and *ærnan/ear(n)an*. Preserve this historical complexity in the lexical note; do not pretend the modern spelling has one simple root history.

- **runner** is a noun, historically an agent noun from the verb **run**.
- **running** has adjective, noun, and verb/participle uses. The inflected participle/gerund must be distinguished from lexical noun and adjective uses. Do not represent every occurrence as a derivational lexeme or collapse its inflectional forms into derivation.
- **rerun** has verb and noun uses. The verb is **re- + run** (“run again”); the noun is a lexicalized result/event/program sense. Keep POS-specific records.
- **outrun** is a verb formed with **out- + run**.
- **overrun** has verb and noun uses. Its history includes Old English *oferyrnan*; modern senses include exceed, spread over, or overwhelm. It is not safely reducible to a newly coined modern **over- + run** edge for every sense.
- **runny** is an adjective, explicitly analyzed as **run + -y**; its “fluid/tending to run” sense is based on the verb.
- **underrun** is a technical/less common form with verb and noun uses in Wiktionary; preserve its technical status and do not elevate it to a core learner word without frequency and dictionary-level review.

### Inflection boundary

Forms such as **ran**, **run** (past participle), **runs**, and **running** in verbal use are inflectional forms of the verb, not separate derivational family members. The separate noun/adjective uses of running and noun use of rerun/overrun should be represented as lexical POS senses, not as evidence that every inflected surface form is a new derivative.

## 4. Read family

### Lexical history and branches

**read** is a verb and noun in Boku. Its verb is inherited from Old English *rædan/gerædan*, historically including meanings such as advise, counsel, and interpret.

- **reader** is a noun, an agent/person formation from **read**. Its Old English history is already lexicalized; preserve that history rather than assuming a recent productive suffix operation.
- **readable** is an adjective, formed from **read + -able**.
- **readability** is a noun based on **readable + -ity**. Do not connect it directly to read if the immediate base is represented.
- **readably** is an adverb based on **readable + -ly**.
- **unreadable** is an adjective formed from **un- + readable**. Preserve the adjective base and distinguish its “illegible,” “not enjoyable,” and computing senses.
- **unread** has adjective, verb, and computing-related noun uses. The adjective/prefixal sense is **un- + read**; do not collapse all POS senses into one node.
- **reread** is a verb formed with **re- + read** (“read again”). Its pronunciation and past-tense forms differ from the present, so inflection and pronunciation data must remain POS/sense-aware.
- **misread** is a verb formed with **mis- + read** (“interpret/read wrongly”). It has irregular past-tense and participial forms that should remain inflectional.
- **reading** has noun and verb uses in Boku. Preserve the lexical noun senses (activity, material, interpretation, measurement, and event) separately from the present participle/gerund of the verb.

## 5. Candidate relation map (not approved)

| Target | POS | Immediate base / relation | Treatment |
|---|---|---|---|
| happily | adverb | happy + -ly | Strong English derivation |
| happiness | noun | happy + -ness | Strong English derivation |
| unhappy | adjective | un- + happy | Strong English derivation |
| unhappiness | noun | unhappy + -ness | Layered derivation |
| unhappily | adverb | un- + happily OR unhappy + -ly | Preserve both source analyses |
| runner | noun | run (verb), agent noun | Lexicalized agent noun |
| running | adjective/noun/verb | run | Separate lexical POS uses from inflection/gerund |
| rerun | verb/noun | re- + run (verb); lexicalized noun | POS- and sense-specific |
| outrun | verb | out- + run | Prefixal verb |
| overrun | verb/noun | Old English *oferyrnan*; modern sense layering | Historical/prefixal complexity |
| runny | adjective | run + -y | Supported suffixal adjective |
| underrun | verb/noun | under- + run | Technical; lower-priority review |
| reader | noun | read (verb), agent noun | Historical lexicalized formation |
| readable | adjective | read + -able | Strong English derivation |
| readability | noun | readable + -ity | Layered derivation |
| readably | adverb | readable + -ly | Strong English derivation |
| unreadable | adjective | un- + readable | Layered prefixal formation |
| unread | adjective/verb/noun | un- + read for negative adjective; other POS senses distinct | Sense/POS review |
| reread | verb | re- + read | Prefixal verb |
| misread | verb | mis- + read | Prefixal verb |

## 6. Evidence records added

The primary supporting-evidence file now includes additional dictionary corroboration:

- **happy:** Oxford Advanced Learner's Dictionary entries for happy, happily, happiness, unhappy, unhappily, and unhappiness.
- **run:** Etymonline entries for runny, overrun, rerun, and outrun; Cambridge entries for overrun's verb/noun POS and irregular forms.
- **read:** Oxford entries for readable, readability, unreadable, reread, and misread; Cambridge entries for readability and readably.

The evidence ledger still marks all human decisions pending. These additional sources do not change approval state.

## 7. Sources

- Etymonline: https://www.etymonline.com/word/happy
- Etymonline: https://www.etymonline.com/word/happiness
- Etymonline: https://www.etymonline.com/word/happily
- Etymonline: https://www.etymonline.com/word/unhappy
- Etymonline: https://www.etymonline.com/word/unhappily
- Etymonline: https://www.etymonline.com/word/unhappiness
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/happy
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/happily
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/happiness
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/unhappy
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/unhappily
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/unhappiness
- Etymonline: https://www.etymonline.com/word/run
- Etymonline: https://www.etymonline.com/word/runner
- Etymonline: https://www.etymonline.com/word/rerun
- Etymonline: https://www.etymonline.com/word/outrun
- Etymonline: https://www.etymonline.com/word/overrun
- Etymonline: https://www.etymonline.com/word/runny
- Wiktionary: https://en.wiktionary.org/wiki/underrun
- Cambridge: https://dictionary.cambridge.org/us/dictionary/learner-english/overrun
- Cambridge: https://dictionary.cambridge.org/dictionary/english/overrun?topic=continue-and-last
- Etymonline: https://www.etymonline.com/word/read
- Etymonline: https://www.etymonline.com/word/readable
- Etymonline: https://www.etymonline.com/word/unreadable
- Wiktionary: https://en.wiktionary.org/wiki/reader
- Wiktionary: https://en.wiktionary.org/wiki/readably
- Wiktionary: https://en.wiktionary.org/wiki/unread
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/readable
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/readability?q=readability
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/unreadable
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/reread
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/misread
- Cambridge: https://dictionary.cambridge.org/us/dictionary/english/readably
- Cambridge: https://dictionary.cambridge.org/dictionary/english/readability

## Review boundary

This audit is a coverage and evidence report, not an import list. Do not add the 14 missing forms automatically. Do not approve any family membership or directed edge from dictionary word-family grouping alone. Keep derivation separate from inflection, preserve multiple POS and senses, retain uncertain immediate bases, and leave all human decisions pending.
