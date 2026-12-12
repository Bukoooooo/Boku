# Stand / understand / withstand lexical and POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** 44 unique spellings and compounds checked against the branch snapshot of `vocabulary.json` (10,865 rows) and `word-metadata.json` (11,423 keys).  
**Boundary:** Research only. No vocabulary, metadata, family graph, approvals, or `main` changes.

## Dataset reconciliation

- **10/44** checked spellings are active vocabulary rows, and all ten have POS metadata.
- **34/44** are absent from active vocabulary.
- One absent form, **withstand**, has a metadata-only POS record (`verb`). It must not be treated as an active WordCard.
- No candidate is being approved for import or graph membership by this audit.

| Active spelling | POS metadata | Notes |
|---|---|---|
| stand | noun, verb | Seed lexeme |
| standing | adjective, noun, verb | Inflectional participle and established noun/adjective |
| understand | verb | Historical compound; its semantic development is opaque |
| understanding | adjective, noun, verb | Verbal noun and participial adjective |
| understood | adjective, verb | Irregular past / participle; adjective use also recorded |
| misunderstood | adjective, verb | Past / participle of misunderstand; adjective use |
| outstanding | adjective | Lexicalized adjective, historically related to outstand |
| standard | adjective, noun | Treat as a separate borrowing with disputed Germanic connection |
| standardized | adjective, verb | Participial adjective / verb form of standardize |
| stance | noun | Borrowed through French/Italian from Latin *stans*, ultimately cognate with stand |

## Absent spellings

The following 34 checked spellings have no active vocabulary row: `stands`, `stood`, `stander`, `standee`, `standstill`, `standpoint`, `standby`, `stand-in`, `standalone`, `stand-alone`, `understands`, `understandable`, `understandably`, `understander`, `misunderstand`, `misunderstands`, `misunderstanding`, `misunderstandable`, `misunderstandably`, `withstand`, `withstands`, `withstanding`, `withstood`, `outstand`, `standardize`, `standardizing`, `standardization`, `standardly`, `substandard`, `nonstandard`, `standard-bearer`, `standardness`, `stanchion`, and `stand-up`.

**Metadata-only exception:** `withstand` has `["verb"]` in metadata but is absent from the active vocabulary array. This discrepancy should be resolved only through the normal data review process, not by this audit.

## Morphological and historical findings

### 1. stand and its inflectional forms

The verb is inherited from Old English `standan`, a strong verb whose historical past form is `stod` and participle `standen`; modern English uses **stood** for both past tense and past participle. The participle `standing` is also used as a noun and adjective. These are inflectional forms or established POS uses, not separate derivational family members. The noun `stand` is historically related to the verb and can be represented as a lexical noun use, but should not be confused with productive suffixation. [Stand etymology](https://www.etymonline.com/word/stand)

### 2. understand and misunderstand

`understand` is attested in Old English as `understandan`. Its first element is historically `under-`, but the meaning of the compound is not transparently compositional in modern English. One proposal interprets Old English `under` as “among/between,” yielding an image such as “stand in the midst”; scholarship has also emphasized that the precise semantic development remains uncertain. The report therefore supports a historically inherited compound relationship, not a confident modern semantic decomposition. [Etymonline: understand](https://www.etymonline.com/word/understand) [Oxford Etymologist discussion](https://blog.oup.com/2022/02/the-incomprehensible-word-understand/) [World Wide Words discussion](https://www.worldwidewords.org/indexes/qa-und1.html)

`understood` is the irregular past and participle of `understand`; its spelling should not be treated as a separate suffixal derivative. `understanding` is the verbal noun and participial adjective. `understandable` and `understandably`, when considered in a future candidate review, should be analyzed through the adjective `understandable` and adverb suffixation respectively, rather than attached directly to `stand`.

`misunderstand` is a prefixal derivative of `understand`; `misunderstood` is its irregular participle/past form, and `misunderstanding` is its `-ing` noun/participle. The active dataset contains `misunderstood` but not the base `misunderstand` or its `-ing` form. Do not infer that the absent forms should automatically be imported.

### 3. withstand

`withstand` is an Old English compound, `wiðstandan`, with `wið` meaning “against” plus `standan`. Its irregular forms are `withstood` and `withstanding`. The base is metadata-only in this snapshot, while all three checked forms are absent from active vocabulary. [Etymonline: withstand](https://www.etymonline.com/word/withstand)

### 4. outstand / outstanding

`outstanding` is active as an adjective. It is historically associated with the verb `outstand`, but modern adjective senses are lexicalized and should not be mechanically treated as a transparent productive participle. The absent base `outstand` and adjective `outstanding` may require separate POS and sense decisions if a graph edge is proposed. This audit does not add the missing base or infer an edge solely from the surface form.

### 5. standard, standardize, stance: important root-related false positives

`standard` is not safely treated as a straightforward modern derivative of `stand`. It entered English through Anglo-French/Old French `estandart`; one influential proposal connects it to a Frankish compound related to “stand” + “hard,” while another etymological account treats that connection as folk etymology and instead relates it to French `estendre` (“stretch out”). Keep the historical uncertainty visible and do not add a direct English `stand → standard` edge as settled fact. [Etymonline: standard](https://www.etymonline.com/word/standard)

`standardize`, `standardizing`, and `standardization` belong to the **standard** family (standard + `-ize`, then `-ation`), not to the productive `stand` family. `standardized` is active with adjective and verb POS metadata. [Etymonline: standardize / standardization](https://www.etymonline.com/word/standardize)

`stance` is a borrowing through French/Italian from Latin `stantia` / `stans`, the present participle of Latin `stare` “stand.” It is historically cognate with `stand`, but its English lexical history is borrowing, not a modern English suffixal derivation from `stand`. Keep it in a cognate/etymological relation layer if the graph supports that relation type, not as a normal derivational child. [Etymonline: stance](https://www.etymonline.com/word/stance) [Collins: stance](https://www.collinsdictionary.com/us/dictionary/english/stance)

## Review conclusions

1. Preserve the distinction between **inflection** (`stood`, `standing`, `understood`, `withstood`) and **derivation** (`misunderstand`, `understandable`, `standardize`).
2. Preserve historical compound relations for `understand` and `withstand`, but record that the semantic contribution of `under-` in `understand` is disputed/opaque.
3. Do not treat `standard` as an established direct derivative of modern English `stand`; the borrowing history and competing etymologies matter.
4. Treat `stance` as a borrowing ultimately cognate with `stand`, not a modern English derivational form.
5. The metadata-only `withstand` record is a data-integrity flag for later review, not permission to activate it.
6. All candidate inclusion and graph decisions remain pending human adjudication.

## Sources

- https://www.etymonline.com/word/stand
- https://www.etymonline.com/word/understand
- https://blog.oup.com/2022/02/the-incomprehensible-word-understand/
- https://www.worldwidewords.org/indexes/qa-und1.html
- https://www.etymonline.com/word/withstand
- https://www.etymonline.com/word/standard
- https://www.etymonline.com/word/stance
- https://www.collinsdictionary.com/us/dictionary/english/stance
- https://www.etymonline.com/word/standardize
