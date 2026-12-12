# Act curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Research-only review of the eight `act` seed lemmas against exact Boku vocabulary and POS metadata.  
**Status:** No production vocabulary, metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

All eight seed spellings are present in the active vocabulary and all eight have POS metadata.

| Lemma | Boku POS | Dataset note |
|---|---|---|
| `act` | noun, verb | Both parts of speech are represented. |
| `action` | noun, verb | The active record's displayed gloss is legal-action-specific; POS does not establish sense coverage. |
| `active` | adjective, noun | Preserve both POS values; adjective is central to this family. |
| `actively` | adverb | Clear adverbial derivative of `active`. |
| `activity` | noun | Historical borrowing, not a fresh English `active + -ity` formation. |
| `actor` | noun | Historical Latin agent noun, not safely modeled as a newly coined English `act + -or` edge. |
| `activate` | verb | English formation from `active + -ate`. |
| `activation` | noun | Action/process noun from `activate`. |

## Historical and morphological findings

1. **`act`** entered English as both noun and verb from Latin forms associated with `agere` ("do, drive, set in motion"). Modern English verbal senses were likely influenced by the noun, so the historical relationship is not simply a one-way modern derivation from today's verb.
2. **`action`** is a medieval borrowing through Anglo-French/Old French from Latin `actio`, a noun of action formed on the Latin participial stem of `agere`. Shared Latin ancestry with `act` does not by itself prove a modern English `act → action` suffix edge.
3. **`active`** is also a borrowing through Old French and/or directly from Latin `activus`, based on `actus`. Do not classify it as a modern English `act + -ive` coinage merely because the segmentation looks transparent.
4. **`actively`** is the clear English adverbial formation `active + -ly`.
5. **`activity`** is recorded in English from Old French `activité`, ultimately Medieval Latin `activitas`, based on Latin `activus`. Preserve its borrowing history rather than treating it as an ordinary English `active + -ity` derivation.
6. **`actor`** comes from Latin `actor`, an agent noun from `agere`. Its historical Latin formation is real, but it should not be represented as an automatically approved modern English suffix edge from `act`.
7. **`activate`** is an English verb formed from `active + -ate`; **`activation`** is the noun of action from `activate`. This is the strongest transparent modern English derivational branch in the seed set.

## Provisional relation map

- Historical cognate/borrowing cluster: `act`, `action`, `active`, `activity`, `actor`. Keep the specific source-language histories and relation labels distinct; do not flatten them into a chain of English suffix edges.
- English derivation: `active → actively`.
- English derivation: `active → activate → activation`.

These are research conclusions, not approved graph edges. In particular, the common Latin base does not justify assigning every word to a single direct-parent chain.

## Additional candidates for later review

Potentially relevant forms include `activeness`, `activism`, `activist`, `inactivate`, `inactive`, `inactivity`, `react`, `reaction`, `reactive`, `reactor`, `enact`, `enactment`, `actress`, `actual`, and `actually`. These should be audited individually because several have distinct historical pathways, prefix bases, or semantic branches. Their mention here is a queue, not confirmation of Boku inclusion or family membership.

## Sources

- Etymonline, [act](https://www.etymonline.com/word/act): English noun/verb history and Latin `agere` background.
- Etymonline, [action](https://www.etymonline.com/word/action): Anglo-French/Old French and Latin borrowing history.
- Etymonline, [active](https://www.etymonline.com/word/active): Old French/Latin origin and links to `actively`, `activate`, and `activity`.
- Etymonline, [activity](https://www.etymonline.com/word/activity): Old French/Medieval Latin borrowing history.
- Etymonline, [activate](https://www.etymonline.com/word/activate): English `active + -ate` formation.
- Etymonline, [activation](https://www.etymonline.com/word/activation): noun of action from `activate`.
- An Etymological Dictionary of Modern English, [act entry](https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf): historical distinctions among `act`, `action`, `active`, `activity`, and `actor`.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report preserves historical borrowing versus modern English derivation and flags the active `action` gloss for a future sense-coverage check.
