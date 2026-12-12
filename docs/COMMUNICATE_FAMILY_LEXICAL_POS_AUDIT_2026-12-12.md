# Communicate-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Targeted communicate-family forms reconciled against exact active Boku vocabulary and POS metadata, with source checks for historical formation and immediate bases.  
**Status:** Research-only. No words, POS metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot: `vocabulary.json` (10,865 entries) and `word-metadata.json` (11,423 records), fetched from this branch.

| Spelling | Active vocabulary | POS metadata | POS |
|---|---:|---:|---|
| communicate | yes | yes | verb |
| communication | yes | yes | noun |
| communicative | yes | yes | adjective |
| communicatively | no | no | — |
| communicator | no | no | — |
| communicant | no | no | — |
| communicable | no | no | — |
| communicability | no | no | — |
| communicated | no | no | — |
| communicating | no | no | — |
| miscommunicate | no | no | — |
| miscommunication | no | no | — |
| recommunicate | no | no | — |
| telecommunicate | no | no | — |
| telecommunication | no | no | — |
| telecommunicator | no | no | — |
| uncommunicative | no | no | — |
| uncommunicatively | no | no | — |
| communicational | no | no | — |
| communicationally | no | no | — |

Only three checked spellings are active, and all three have POS metadata. The seventeen absent forms have no metadata-only records in this snapshot. This is a coverage result, not an import recommendation.

## Source-led lexical and morphological findings

1. **communicate:** Entered English as an adapted borrowing of Latin *communicatus*, the past participle of *communicare*, “to share / make common.” Wiktionary's analysis includes the verb-forming *-ate* in the adaptation, while historical sources describe it as a borrowing. Do not model it as a straightforward English derivation from the modern noun *communication*. [Etymonline](https://www.etymonline.com/word/communicate) · [Wiktionary](https://en.wiktionary.org/wiki/communicate).
2. **communication:** Early 15th-century English, through Old French and directly from Latin *communicationem*, a noun of action from *communicare*. Its historical formation is borrowing, not automatically a modern English `communicate + -ion` edge. [Etymonline](https://www.etymonline.com/word/communication).
3. **communicative:** Entered through French *communicatif* from Medieval/Latin *communicativus*, based on the Latin participial stem. Its historical origin is learned borrowing, not a fresh modern English `communicate + -ive` formation. It is nevertheless a clear modern base for the English adverb *communicatively* and noun *communicativeness*. [Etymonline](https://www.etymonline.com/word/communicative) · [Collins](https://www.collinsdictionary.com/dictionary/english/communicative).
4. **communicatively:** Explicitly formed in English from *communicative + -ly*; adverb. This is a strong immediate-base candidate. [Wiktionary](https://en.wiktionary.org/wiki/communicatively) · [Cambridge](https://dictionary.cambridge.org/dictionary/english/communicatively).
5. **communicativeness:** Explicitly formed from *communicative + -ness*; noun. Keep this as a separate derivative from the adverb. [Wiktionary](https://en.wiktionary.org/wiki/communicativeness).
6. **communicator:** Historical evidence is not uniform in how it should be represented. Etymonline traces it to Late Latin *communicator*, an agent noun from *communicare*. A modern OED-based analysis reported by Etymologically instead treats the English word as *communicate + -or*, after the Late Latin form. Preserve both historical borrowing and possible English reanalysis as competing analyses; do not approve a single direct edge without the underlying OED entry and sense check. [Etymonline](https://www.etymonline.com/word/communicator) · [Etymologically](https://etymologically.com/en/communicator) · [Logeion](https://logeion.org/communicator).
7. **communicable / communicability:** *Communicable* entered through Old French and Late Latin *communicabilis* from *communicare*. *Communicability* is a related abstract noun, but this pass did not retrieve an exact source analysis for its immediate base. Do not assume either is a newly coined English suffixal derivative. [Etymonline](https://www.etymonline.com/word/communicable).
8. **communicant:** From Latin *communicantem*, the present participle of *communicare*, historically associated with taking communion. It is not an ordinary English agent noun from *communicate* and should not be conflated with *communicator*. [Etymonline](https://www.etymonline.com/word/communicate).
9. **telecommunication:** Recorded in 1932 from French *télécommunication*, built from *télé-* + *communication*. This is a French borrowing, not a modern English `tele- + communicate` verb derivative. [Etymonline](https://www.etymonline.com/word/telecommunication).
10. **telecommunicate:** Wiktionary explicitly analyzes this verb as English *tele-* + *communicate*. It is a defensible modern English prefixal candidate, though its technical/register status should be recorded. [Wiktionary](https://en.wiktionary.org/wiki/telecommunicate).
11. **telecommunicator:** No sufficiently direct dictionary or corpus evidence for this exact spelling and immediate base was established in this pass. Keep it pending rather than inferring it from *telecommunicate* or *telecommunication*.
12. **miscommunicate / miscommunication:** Plausible modern prefixal formations, but exact source entries and sense-level immediate-base confirmation were not retrieved in this pass. Keep both as candidates pending direct verification; do not promote them from spelling alone.
13. **uncommunicative / uncommunicatively:** Plausible layered forms (`un- + communicative`, then `-ly`), but direct source/POS confirmation was not retrieved here. Keep pending.
14. **communicated / communicating:** These are verb inflections / participles. If a participle has a lexicalized adjective or noun sense, represent that separately with POS and sense evidence; do not treat the verb forms as ordinary derivational children.

## Candidate relation map and status

| Target | Proposed immediate base | Relation type | Status |
|---|---|---|---|
| communication | Latin *communicāre* via Old French/Latin | historical borrowing | Do not assert English suffix edge |
| communicative | Latin *communicāt-* via French/Medieval Latin | historical borrowing | Do not assert English suffix edge |
| communicable | Latin *communicābilis* via French/Latin | historical borrowing | Do not assert English suffix edge |
| communicant | Latin present participle *communicantem* | historical borrowing | Distinct from communicator |
| communicator | Late Latin *communicator*; competing English *communicate + -or* analysis | borrowing / competing reanalysis | Pending adjudication |
| communicatively | communicative#adjective | English suffixation (-ly) | Strong candidate |
| communicativeness | communicative#adjective | English suffixation (-ness) | Strong candidate |
| telecommunication | French *télécommunication* | borrowing | Not English tele- + communicate |
| telecommunicate | communicate#verb | English prefixation (tele-) | Source-supported candidate |
| miscommunicate | communicate#verb | English prefixation (mis-) | Direct source check pending |
| miscommunication | communication#noun or miscommunicate#verb | English prefixation / nominal formation | Immediate base unresolved |
| uncommunicative | communicative#adjective | English prefixation (un-) | Direct source check pending |
| uncommunicatively | uncommunicative#adjective | English suffixation (-ly) | Direct source check pending |
| telecommunicator | telecommunicate#verb | possible agent noun | Exact lexical evidence pending |

## Review outcomes

- Keep the three active Boku rows (*communicate*, *communication*, *communicative*) distinct by POS.
- Preserve the French/Latin borrowing histories of *communication*, *communicative*, *communicable*, *communicator*, and *telecommunication*.
- The clearest English derivatives supported by direct source analysis are *communicatively* and *communicativeness* from *communicative*, plus *telecommunicate* from *tele-* + *communicate*.
- Keep *communicator*'s competing borrowing/reanalysis accounts visible until a human adjudicates source hierarchy and intended relation type.
- Do not infer *telecommunicator*, *miscommunicate*, *miscommunication*, or *uncommunicative* edges from spelling alone.
- No graph edge or family membership is approved for production. All 31 primary evidence-ledger human decisions remain pending.

## Sources

- [Etymonline: communicate](https://www.etymonline.com/word/communicate)
- [Etymonline: communication](https://www.etymonline.com/word/communication)
- [Etymonline: communicative](https://www.etymonline.com/word/communicative)
- [Etymonline: communicable](https://www.etymonline.com/word/communicable)
- [Etymonline: communicator](https://www.etymonline.com/word/communicator)
- [Etymonline: telecommunication](https://www.etymonline.com/word/telecommunication)
- [Wiktionary: communicatively](https://en.wiktionary.org/wiki/communicatively)
- [Wiktionary: communicativeness](https://en.wiktionary.org/wiki/communicativeness)
- [Wiktionary: telecommunicate](https://en.wiktionary.org/wiki/telecommunicate)
- [Cambridge: communicatively](https://dictionary.cambridge.org/dictionary/english/communicatively)
- [Collins: communicative](https://www.collinsdictionary.com/dictionary/english/communicative)
- [Etymologically: communicator](https://etymologically.com/en/communicator)
- [Logeion: Latin communicator](https://logeion.org/communicator)
