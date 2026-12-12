# Predict curated-family lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The six curated forms *predict, prediction, predictable, predictably, unpredictable,* and *unpredictably*, plus related forms used to test immediate-base chains.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, curated membership, graph edges, approvals, or main.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| predict | verb | Historically a back-formation from *prediction*, or alternatively from Latin *praedicatus* / *praedicere* | Etymonline explicitly preserves both possible origins. Do not present the verb as an unquestionable direct ancestor of the earlier noun *prediction*. |
| prediction | noun | Borrowed from French *prédiction* and Medieval Latin *predictio*, a noun of action from *praedicere* | Historically earlier than the English verb *predict*. Keep the borrowing chronology visible; a modern semantic family does not prove English *predict → prediction* as the historical formation. |
| predictable | adjective | *predict* + *-able* | Etymonline explicitly gives this formation and dates it after *predict*. |
| predictably | adverb | *predictable* + *-ly* | Etymonline records *predictably* as a derivative/related form of *predictable*. The immediate base is the adjective. |
| unpredictable | adjective | *un-* + *predictable* | Etymonline explicitly gives this layered formation. |
| unpredictably | adverb | *unpredictable* + *-ly* | Adverbial counterpart built from the adjective; keep the intermediate adjective rather than attaching it directly to *predict*. |
| predictability | noun | *predictable* + *-ity* | Etymonline explicitly records this suffixal formation. |
| unpredictability | noun | *unpredictable* + *-ity* | Layered negative adjective followed by the abstract-noun suffix; not a direct formation from *predict*. |
| predictive | adjective | Learned formation from Latin *praedictivus* | Historically related to Latin *praedicere*. Do not assume a simple modern English *predict + -ive* formation. |
| predictor | noun | Learned agent noun from Medieval Latin *praedictor* | Historically based on Latin *praedicere*; preserve the learned borrowing path rather than automatically labeling it a productive English *-or* edge. |
| predicted | verb participle; adjective use | *predict* + inflectional *-ed* | Keep inflection separate from derivation and preserve adjectival uses where attested. |
| predicting | verb participle; gerund/noun use | *predict* + inflectional *-ing* | Keep the verb form distinct from lexicalized gerund/noun uses. |

## Source evidence

1. **Predict and prediction:** Etymonline dates *prediction* to the 1560s, from French and Medieval Latin *predictio*, while the English verb *predict* is recorded from the 1620s and is described as a possible back-formation from *prediction* or as related to Latin *praedicatus* / *praedicere*. This chronology is central to the family graph.  
   Sources: [Etymonline: prediction](https://www.etymonline.com/word/prediction), [Etymonline: predict](https://www.etymonline.com/word/predict).

2. **Predictable and predictably:** Etymonline explicitly gives *predict + -able* for *predictable* and records *predictably* as its related adverb.  
   Source: [Etymonline: predictable](https://www.etymonline.com/word/predictable).

3. **Unpredictable:** Etymonline explicitly analyzes the adjective as *un-* + *predictable* and lists *unpredictably* among its related derivatives.  
   Source: [Etymonline: unpredictable](https://www.etymonline.com/word/unpredictable).

4. **Predictability:** Etymonline gives *predictable + -ity* and explains the abstract-noun suffix. This supports the adjective as the immediate base.  
   Source: [Etymonline: predictability](https://www.etymonline.com/word/predictability).

5. **Predictive and predictor:** Etymonline traces *predictive* to Late Latin *praedictivus* and *predictor* to Medieval Latin *praedictor*, both based on Latin *praedicere*. These are learned formations, not necessarily straightforward modern English suffixal derivatives.  
   Sources: [Etymonline: predictive](https://www.etymonline.com/word/predictive), [Etymonline: predict](https://www.etymonline.com/word/predict).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| predict | Present | verb |
| prediction | Present | noun |
| predictable | Present | adjective |
| predictably | Absent | None |
| unpredictable | Present | adjective |
| unpredictably | Absent | None |
| predictive | Absent | None |
| predictor | Absent | None |
| predictability | Absent | None |
| unpredictability | Absent | None |
| predicted | Absent | None |
| predicting | Absent | None |

Four of the six curated spellings are active (*predict, prediction, predictable,* and *unpredictable*); *predictably* and *unpredictably* are absent. The additional related forms are separately reconciled. Absence is a coverage observation, not an import recommendation.

## Derivation graph and WordCard safeguards

- Preserve the historical chronology: *prediction* predates the English verb *predict*, and Etymonline explicitly leaves the verb's origin as back-formation from *prediction* or a Latin-based alternative.
- Keep the chain *predictable* → *predictably* and *unpredictable* → *unpredictably*.
- Keep *un-* + *predictable* → *unpredictable*; do not attach *unpredictably* directly to *predict*.
- Keep *predictability* and *unpredictability* as adjective-based noun formations.
- Treat *predictive* and *predictor* as historically learned Latin formations unless stronger evidence supports a distinct modern English derivation.
- Treat *predicted* and *predicting* as inflectional forms, not independent derivational family edges.
- Active POS records establish lexical coverage only. No family relation or graph edge is approved by this report.
