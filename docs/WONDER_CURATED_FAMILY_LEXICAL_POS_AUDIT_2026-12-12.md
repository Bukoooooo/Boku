# Wonder curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The four curated forms *wonder, wonderful, wonderfully,* and *wonderment*, plus *wondrous, wondrously, wonderous,* and inflectional forms.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or main.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| wonder | noun; verb | Native English continuation from Old English *wundor* (noun) and *wundrian* (verb) | The noun and verb are historically related, but preserve their distinct POS and senses. The deeper origin of the Germanic word is unknown. |
| wonderful | adjective | Old English *wundor* + *-ful* | An Old English formation, not a modern English coinage. Keep the noun base and historical formation visible. |
| wonderfully | adverb | *wonderful* + *-ly* | Regular adjective-to-adverb formation. |
| wonderment | noun | *wonder* (verb) + *-ment* | Etymonline explicitly gives the verb as the immediate base. Do not attach it solely to the noun sense. |
| wondrous | adjective; historically also adverb | Historically Middle English *wonders* altered under influence of *-ous* words; probably also partly *wonder* + *-ous* | Etymonline presents a mixed/uncertain formation. Do not force one simple suffix rule. The spelling *wonderous* is an older/alternative form, not a separate family stage. |
| wondrously | adverb | *wondrous* + *-ly* | Regular adverb formation from the adjective. |
| wonderous | adjective variant | Variant spelling of *wondrous* | Treat as an orthographic variant, not an additional derivational node. |
| wondered | verb inflection | *wonder* + inflectional *-ed* | Past tense / past participle, not a separate derivational lexeme by default. |
| wondering | verb inflection; noun use possible by context | *wonder* + inflectional *-ing* | Keep verbal inflection distinct from the lexical noun *wonderment*. |

## Source evidence

1. **Wonder:** Etymonline traces the noun to Old English *wundor* and the verb to Old English *wundrian*, from the same source. It describes the deeper origin as unknown.  
   Source: [Etymonline: wonder](https://www.etymonline.com/word/wonder).

2. **Wonderful:** Etymonline records Old English *wunderfoll* and explicitly analyzes it as *wonder + -ful*. It lists *wonderfully* and *wonderfulness* as related forms.  
   Source: [Etymonline: wonderful](https://www.etymonline.com/word/wonderful).

3. **Wonderment:** Etymonline explicitly derives the noun from *wonder* (verb) + *-ment*, and distinguishes it from older *wondernesse* and verbal noun *wondering*.  
   Source: [Etymonline: wonderment](https://www.etymonline.com/word/wonderment).

4. **Wondrous:** Etymonline describes a mixed history: probably partly *wonder* + *-ous*, and partly an alteration of Middle English *wonders* under the influence of words such as *marvelous*. It records *wonderous* as an earlier spelling and *wondrously* as a related form.  
   Source: [Etymonline: wondrous](https://www.etymonline.com/word/wondrous).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| wonder | Present | adjective, noun, verb |
| wonderful | Absent | adjective (metadata-only) |
| wonderfully | Absent | None |
| wonderment | Absent | None |
| wondrous | Absent | None |
| wondrously | Absent | None |
| wonderous | Absent | None |
| wondered | Absent | None |
| wondering | Absent | None |
| wonderworker | Absent | None |
| wonderland | Absent | None |

Only *wonder* is an active dictionary entry among the four curated forms. *Wonderful* has an adjective POS metadata record but no active vocabulary row; it must not be counted as an active dictionary entry. The other curated forms *wonderfully* and *wonderment* are absent from both active vocabulary and POS metadata. All absent forms are coverage observations, not import recommendations.

## Derivation graph and WordCard safeguards

- Preserve *wonder* as both noun and verb, with sense-specific POS.
- Keep *wonderful* as the historical Old English *wonder + -ful* formation and *wonderfully* under *wonderful*.
- Keep *wonderment* attached to the verb sense of *wonder*.
- Keep *wondrous* separate from the *wonderful → wonderfully* branch because its formation history is mixed and partly uncertain.
- Treat *wonderous* as a spelling variant of *wondrous*, not a new derivational descendant.
- Keep *wondered* and *wondering* as inflectional forms, not independent derivational family entries.
- Active POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
