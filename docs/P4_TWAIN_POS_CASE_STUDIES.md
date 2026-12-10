# P4 twain endpoint and POS case studies

**Status:** historical etymology and source-POS review only. Both proposals remain pending.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** workflow #887, artifact `16426052095`.

## Case studies

| Exact recorded proposal | MorphyNet row | Independent evidence | Relationship interpretation |
|---|---:|---|---|
| `twain#adjective → between#unknown` | 799 | Raw MorphyNet TSV: `twain → between (J → U; be; prefix)`. [Etymonline](https://www.etymonline.com/word/between) traces *between* to Old English *betweonum*, from `bi-` (“by”) + *tweonum*, dative plural of *tweon* (“two each”), related to Proto-Indo-European *dwo-* (“two”). [NETBible's Webster entry](https://classic.net.bible.org/lexicon.php?theme=wiki&word=between) gives the same `be-` + a form from Old English *twā* (“two”) analysis. | *Between* is historically built from a form related to “two,” but the immediate Old English constituent is *tweonum*, not the modern English adjective *twain*. Treat *twain* as a related historical form/root connection, not a direct modern source lemma. The target POS is unknown in run #887; historical and modern references identify it chiefly as a preposition and also an adverb. |
| `twain#adjective → atween#unknown` | 38805 | Raw MorphyNet TSV: `twain → atween (J → U; a; prefix)`. [Etymonline](https://www.etymonline.com/word/atween) traces *atween* to `a-` + *tween*, where *tween* is an abbreviation of *between*. The [Dictionary of the Scots Language](https://www.dsl.ac.uk/entry/snd/atween) records the historical form and its relationship to Old English *twēonum*, connected with Old English *twā* (“two”). [Collins](https://www.collinsdictionary.com/dictionary/english/atween) labels the target an archaic/Scots preposition. | The target's immediate model is *between*/*tween*, not the complete modern adjective *twain*. The deeper relationship to the “two” root is real, but the source POS is not the historical constituent POS and the target POS remains unknown in the artifact. Preserve the variant, dialect/obsolete labels, and intermediate *tween* pathway. |

## Findings

- Both targets are historical prepositions (and *between* also has adverbial uses), while the recorded source lemma is annotated as an adjective.
- Both words are historically connected with the “two” root, but neither is best represented as a direct modern adjective-to-preposition derivation from *twain*.
- The exact target POS values in run #887 remain unknown. External dictionary evidence must not overwrite the source annotations.
- The historical source-base audit records these as two of the five older P4 exact-source rows; three others (`even → anent`, `till → until`, and `two → betwixen`) now fall in P2 in run #887.

## Decision status

- Proposals researched: 2 / 2.
- Source rows modified: 0.
- POS values silently corrected: 0.
- Approvals: 0.
- Rejections: 0.
