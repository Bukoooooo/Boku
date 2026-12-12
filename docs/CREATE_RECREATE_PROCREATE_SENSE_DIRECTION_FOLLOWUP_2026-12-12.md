# Create-family recreate / recreation / procreate sense and direction follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Sense-aware review of the two recreate verbs, the two recreation noun histories, and the uncertain direction of procreate/procreation.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## Findings

### 1. The two recreate verbs must remain distinct

Online Etymology Dictionary separates:

- **recreate / recreate (refresh sense)**: a verb meaning restore, revive, refresh, or cheer. Its history is traced to Latin `recreatus`, the past participle of `recreare`. This is the older English sense.
- **re-create / recreate (create-anew sense)**: a verb meaning create again or make anew, attested from the 1580s and analyzed as English `re- + create`.

The spelling alone is insufficient to identify the lexeme. Pronunciation and stress distinguish the senses in ordinary use: the refresh verb has initial stress, while the create-anew form gives the prefix its own syllabic prominence and is commonly hyphenated as **re-create**. A modern learner-facing graph should use separate sense-qualified nodes, not a single undifferentiated `recreate#verb` node.

An additional historical complication should remain visible: Etymologically's OED-based synthesis reports that the create-anew sense may initially have been a reanalysis of the older Latin borrowing, before being understood as productive English `re- + create`. Etymonline describes the create-anew form directly as `re- + create`. Record both accounts as historical/synchronic analyses rather than pretending the sources are identical.

### 2. Recreation has two noun histories/senses

- **recreation (refreshment/leisure)** is attested in English from the late 14th century through Old French `recreacion`, from Latin `recreationem`, with the historical meaning of recovery or refreshment. The amusement/leisure sense is recorded by about 1400. This noun is not a modern English suffixal derivative of the refresh-sense verb.
- **re-creation (new creation/regeneration)** is separately recorded from the early 15th century, with “act of creating anew” recorded in the 16th century. This sense is related to the create-anew verb and should be distinguished by sense, pronunciation, and where needed hyphenation.

The two noun senses share ultimate Latin material but do not support a single simple modern English derivational edge. The leisure noun is historically older than the English create-anew verb.

### 3. Recreational belongs to the leisure noun branch

Etymonline explicitly dates **recreational** to the 1650s and derives it from **recreation + -al**. **Recreationally** is listed as a related form. The immediate-base path is therefore:

`recreation#noun[leisure/refreshment] → recreational#adjective → recreationally#adverb`

Do not route these through the create-anew sense of `recreate`.

### 4. Procreate remains directionally unresolved

Etymonline dates **procreate** to the 1530s and explicitly gives two possibilities: a back-formation from **procreation**, or a borrowing/formation from Latin `procreatus`, the past participle of `procreare`. **Procreation** entered English earlier, in the late 14th century, through Old French and Latin. **Procreative** is explicitly analyzed as **procreate + -ive**, with **procreativeness** recorded as a related noun.

Consequences:

- Keep `procreate#verb` and `procreation#noun` related historically, but do not assert either a modern English `procreate → procreation` derivation or a confirmed back-formation edge.
- Preserve the two-source uncertainty for the verb.
- The adjective **procreative** has a source-supported immediate base in **procreate**; this is a separate later English formation.

## Evidence table

| Form | POS | Evidence / immediate-base status | Review treatment |
|---|---|---|---|
| recreate (refresh/restore) | verb | Latin borrowing history via `recreatus` / `recreare` | Separate sense-qualified lexical node; not English `re- + create` |
| re-create (create anew) | verb | English `re- + create` account; possible historical reanalysis noted by OED-based source | Separate sense-qualified node; retain hyphen/pronunciation metadata |
| recreation (leisure/refreshment) | noun | Old French / Latin borrowing, late 14th c. | Separate from re-creation sense |
| re-creation (new creation) | noun | “New creation” / “act of creating anew” sense, early 15th/16th c. | Sense-qualified relation to create-anew branch; immediate edge not forced |
| recreational | adjective | Explicitly `recreation + -al` | Immediate base is leisure/refreshment noun |
| recreationally | adverb | Listed as related form under recreational | Candidate `recreational#adjective → recreationally#adverb`; exact entry formation line not independently retrieved here |
| procreate | verb | Possible back-formation from procreation OR Latin-derived form | Direction unresolved |
| procreation | noun | Old French / Latin borrowing, late 14th c. | Do not assume English `procreate + -ion` |
| procreative | adjective | Explicitly `procreate + -ive` | Supported immediate-base candidate |
| procreativeness | noun | Listed as related form under procreative | Candidate only; exact POS/formation line needs separate check |

## Source records

1. Online Etymology Dictionary, **recreate**: https://www.etymonline.com/word/recreate  
   Separates the refresh/restore verb from the create-anew verb and dates the latter to the 1580s.
2. Online Etymology Dictionary, **recreation**: https://www.etymonline.com/word/recreation  
   Gives the late-14th-century borrowing history and distinguishes the re-creation noun sense.
3. Online Etymology Dictionary, **recreational**: https://www.etymonline.com/word/recreational  
   Explicitly analyzes recreational as recreation + -al and lists recreationally as related.
4. Online Etymology Dictionary, **procreate**: https://www.etymonline.com/word/procreate  
   Explicitly preserves the alternative back-formation / Latin-origin analyses and identifies procreative as procreate + -ive.
5. Etymologically, **recreate** (synthesis citing OED and other dictionaries): https://etymologically.com/en/recreate  
   Distinguishes the two recreate lexemes, discusses pronunciation and hyphenation, and reports the OED's possible reanalysis account.
6. NET Bible lexicon, **recreate**: https://classic.net.bible.org/lexicon.php/lexicon.php?word=recreate  
   Confirms verb POS and records the overlapping historical “create anew / refresh” dictionary explanation.
7. Webster's Revised Unabridged Dictionary (1913), via Project Gutenberg, entries **recreate**, **recreation**, and **re-creation**: https://www.gutenberg.org/files/667/667-h/667-h.htm  
   Distinguishes the two noun senses typographically and semantically, supporting the need for separate sense records.

## Decision boundary

This note resolves the lexical boundary and documents the competing histories; it does **not** adjudicate any primary-ledger human decision. No absent form is recommended for automatic import. Do not collapse homographs, infer an English edge from shared Latin ancestry, or convert the uncertain procreate/procreation direction into a confirmed graph edge.
