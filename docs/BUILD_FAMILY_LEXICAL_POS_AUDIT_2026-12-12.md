# Build-family lexical and POS audit (2026-12-12)

## Scope and method

This is a research-only reconciliation of a curated 39-spelling candidate set against the exact `vocabulary.json` and `word-metadata.json` snapshots on `research/word-family-expansion-2026-12-09`. Active status means an exact spelling row exists in `vocabulary.json`; metadata-only records are counted separately. No vocabulary, metadata, family membership, graph edge, approval, production data, or `main` changes were made.

## Dataset reconciliation

- Candidate spellings checked: **39 unique**.
- Active vocabulary rows: **6**.
- Active entries with POS metadata: **6 of 6**.
- Absent from active vocabulary: **33**.
- Metadata-only candidates: **0**.

### Active entries and POS

| Word | POS metadata |
|---|---|
| `build` | noun, verb |
| `builder` | noun |
| `building` | noun, verb |
| `built` | adjective, verb |
| `rebuild` | verb |
| `buildup` | noun |

### Absent from active vocabulary

`builders`, `buildings`, `builds`, `building's`, `rebuilds`, `rebuilt`, `rebuilding`, `rebuildable`, `rebuildability`, `unbuilt`, `overbuild`, `overbuilt`, `underbuild`, `misbuild`, `buildable`, `buildability`, `buildably`, `build-up`, `buildout`, `build-out`, `prebuild`, `prebuilt`, `postbuild`, `homebuilding`, `housebuilding`, `shipbuilding`, `bodybuilding`, `roadbuilding`, `builder's`, `buildership`, `builded`, `buildeth`, `buildest`.

No candidate had metadata without an active vocabulary row.

## Morphological and historical findings

1. **The core verb is historically opaque in modern spelling.** Middle English `bilden` continues Old English `byldan`, associated with `bold` meaning a dwelling/house. The deeper history connects to Germanic dwelling vocabulary. The modern spelling `build` is historically irregular and should not be reverse-engineered into a modern `bui- + -ld` structure.
2. **`builder` is a straightforward agent noun** formed from `build` with `-er`. Its active POS is noun.
3. **`building` has two related uses:** a verbal/gerund form and a noun meaning a structure or the process of construction. The noun meaning “structure” is historically attested from around 1300; the process sense follows later. It is not simply an inflectional form in every use.
4. **`built` is the irregular past tense and past participle** of `build`, and also a lexicalized adjective (“constructed”; later “physically well-developed”). The adjective POS in Boku is appropriate and should not be collapsed into the verb label.
5. **`rebuild` is a transparent prefixed verb** `re- + build`, meaning build again. Its inflections `rebuilt` and `rebuilding` should be associated with the verb lexeme rather than treated as separate derivational family members. Etymonline records `rebuilt` as a related form.
6. **`buildup` / `build-up` is a phrase-derived compound noun** based on the verbal phrase `build up`. Both closed and hyphenated spellings are attested orthographic forms, but the checked Boku dataset contains only the closed form. Keep phrase-derived/compound relations distinct from suffixal derivation.
7. **`builded` is archaic/poetic**, not the ordinary modern past form. The historical dictionary record documents both `built` and `builded`, with `built` prevailing in current English. Its absence from the active list is not a gap requiring automatic addition.
8. **Candidate compounds** such as `shipbuilding`, `bodybuilding`, `homebuilding`, and `housebuilding` should be reviewed as compounds or compound formations, not automatically treated as simple derivations from `build`. Their lexical status and POS require individual dictionary verification before inclusion.
9. **`buildable` and `buildability`** are plausible productive formations (`build + -able`; then `buildable + -ity`) but this audit has not independently verified their dictionary headword status, exact POS/sense inventory, or immediate-base evidence. Keep them as research candidates only.
10. Prefix candidates such as `overbuild`, `underbuild`, `prebuild`, `postbuild`, and `misbuild` are not approved solely because their structure is interpretable. Each needs direct lexical attestation and sense/POS review.

## Data and modeling recommendations

- Preserve `build` as noun + verb, `builder` as noun, `building` as noun + verb, `built` as adjective + verb, `rebuild` as verb, and `buildup` as noun.
- Keep `built` connected to `build` as an irregular inflection, while retaining its adjective sense/POS.
- Keep `rebuild` as a prefixed derivative of `build`; represent `rebuilt` and `rebuilding` as inflectional forms of `rebuild`.
- Represent `buildup` as phrase-derived/compound from `build up`, not as a suffixal derivative.
- Do not add absent forms, infer POS from spelling, or create graph edges from candidate plausibility alone.

## Sources

- Etymonline, build: https://www.etymonline.com/word/build
- Etymonline, builder: https://www.etymonline.com/word/builder
- Etymonline, building: https://www.etymonline.com/word/building
- Etymonline, built: https://www.etymonline.com/word/built
- Etymonline, rebuild: https://www.etymonline.com/word/rebuild
- Etymonline, build-up: https://www.etymonline.com/word/build-up
- World English Historical Dictionary, build: https://wehd.com/12/Build_v.html
- Merriam-Webster, build word history (search result copy of entry): https://www.merriam-webster.com/dictionary/build

## Review boundary

This report is a targeted lexical/POS and morphology audit, not an exhaustive dictionary survey. Absence from Boku does not prove a word is invalid; presence in an external source does not approve it for Boku. No production data, family edges, or approvals were changed.
