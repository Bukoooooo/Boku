# Use / useful / useless family case study

**Date:** 2026-12-12  
**Status:** Research-only. No graph edges, seed forms, POS records, human decisions, approvals, or production data were changed.

## Historical evidence and POS

| Form | POS | Source-supported history | Boku treatment |
|---|---|---|---|
| use | verb | c. 1200, from Old French *user*, from Vulgar Latin *usare*, from Latin *uti*. | Borrowed verb; lexical base for later English derivations. |
| use | noun | c. 1300, from Anglo-French/Old French *us*, from Latin *usus*. | Separate noun borrowing; do not assume noun is simply converted from English verb. |
| used | adjective | Past-participial adjective from *use* (verb), recorded from the 1590s in the sense “second-hand.” | Participial adjective; distinguish from verb inflection and the construction “used to.” |
| useful | adjective | 1590s, from *use* (noun) + -ful. | Strong candidate use#noun → useful#adjective. |
| usefully | adverb | Listed as a related form under *useful*. | Candidate useful#adjective → usefully#adverb; verify lexical/POS record. |
| usefulness | noun | Listed as a related form under *useful*. | Candidate useful#adjective → usefulness#noun; verify source and immediate formation. |
| useless | adjective | 1590s, from *use* (noun) + -less. | Strong candidate use#noun → useless#adjective. |
| uselessly | adverb | Listed as a related form under *useless*. | Candidate useless#adjective → uselessly#adverb; verify lexical/POS record. |
| uselessness | noun | Listed as a related form under *useless*. | Candidate useless#adjective → uselessness#noun; verify lexical/POS record. |
| usable | adjective | Late 14th century from Old French *usable*; not common before c. 1840, when probably re-formed from English *use + -able*. | Two-stage history: early borrowing and later English re-formation. Preserve both. |
| reuse | verb / noun | Verb 1843 and noun 1850, re- + use. | Explicit prefixal verb and noun; preserve POS nodes separately. |
| reusable | adjective | 1922, from re- “again” + usable. | Candidate usable#adjective → reusable#adjective. |
| reuseable | adjective | Wiktionary lists this as an alternative spelling of reusable. | Spelling variant, not a separate derivational lemma. |
| unusable | adjective | Listed as a related form under *usable*. | Candidate un- + usable; verify exact lexical entry and sense. |
| usage | noun | c. 1300, from Anglo-French/Old French *usage*, from *us*, from Latin *usus*. | Historical borrowing; not automatically English use + -age. |
| user | noun | c. 1400, agent noun from *use* (verb). | Strong candidate use#verb → user#noun. |
| misuse | verb / noun | Late 14th century, from mis- + use (verb) and in part from Old French *mesuser*; noun from mis- + use (noun) and in part from Old French *mesus*. | Prefixal English formation with a French borrowing contribution; keep verb and noun analyses distinct. |
| utilize | verb | 1794, from French *utiliser*, from Italian *utilizzare*, from *utile*, Latin *utilis*, from *uti*. | Borrowing, not an English derivative of *use*. |
| utilization | noun | 1847, noun of action from *utilize*. | Candidate utilize#verb → utilization#noun. |
| utility | noun | Late 14th century from Old French *utilite*, from Latin *utilitas*, from *utilis*. | Borrowing from French/Latin; shared root with use, not direct English derivation. |

## Candidate relation map

| Target | POS | Proposed immediate base | Evidence status |
|---|---|---|---|
| useful | adjective | use#noun | Explicit use + -ful |
| useless | adjective | use#noun | Explicit use + -less |
| user | noun | use#verb | Explicit agent noun |
| usefully | adverb | useful#adjective | Candidate; verify lexical/POS row |
| usefulness | noun | useful#adjective | Candidate; verify lexical/POS row |
| uselessly | adverb | useless#adjective | Candidate; verify lexical/POS row |
| uselessness | noun | useless#adjective | Candidate; verify lexical/POS row |
| reuse | verb/noun | use#verb / use#noun | Explicit re- + use; separate POS/senses |
| reusable | adjective | usable#adjective | Explicit re- + usable |
| reuseable | adjective | reusable#adjective | Alternative spelling only; do not create a duplicate lemma node |
| utilization | noun | utilize#verb | Explicit noun of action |
| usable | adjective | Old French usable; later possible English use + -able re-formation | Preserve borrowing and re-formation analyses |
| usage | noun | Old French usage | Borrowing, not automatic English suffixation |
| utility | noun | Old French utilité / Latin utilitas | Borrowing and shared root only |
| utilize | verb | French utiliser / Italian utilizzare | Borrowing, not an English child of use |
| misuse | verb/noun | use verb/noun with mis-; French forms also contributed | Separate POS-specific analyses |

## Research conclusions

1. *Useful* and *useless* are explicitly based on the noun *use*, while *user* is an agent noun from the verb *use*. This is a valuable POS-sensitive example: the same spelling must resolve to distinct noun and verb nodes.
2. *Usage* is a French borrowing and should not be automatically generated as English *use + -age*.
3. *Usable* has a layered history: it was borrowed from Old French, then probably re-formed from English *use + -able* around the 19th century. Store both historical and later synchronic evidence where supported.
4. *Misuse* has both prefixal English structure and French contribution. Preserve its noun and verb senses separately.
5. *Utilize*, *utilization*, and *utility* share Latin *uti/utilis* background with *use*, but *utilize* entered through French/Italian and *utility* through French/Latin. They are not automatically English derivations from *use*.
6. *Reusable* is based on *usable*, not directly on the verb *use*. *Reuse* is re- + use (verb and noun); *reuseable* is an alternative spelling of *reusable*, not a distinct derivational form. No candidate edge is approved for production.

## Sources

Online Etymology Dictionary, accessed 2026-12-12:

- [use](https://www.etymonline.com/word/use)
- [useful](https://www.etymonline.com/word/useful)
- [useless](https://www.etymonline.com/word/useless)
- [usable](https://www.etymonline.com/word/usable)
- [usage](https://www.etymonline.com/word/usage)
- [user](https://www.etymonline.com/word/user)
- [misuse](https://www.etymonline.com/word/misuse)
- [utilize](https://www.etymonline.com/word/utilize)
- [utilization](https://www.etymonline.com/word/utilization)
- [utility](https://www.etymonline.com/word/utility)
- [reuse](https://www.etymonline.com/word/reuse)
- [reusable](https://www.etymonline.com/word/reusable)
- [reuseable](https://en.wiktionary.org/wiki/reuseable)


## Additional named-seed forms

| Form | POS | Evidence / immediate base | Treatment |
|---|---|---|---|
| usability | noun | Wiktionary gives two analyses: usable + -ity or use + -ability. | Preserve competing segmentations; do not force one immediate base without project policy. |
| reusability | noun | Wiktionary explicitly analyzes reuse + -ability. | Immediate base reuse#verb/noun; preserve the -ability construction rather than flattening to use. |
| disuse | noun / verb | Noun from dis- + use; verb entered from or on analogy with Old French desuser. | Separate noun and verb histories; do not assume one simple English prefixation for both. |

Sources: [usability](https://en.wiktionary.org/wiki/usability), [reusability](https://en.wiktionary.org/wiki/reusability), [disuse](https://www.etymonline.com/word/disuse).


## 2026-12-12 lexical/POS follow-up

- **Usability** remains a genuine competing-analysis case: Wiktionary gives *usable + -ity* or *use + -ability*. Do not select one immediate base without an explicit project rule or additional source evidence. [usability](https://en.wiktionary.org/wiki/usability)
- **Unusable** is explicitly *un- + usable* and has both adjective and noun uses. The adjective and noun records should not be collapsed. [unusable](https://en.wiktionary.org/wiki/unusable)
- **Unusability** is explicitly *un- + usability* (noun), which gives a clear immediate base even while *usability* itself has competing analyses. [unusability](https://en.wiktionary.org/wiki/unusability)
- **Reuse** has both noun and verb uses; Wiktionary gives *re- + use*. Preserve the POS distinction on the two records. [reuse](https://en.wiktionary.org/wiki/reuse)
- **Reusable** is explicitly *reuse + -able*, and **reusably** is *reusable + -ly*. This makes the adjective, rather than the root verb *use*, the immediate base of the adverb. [reusable](https://en.wiktionary.org/wiki/reusable) · [reusably](https://en.wiktionary.org/wiki/reusably)
- **Disuse** has separate noun and verb histories. Etymonline traces the noun to *dis- + use*, while the verb came from or on analogy with Old French *desuser*. Do not force both POS records into one identical derivational history. [disuse](https://www.etymonline.com/word/disuse)
- No graph edge or human decision was approved.
