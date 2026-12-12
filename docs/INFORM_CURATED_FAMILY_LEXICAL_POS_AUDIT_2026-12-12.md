# Inform curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** The six curated forms *inform, information, informative, informed, uninformed,* and *misinformation*, plus related lexical forms used to distinguish derivation, inflection, and borrowing.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or `main`.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| inform | verb | Borrowed through Middle English and Old French from Latin *informare*, “shape, form, train, instruct” | Historical borrowing, not a newly coined English *in- + form* derivative. The Latin source itself is historically built from *in-* “into” + *formare*. Keep the English borrowing history distinct from a modern English prefix edge. |
| information | noun | Historically from Old French *informacion*, from Latin *informatio*, a noun of action from *informare* | A related deverbal noun in the historical Latin/French formation. A transparent modern relation to *inform* is useful for a family view, but preserve the borrowed formation and do not imply that the English noun was newly formed by adding *-ation* to the modern English verb. |
| informative | adjective | Historically from Medieval Latin *informativus*, based on *informatus* / *informare* | Related to *inform* through learned Latin formation. Do not silently normalize it to a direct modern English *inform + -ative* edge without retaining the historical layer. |
| informed | adjective; also verb participle | *inform* + inflectional *-ed*; adjective use lexicalized from the past participle | POS and use are sense/context dependent. Preserve both adjective and verb-form uses; do not treat the participle as an independent derivational suffix family member by default. |
| uninformed | adjective | *un-* + *informed* | Etymonline records the adjective from *un-* + *informed*. This is a layered formation through the participial/adjectival node, not simply *un-* + *inform* + an unexplained ending. |
| misinformation | noun | *mis-* + *information* | Etymonline explicitly records *mis-* + *information*. Keep the noun attached to *information*, not directly to *inform*. |
| misinform | verb | *mis-* + *inform* | A transparent prefixed verb; distinguish it from the noun *misinformation*. |
| misinformed | adjective; verb participle | *misinform* + inflectional *-ed* | Preserve participial and adjectival uses; it is not a separate suffixal derivation from *information*. |
| informant | noun | Borrowed/learned formation from Latin present participle *informantem* | Agent/person noun historically based on Latin *informare*. Avoid assuming a simple productive English *inform + -ant* edge without a historical relation label. |
| informational | adjective | *information* + *-al* | A later adjective based on the noun *information*; distinguish it from *informative*. |
| informing | verb participle; gerund/noun use possible by context | *inform* + inflectional *-ing* | Treat verbal inflection separately from lexicalized gerund uses. |
| informatively | adverb | *informative* + *-ly* | Layered adjective-to-adverb formation, not a direct adverb from *inform*. |

## Source evidence

1. **Inform:** Oxford Learner's Dictionaries identifies *inform* as a verb and gives its Middle English / Old French / Latin history, with Latin *informare* traced to *in-* “into” + *forma*. Etymonline independently records the early 14th-century borrowing and the historical meaning “train or instruct.”  
   Sources: [Oxford Learner's Dictionaries: inform](https://www.oxfordlearnersdictionaries.com/us/definition/english/inform), [Etymonline: inform](https://www.etymonline.com/word/inform).

2. **Information:** Etymonline traces the noun to Old French *informacion* and Latin *informatio*, a noun of action from the past-participle stem of *informare*. This supports a historically related noun while cautioning against flattening the history into a newly coined English suffixal edge.  
   Source: [Etymonline: information](https://www.etymonline.com/word/information).

3. **Informative:** Etymonline traces the adjective to Medieval Latin *informativus*, from Latin *informatus*, past participle of *informare*. The same entry notes an earlier Middle English form with a related “formative/shaping” meaning.  
   Source: [Etymonline: informative](https://www.etymonline.com/word/informative).

4. **Informed and uninformed:** Etymonline dates *informed* as an adjective from the past participle of *inform* and records *uninformed* as *un-* + *informed*. Oxford Learner's Dictionaries lists *informed* among the verb forms of *inform*.  
   Sources: [Etymonline: informed](https://www.etymonline.com/word/informed), [Oxford Learner's Dictionaries: inform](https://www.oxfordlearnersdictionaries.com/us/definition/english/inform).

5. **Misinformation:** Etymonline explicitly analyzes the noun as *mis-* + *information* and gives its historical senses.  
   Source: [Etymonline: misinformation](https://www.etymonline.com/word/misinformation).

6. **Informant:** Etymonline derives the noun from the Latin present participle of *informare*. Treat this as a historically related agent noun, not automatically as a transparent modern English suffixation.  
   Source: [Etymonline: inform](https://www.etymonline.com/word/inform).

7. **Informational:** An Oxford-derived lexical entry lists *informational* as an adjective and *informationally* as an adverb among derivatives of *information*.  
   Source: [NETBible/Oxford-derived entry: information](https://classic.net.bible.org/lexicon.php/xml/xml/lexicon.php?word=information).

## Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| inform | Present | verb |
| information | Present | noun |
| informative | Absent | None |
| informed | Present | adjective, verb |
| uninformed | Absent | None |
| misinformation | Absent | None |
| informant | Present | noun |
| informational | Absent | None |
| informatively | Absent | None |
| misinform | Absent | None |
| misinformed | Absent | None |
| informing | Absent | None |

The curated forms *inform, information, informed, uninformed,* and *misinformation* therefore have three active entries (*inform, information,* and *informed*) and two absent entries (*uninformed* and *misinformation*). The additional related forms are reported separately. Absence is a coverage observation, not an import recommendation.

## Derivation graph and WordCard safeguards

- Preserve the historical borrowing path of *inform* from Old French / Latin; do not mislabel the English headword as a straightforward modern English *in-* + *form* construction.
- Keep *information* as the immediate base of *misinformation*.
- Keep *informed* as the immediate base of *uninformed* and preserve its adjective / participle POS distinction.
- Keep *informative* distinct from *informational*: the former has a learned Latin formation; the latter is based on *information*.
- Keep *informatively* downstream of *informative*.
- Treat *informing* and *misinformed* with their participial/inflectional uses separated from lexicalized adjective or noun uses.
- Active POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
