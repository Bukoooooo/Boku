# Candidate endpoint form overlap

**Inputs:** general normalization run [49042582108](https://github.com/Bukoooooo/Boku/actions/runs/49042582108) and Etymology-DB preview [49042466253](https://github.com/Bukoooooo/Boku/actions/runs/49042466253).  
**Hashing:** SHA-256 of normalized form. Only hashes and aggregate counts are retained.

## Combined coverage

| Metric | General | Etymology-DB | Overlap | Combined union |
|---|---:|---:|---:|---:|
| All forms | 144,163 | 155,998 | 89,172 | 210,989 |
| Single-token forms | 129,544 | 151,310 | 88,591 | 192,263 |
| Multiword forms | 14,619 | 4,688 | 581 | 18,726 |

Across the two previews, 54,991 hashes occur only in the general source set and 66,826 only in Etymology-DB. The combined union is **210,989 unique candidate endpoint forms**, not approved headwords.

## Etymology-DB form overlap with general source groups

| General source/kind | General forms | Etymology overlap | General-only |
|---|---:|---:|---:|
| MorphyNet derivation | 85,977 | 82,102 | 3,875 |
| UniMorph derivation | 85,977 | 82,102 | 3,875 |
| Linguabase family candidates | 71,493 | 21,393 | 50,100 |
| CatVar family candidates | 8,030 | 4,385 | 3,645 |
| UniMorph inflection | 11,220 | 745 | 10,475 |

MorphyNet and UniMorph derivation form sets are the same shared-lineage set, not independent coverage. The high Etymology/MorphyNet form overlap is a **form-level** comparison only; it does not establish that the underlying relation pairs or meanings are identical.

## Interpretation and limits

- All values are hashes of normalized forms. No candidate lexical forms are exported in this report.
- Etymology-DB includes English endpoints across its non-structural relation types. The general set includes derivation, inflection and broad-family candidates.
- The 210,989 union includes unreviewed, potentially multiword, historical, etymological and broad-family candidates. It is not a forecast of approved new dictionary entries.
- No source records were merged, no candidates approved, and no production vocabulary changed.

Reproducibility: run `research/datasets/compare_candidate_endpoint_hashes.py` with the two candidate hash JSON files downloaded from the linked workflow artifacts.
