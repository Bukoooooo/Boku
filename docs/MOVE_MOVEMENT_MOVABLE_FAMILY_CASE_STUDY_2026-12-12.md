# Move / movement / movable family case study

**Date:** 2026-12-12  
**Status:** Research-only. No graph edges, seed forms, POS records, human decisions, approvals, or production data were changed.

## Historical evidence and POS

| Form | POS | Source-supported history | Boku treatment |
|---|---|---|---|
| move | verb / noun | Verb from late 13th century, through Anglo-French/Old French from Latin *movere*. Noun use from the mid-15th century, from the verb. | Verb is borrowed; noun is a later English conversion. |
| movement | noun | Late 14th century, from Old French *movement* and Medieval Latin *movimentum*, from Latin *movere*. | Historical French/Latin borrowing; do not automatically treat as English move + -ment. |
| moved | past / participle / adjective | Past tense and past participle of *move*; adjective uses are lexicalized by sense. | Inflectional form first; keep any adjective sense separate. |
| moving | participle / adjective | Present participle of *move*; adjective from late 14th century. | Inflectional participle plus lexicalized adjective senses; preserve POS and sense. |
| movable / moveable | adjective | Late 14th century, from Old French *movable*, from *moveir*. | Historical French borrowing; later English re-formation from move + -able is possible in some usage, but do not collapse the history. |
| movability | noun | Listed as a related form under *movable*. | Candidate movable#adjective → movability#noun; verify exact lexical source and spelling variant. |
| immovable | adjective | Late 14th century, from assimilated in- “not” + movable. | Prefixal form built on movable; historical source is consistent with this structure. |
| immovably | adverb | Listed as a related form under *immovable*. | Candidate immovable#adjective → immovably#adverb; verify lexical/POS record. |
| immovability | noun | Late 14th century, from immovable + -ity. | Explicit candidate immovable#adjective → immovability#noun. |
| remove | verb | Early 14th century, from Old French *remouvoir*, from Latin *removere*, re- “back, away” + *movere*. | Borrowed verb with Latin prefixal structure; not a modern English move → remove edge. |
| removal | noun | 1590s, from remove + -al. | Explicit candidate remove#verb → removal#noun. |
| removable | adjective | Early 15th century, from remove + -able. | Strong candidate remove#verb → removable#adjective. |
| removed | adjective / participle | Past participle of *remove*; adjective sense from 1540s onward. | Inflectional participle and lexicalized adjective should be distinct relation types. |
| remover | noun | Curated form; candidate agent noun from remove + -er, but a direct lexical source/POS check is still required. | Keep pending; do not infer solely from spelling. |
| unmoved | adjective / participle | un- + past participle of move. | Prefix-plus-participle form; distinguish from the simple adjective *moved*. |

## Candidate relation map

| Target | POS | Proposed immediate base | Evidence status |
|---|---|---|---|
| move#noun | noun | move#verb | English conversion |
| moved | past/participle/adjective | move#verb | Inflectional form; lexicalized adjective sense separate |
| moving | participle/adjective | move#verb | Inflectional participle; lexicalized adjective senses separate |
| removable | adjective | remove#verb | Explicit remove + -able |
| removal | noun | remove#verb | Explicit remove + -al |
| immovable | adjective | movable#adjective | Explicit in- + movable |
| immovability | noun | immovable#adjective | Explicit immovable + -ity |
| immovably | adverb | immovable#adjective | Candidate -ly formation |
| movement | noun | Old French movement / Medieval Latin movimentum | Borrowing, not automatic English move + -ment |
| movable | adjective | Old French movable | Borrowing; later re-formation possible |
| remove | verb | Latin removere via Old French | Borrowing; internal Latin re- + movere structure |
| movability | noun | movable#adjective | Candidate; verify exact lexical/POS row |
| remover | noun | remove#verb | Candidate agent noun; direct lexical source/POS check pending |
| unmoved | adjective | move#verb participle | Explicit un- + past participle; prefix-plus-participle relation |

## Research conclusions

1. *Movement* is the major false-friend risk: despite its transparent appearance, it entered English from Old French/Medieval Latin, not as a simple modern English *move + -ment* coinage.
2. *Movable* likewise entered through Old French. Later synchronic English segmentation may be useful, but should not erase the borrowing history.
3. *Remove* is historically Latin *re- + movere* via French. It is not a modern English prefixed derivative of *move*.
4. *Removable* is explicitly from the English verb *remove + -able*, a strong directed candidate. *Removal* is from *remove* but should keep its own noun-formation analysis.
5. *Immovable* is explicitly formed with negative *in-* on *movable*, and *immovability* from *immovable + -ity*.
6. Do not merge participial *moved/moving/removed* with derivational adjectives without POS and sense evidence. *Unmoved* is un- + the past participle, and *remover* remains pending a direct lexical/POS check. No edge is approved for production.

## Sources

Online Etymology Dictionary, accessed 2026-12-12:

- [move](https://www.etymonline.com/word/move)
- [movement](https://www.etymonline.com/word/movement)
- [moving](https://www.etymonline.com/word/moving)
- [movable](https://www.etymonline.com/word/movable)
- [immovable](https://www.etymonline.com/word/immovable)
- [remove](https://www.etymonline.com/word/remove)
- [removable](https://www.etymonline.com/word/removable)
- [mover](https://www.etymonline.com/word/mover)
- [unmoved](https://www.etymonline.com/word/unmoved)
- [removal](https://www.etymonline.com/word/removal)
- [unmoved](https://www.etymonline.com/word/unmoved)


## Additional named-seed form

| Form | POS | Evidence / immediate base | Treatment |
|---|---|---|---|
| removalist | noun | Wiktionary explicitly analyzes removal + -ist; regional senses include a person/company specializing in household removals. | Clear derivative of removal#noun, with regional/technical usage labels. |

Source: [removalist](https://en.wiktionary.org/wiki/removalist).


## 2026-12-12 lexical/POS follow-up

- Wiktionary explicitly analyzes **movability** as *move + -ability* (noun), although the adjective **movable** has an Old French borrowing history and a surface English reanalysis. Preserve both the historical pathway and the modern morphological analysis rather than overwriting one with the other. [movability](https://en.wiktionary.org/wiki/movability) · [movable](https://en.wiktionary.org/wiki/movable)
- **Immovably** is explicitly *immovable + -ly* (adverb); **immovability** is *immovable + -ity* (noun). [immovably](https://en.wiktionary.org/wiki/immovably) · [immovability](https://www.etymonline.com/word/immovability)
- **Unmovably** is explicitly *unmovable + -ly* (adverb), and **unmovable** has separate physical and figurative adjective senses. Do not collapse *unmovable* and *immovable* into one lexical item solely because they are near-synonyms. [unmovably](https://en.wiktionary.org/wiki/unmovably) · [unmovable](https://en.wiktionary.org/wiki/unmovable)
- These checks clarify immediate bases and POS but do not approve any edge. The distinct historical borrowing and English reanalysis layers remain important.
