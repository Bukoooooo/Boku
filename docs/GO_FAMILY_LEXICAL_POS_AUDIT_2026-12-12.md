# GO Family Lexical and POS Audit (2026-12-12)

## Scope and exact dataset reconciliation

Audited 54 exact candidate spellings/expressions against the research-branch snapshots:
- `vocabulary.json`: 10,865 entries, blob `24748b12af356bd3e65ab2fd35c411a7eadcfecb`.
- `word-metadata.json`: 11,423 records, blob `1ece540d0e49e6449339f90f694cc4792bdd6038`.

Eight exact matches were found across the broad inventory. Four are core GO-family candidates and four are unrelated lexical controls.

| Active entry | POS metadata | Treatment |
|---|---|---|
| `going` | adjective, noun, verb | Inflectional participle plus lexicalized adjective/noun senses |
| `gone` | adjective, verb | Suppletive past participle of go; adjectival uses |
| `foregoing` | adjective, noun, verb | Inflection/participle of forego with lexicalized uses |
| `ongoing` | adjective | Lexicalized adjective from on + going |
| `goose` | noun, verb | Unrelated false-positive control |
| `goal` | noun | Unrelated false-positive control |
| `goad` | verb | Unrelated false-positive control |
| `govern` | verb | Unrelated false-positive control |

One metadata-only core candidate: `undergo` (verb). The remaining 45 candidates are absent from both active vocabulary and metadata. Thus, among the 50 core-family candidates, four are active, one is metadata-only, and 45 are absent. All four active core entries have POS metadata.

## Historical and morphological findings

1. **go is a defective, suppletive verb.** The infinitive/base `go` descends from Old English `gān`. Its Old English past tense was already supplied by another verb form (`ēode`); that form was later replaced by `went`, originally the past tense of `wend`. Modern `went` is therefore an inflectional member of the GO paradigm by grammatical function, but historically comes from a different lexical verb. Do not create a derivational edge `go → went`.
2. **gone** is the past participle of go and an adjectival form. Treat its verb paradigm and adjectival lexical uses distinctly.
3. **going** is the present participle/gerund of go and also an established noun/adjective. Preserve POS and sense distinctions rather than assuming one relation.
4. **forego** is historically Old English `foregān`, literally go before. Its forms include `foregoes`, `foregoing`, and `foregone`. Modern spelling and meaning can be confused with `forgo`; retain separate lemmas and senses.
5. **forgo** is a distinct historical `for- + go` formation meaning abstain from or leave undone. Its paradigm includes `forgoes`, `forgoing`, `forwent`, and `forgone`. Keep its past and participle separate from the forego paradigm despite identical forms in some cases.
6. **undergo** is a historical prefixed verb, Old English `undergān`, with its own suppletive paradigm: `undergoes`, `undergoing`, `underwent`, `undergone`. It is metadata-only in this snapshot, not active vocabulary.
7. **outgo** is a historical compound/prefixal verb; `outgoing` is its participial/adjectival and lexicalized noun branch. The adjective `ongoing` is a separate `on + going` formation, not simply a form of `outgo`.
8. **ago** is historically the past participle of an obsolete verb `ago/agon` (“go, proceed, pass away”), itself formed with `a- + go`. Modern `ago` is chiefly an adverb/adjective, not a productive inflection of modern go.
9. **goings-on** is a lexicalized plural expression from the verbal noun `goings`; compounds and multiword expressions such as `go-between`, `go-getter`, `go-ahead`, and `go-to` should remain compound/phrase entries rather than plain suffixal derivations.
10. **False-positive controls matter.** Exact spelling candidates beginning with the letters “go” include unrelated words such as `goose`, `goal`, `goad`, and `govern`. Prefix/substring matching alone cannot establish family membership.

## Candidate inventory

Core candidate spellings/expressions checked:
`go`, `goes`, `going`, `gone`, `went`, `goer`, `goers`, `goings`, `go-between`, `go-getter`, `go-around`, `go-ahead`, `forego`, `foregoes`, `foregoing`, `forewent`, `foregone`, `foregoer`, `forgo`, `forgoes`, `forgoing`, `forwent`, `forgone`, `forgoer`, `undergo`, `undergoes`, `undergoing`, `underwent`, `undergone`, `undergoer`, `outgo`, `outgoes`, `outgoing`, `outwent`, `outgone`, `outgoings`, `outgoer`, `ingoing`, `ingoings`, `ongoing`, `goings-on`, `ago`, `agon`, `agone`, `go-to`, `go-off`, `go-out`, `go-cart`, `go-kart`, `goody`, `goose`, `goal`, `goad`, `govern`.

## Review disposition

- Keep `went` in the GO inflectional paradigm, but record its historical source as `wend`, not as a derivation from `go`.
- Keep `forego` and `forgo` as distinct lemmas with distinct meanings and paradigms; handle `foregone/forgone` with sense-aware mapping.
- Treat `undergo` as metadata-only pending vocabulary policy and human review.
- Keep participles, gerunds, lexicalized adjectives/nouns, compounds, multiword expressions, and historical cognacy in separate relation classes.
- Do not approve any candidate automatically from spelling or prefix resemblance.

## Sources

- Etymonline, [go](https://www.etymonline.com/word/go)
- Etymonline, [went](https://www.etymonline.com/word/went)
- Etymonline, [forego](https://www.etymonline.com/word/forego)
- Etymonline, [forgo](https://www.etymonline.com/word/forgo)
- Etymonline, [ago](https://www.etymonline.com/word/ago)
- Etymonline, [going](https://www.etymonline.com/word/going)
- University of Texas Indo-European Lexicon, [PIE root *g̑hē-](https://lrc.la.utexas.edu/lex/master/0624)
- Noriko Unebe, “Wend in Early Middle English,” Tokyo Kasei Gakuin University Bulletin (2013): https://www.kasei-gakuin.ac.jp/tkgu_cms/wp-content/uploads/2022/04/53-8.pdf

## Safety boundary

Research-only. No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.
