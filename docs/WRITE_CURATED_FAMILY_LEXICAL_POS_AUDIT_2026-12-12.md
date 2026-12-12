# Write family: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The curated *write* family and closely related inflectional and derivational forms.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Curated family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| write | verb | Inherited from Old English *wrītan*, from Proto-Germanic *wrītaną*, originally “tear, scratch” | Native Germanic verb. Preserve historical origin without inventing an English prefix or suffix analysis. |
| writer | noun | Old English agent noun *writere* from *writan* | A genuine historical agent-noun formation. Do not assume the exact modern suffix boundary without recording its Old English history. |
| writing | noun; verb form | Old English verbal noun from *write* | The noun is lexicalized; the *-ing* verb form is inflectional. Preserve the noun/verb POS distinction. |
| written | adjective; verb participle | Past participle of *write* | Strong-verb inflection with a non-transparent modern spelling alternation. Adjectival uses can be lexicalized, but the participle itself is not a derivational suffix formation. |
| rewrite | verb | *re-* + *write* | Clear English prefix derivation, historically attested from the 1560s. The original sense was “reply in writing”; the modern “write again” sense developed later. |
| rewriting | verb form; noun by context | *rewrite* + inflectional *-ing* | Keep as an inflection of *rewrite* unless a separate lexicalized noun sense is explicitly recorded. |

## 2. Related forms and boundary decisions

| Form | POS / status | Treatment |
|---|---|---|
| rewrote | verb past tense | Irregular inflection of *rewrite*, not a new derivation. |
| writes | verb third-person singular | Inflection of *write*. |
| writable | adjective | Transparent *write + -able* formation; not found in the checked Boku active vocabulary or metadata. |
| rewriter | noun | *rewrite + -er* agent noun; not found in the checked Boku active vocabulary or metadata. |
| unwritten | adjective / participle | *un- +* past participle *written*; layered on the participial form. |
| overwrite | verb | *over- + write*, a separate prefix derivative. |
| underwrite | verb | *under- + write*, a separate prefix derivative with its own semantic history. |

## 3. Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked by exact spelling.

| Lemma | Curated | Active vocabulary | Boku POS metadata |
|---|---:|---|---|
| write | Yes | Present | verb |
| writer | Yes | Present | noun |
| writing | Yes | Present | noun, verb |
| written | Yes | Present | adjective, verb |
| rewrite | Yes | Absent | None |
| rewriting | Yes | Absent | None |
| rewrote | Related | Absent | None |
| writes | Related | Absent | None |
| writable | Related | Absent | None |
| rewriter | Related | Absent | None |
| unwritten | Related | Absent | None |
| overwrite | Related | Absent | None |
| underwrite | Related | Absent | None |

Four of the six curated forms are active vocabulary rows, and all four have POS metadata. The two missing curated forms, *rewrite* and *rewriting*, are valid research observations, not automatic import recommendations. The active forms *writing* and *written* contain both lexicalized and inflectional uses, so POS labels alone do not determine graph edges.

## 4. Source evidence

1. **Write:** Etymonline traces *write* to Old English *writan*, originally “score, outline, draw,” from Proto-Germanic *writan* with senses including “tear” and “scratch.” [Etymonline: write](https://www.etymonline.com/word/write)
2. **Writer:** Etymonline identifies Old English *writere* as an agent noun from *writan*. [Etymonline: writer](https://www.etymonline.com/word/writer)
3. **Writing:** Etymonline describes Old English *writing* as a verbal noun from *write*, with the noun sense “text” attested by about 1200. [Etymonline: writing](https://www.etymonline.com/word/writing)
4. **Written:** Etymonline identifies *written* as the past-participle adjective from *write*. [Etymonline: written](https://www.etymonline.com/word/written)
5. **Rewrite:** Etymonline explicitly gives *re-* + *write* and records the original “reply in writing” sense. [Etymonline: rewrite](https://www.etymonline.com/word/rewrite)

## 5. Research decisions

- Keep *writer* as a historical agent noun and *writing* as a lexicalized verbal noun, distinct from verb inflections.
- Treat *written*, *writes*, *rewrote*, and *rewriting* as inflectional forms unless independently lexicalized senses are documented.
- Model *rewrite* as a derivational prefix formation, then attach any inflectional forms to that lemma.
- Keep *overwrite* and *underwrite* as separate derivatives, not as members of the *rewrite* branch.
- Do not add missing vocabulary, metadata, or family edges as part of this audit.
