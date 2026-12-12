# Succeed curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The seven curated forms *succeed, success, successful, successfully, unsuccessful, unsuccessfully,* and *successor*, plus related forms *succession, successive, successively, successlessness,* and inflectional forms.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or main.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| succeed | verb | Borrowed through Old French *succeder* and directly from Latin *succedere* | The Latin verb is *sub-* + *cedere* (“go”). Preserve the historical borrowing and the two major English senses: follow/replace, and achieve a desired result. |
| success | noun | Borrowed from Latin *successus*, noun use of the past participle of *succedere* | It is historically related to *succeed*, but the English noun is not simply a modern English suffixal derivative from the verb. Preserve the Latin nominal/participial formation. |
| successful | adjective | *success* + *-ful* | Etymonline explicitly gives this English formation. |
| successfully | adverb | *successful* + *-ly* | Adverb formed from the adjective, not directly from the noun *success*. |
| unsuccessful | adjective | *un-* + *successful* | Etymonline explicitly gives this negative-prefix formation. |
| unsuccessfully | adverb | *unsuccessful* + *-ly* | Adverb formed from the negative adjective. Keep the intermediate adjective node. |
| successor | noun | Borrowed from Anglo-French / Old French *successor*, from Latin *successor* | Historically an agent noun from the past-participle stem of *succedere*. It is not a transparent modern English *success + -or* formation. |
| succession | noun | Borrowed from Old French *succession* and Latin *successio*, an action noun from *successus* | Related historically to *succeed* through Latin. Keep as a distinct borrowed noun, not as a direct English suffixal derivative of *success*. |
| successive | adjective | Borrowed from Old French *successif* / Medieval Latin *successivus* | Historically based on the stem of Latin *succedere*. Do not assume a modern English *success + -ive* formation. |
| successively | adverb | *successive* + *-ly* | Immediate base is the adjective *successive*. |
| successlessness | noun | *success* + *-less* + *-ness* | A transparent layered English formation; it is a useful example of sequential suffix attachment, but not in the curated set. |
| succeeded | verb inflection | *succeed* + inflectional *-ed* | Past tense / past participle, not a separate derivational lexeme by default. |
| succeeding | verb inflection; adjective by use | *succeed* + inflectional *-ing* | Preserve the verb-form and adjective uses; do not conflate with the separate adjective *successive*. |

## Source evidence

1. **Succeed:** Etymonline traces the verb to Old French *succeder* and Latin *succedere*, from *sub-* + *cedere*. It records the earlier sense “come next after / take the place of” and the later English sense of achieving a favorable result.  
   Source: [Etymonline: succeed](https://www.etymonline.com/word/succeed).

2. **Success:** Etymonline traces the noun to Latin *successus*, a noun use of the past participle of *succedere*. The English noun initially meant a result or outcome, whether good or bad; the strongly positive sense developed later.  
   Source: [Etymonline: success](https://www.etymonline.com/word/success).

3. **Successful and unsuccessful:** Etymonline explicitly analyzes *successful* as *success + -ful* and *unsuccessful* as *un- + successful*. It also records *successfully* and *unsuccessfully* as related forms.  
   Source: [Etymonline: successful](https://www.etymonline.com/word/successful).

4. **Successor:** Etymonline traces the noun through Anglo-French and Old French to Latin *successor*, an agent noun from the past-participle stem of *succedere*.  
   Source: [Etymonline: successor](https://www.etymonline.com/word/successor).

5. **Succession and successive:** Etymonline traces *succession* to Old French and Latin *successio*, and *successive* to Old French / Medieval Latin *successivus*. These are historically related to *succeed* but are borrowed formations, not necessarily direct modern English derivations.  
   Sources: [Etymonline: succession](https://www.etymonline.com/word/succession), [Etymonline: successive](https://www.etymonline.com/word/successive).

6. **Successlessness:** Etymonline explicitly analyzes the noun as *success + -less + -ness*, illustrating a layered suffix sequence.  
   Source: [Etymonline: successlessness](https://www.etymonline.com/word/successlessness).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| succeed | Present | verb |
| success | Present | noun |
| successful | Present | adjective |
| successfully | Present | adverb |
| unsuccessful | Present | adjective |
| unsuccessfully | Absent | None |
| successor | Present | noun |
| succession | Not checked in this targeted reconciliation | Not checked |
| successive | Absent | None |
| successively | Absent | None |
| successlessness | Absent | None |
| succeeded | Absent | None |
| succeeding | Present | adjective, verb |

Five of the seven curated spellings are active (*succeed, success, successful, successfully,* and *unsuccessful*); *unsuccessfully* is absent, while *successor* is active. Related forms are reported separately. Absence is a coverage observation, not an import recommendation.

## Derivation graph and WordCard safeguards

- Preserve the historical relation between *succeed* and *success* through Latin *succedere / successus*; do not misrepresent *success* as a newly formed English suffixal derivative.
- Keep *successful* directly based on *success*, and *successfully* based on *successful*.
- Keep *unsuccessful* based on *successful*, and *unsuccessfully* based on *unsuccessful*.
- Preserve *successor*, *succession*, and *successive* as historically related borrowed formations with their own etymological paths.
- Keep *successively* under *successive*.
- Keep *succeeded* and *succeeding* as inflectional forms of *succeed*, with adjective use recorded separately where appropriate. Do not conflate *succeeding* with *successive*.
- Active POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
