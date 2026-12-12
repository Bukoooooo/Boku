# Know family: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The curated *know* family, its inflectional forms, and closely related derivatives.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Curated family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| know | verb | Inherited from Old English *cnāwan*, from Proto-Germanic and ultimately PIE *ǵneh₃- / *gno- “know” | Native Germanic verb. Keep the historical root as etymological evidence, not as a claim that every related modern word is directly derived from *know*. |
| known | adjective; verb participle | Past participle of *know* | Primarily an inflectional form in the verb paradigm. Its adjective use is lexicalized in senses such as “recognized” or “familiar”; do not merge adjective and verb records without POS-sensitive evidence. |
| knowledge | noun | Historically connected to *know*, but the noun's second element is obscure | Early Middle English *cnawlece*. Its first element is from *know*; the second is uncertain, possibly Scandinavian and comparable with *-lock*. Do not parse it as a transparent modern English *know + -ledge* suffixation. |
| knowledgeable | adjective | Modern sense: *knowledge* + *-able* | Etymonline distinguishes an earlier obsolete “capable of being known” sense, associated with Middle English verbal *knowledge*, from the modern “having/displaying knowledge” sense, probably a new formation from the noun. Preserve this sense-sensitive history. |
| unknowingly | adverb | *un-* + *knowing* + *-ly* is a useful layered analysis, but the lexicalized history is recorded as related to *unknowing* | Etymonline records *unknowing* from *un-* + the present participle of *know* and lists *unknowingly* as a related form. Avoid asserting an unsupported direct *know + un- + -ly* edge. |

## 2. Related forms and boundary decisions

| Form | POS / status | Treatment |
|---|---|---|
| knowing | adjective, noun, and verb form | Present participle / gerund of *know*; its adjective and noun uses may be lexicalized. Keep inflectional and lexical POS evidence distinct. |
| knowingly | adverb | Historically from *knowing + -ly*. Related, but not part of the current curated list. |
| knowable | adjective | *know + -able*, explicitly attested as a direct English formation. |
| unknowable | adjective | *un- + knowable*, not a direct prefix attachment to *know*. |
| unknown | adjective / noun | *un- +* past participle *known*; layered on the participial form. |
| knowledgeably | adverb | Potentially *knowledgeable + -ly*; not found in the checked Boku active vocabulary or metadata. |
| knowledgeability | noun | Potentially *knowledgeable + -ity*; not found in the checked Boku active vocabulary or metadata. |

## 3. Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked by exact spelling.

| Lemma | Curated | Active vocabulary | Boku POS metadata |
|---|---:|---|---|
| know | Yes | Present | noun, verb |
| known | Yes | Present | adjective, verb |
| knowledge | Yes | Absent | noun (metadata-only) |
| knowledgeable | Yes | Absent | adjective (metadata-only) |
| unknowingly | Yes | Absent | None |
| knowing | Related | Present | adjective, noun, verb |
| knowingly | Related | Absent | None |
| knowable | Related | Absent | None |
| unknowable | Related | Absent | None |
| unknown | Related | Absent | None |
| knowledgeably | Related | Absent | None |
| knowledgeability | Related | Absent | None |

Only two of the five curated spellings are active vocabulary rows: *know* and *known*. *Known* is an inflectional/participle form and should not be counted as an independent derivational family member without a separate lexicalized sense decision. *Knowledge* and *knowledgeable* already have POS metadata, but neither has an active vocabulary row. These are coverage observations only, not import or approval recommendations.

## 4. Source evidence

1. **Know:** Etymonline traces *know* to Old English *cnāwan*, Proto-Germanic, and PIE *gno-* (“know”). [Etymonline: know](https://www.etymonline.com/word/know)
2. **Knowledge:** Etymonline dates *knowledge* to early Middle English *cnawlece*, identifies its first element with *know*, and describes the second element as obscure, possibly Scandinavian. [Etymonline: knowledge](https://www.etymonline.com/word/knowledge)
3. **Knowledgeable:** Etymonline distinguishes the earlier obsolete sense from the modern sense, which it describes as probably a new formation. [Etymonline: knowledgeable](https://www.etymonline.com/word/knowledgeable)
4. **Knowing / unknowingly:** Etymonline describes *knowing* as the present-participle adjective from *know* and records *unknowing* as *un-* plus the present participle, with *unknowingly* as a related form. [Etymonline: knowing](https://www.etymonline.com/word/knowing), [Etymonline: unknowing](https://www.etymonline.com/word/unknowing)
5. **Knowable / unknowable:** Etymonline explicitly gives *knowable = know + -able* and *unknowable = un- + knowable*. [Etymonline: knowable](https://www.etymonline.com/word/knowable), [Etymonline: unknowable](https://www.etymonline.com/word/unknowable)

## 5. Research decisions

- Preserve the inherited *know* verb and the uncertain historical structure of *knowledge* separately.
- Treat *known* as a participle/inflection first; adjective use requires its own lexical sense and POS treatment.
- For modern *knowledgeable*, use *knowledge + -able* as the working immediate-base analysis, while retaining the earlier historical sense separately.
- Model *unknowable* through *knowable*, not directly from *know*.
- Keep *unknowingly* related to the *unknowing* formation; do not infer its exact intermediate edge solely from surface spelling.
- Do not add missing vocabulary, metadata, or family edges as part of this audit.
