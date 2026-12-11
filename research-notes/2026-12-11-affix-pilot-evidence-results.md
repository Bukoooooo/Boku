# High-priority affix pilot: OEWN evidence and candidate counts

## Interpretation rule

OEWN's `derivation` relation is symmetric. An exact lemma/POS pair match corroborates that two lexical items are derivationally related at the sense-pair level, but it does not establish base-to-derived direction. MorphyNet remains the source of candidate direction. Missing OEWN matches are not negative evidence. See [the OEWN symmetry audit](2026-12-11-oewn-derivation-symmetry-audit.md).

## MorphyNet / OEWN queue totals

- MorphyNet derivation edges: **129,521**.
- Exact OEWN lemma/POS-pair matches (legacy T1 key): **5,628**.
- Resolved pairs without an exact OEWN match (T2): **123,325**.
- Unresolved lemma/POS endpoints (T3): **568**.
- OEWN sense-relation records attached to exact-pair matches: **10,904**.
- Across the full MorphyNet graph, **11,834** edges are `lexically_supported_candidate` and **117,687** remain `review_required`.
- Within T1, **3,853** are `lexically_supported_candidate` and **1,775** remain `review_required`.

The 1,775 T1 review-required records have overlapping review reasons: 1,747 include endpoint POS evidence needing review, 130 include a possible inflectional/comparative suffix warning, and one includes an unsupported POS warning. Exact OEWN pair evidence is useful supplemental evidence, but does not erase the need to review sense fit or morphological process.

## Ten-affix pilot cross-check

T2 subcategories below describe stored OEWN row order, not derivational direction. The same pair may appear in more than one diagnostic category.

| Pilot affix | T1 exact pair matches | T1 supported / review-required | T2 records | T2 same-order POS variant | T2 reverse-order POS variant | T2 no pair match |
|---|---:|---:|---:|---:|---:|---:|
| `un-` | 0 | 0 / 0 | 5,419 | 0 | 0 | 5,419 |
| `re-` | 0 | 0 / 0 | 2,349 | 0 | 0 | 2,349 |
| `pre-` | 0 | 0 / 0 | 1,637 | 0 | 0 | 1,637 |
| `dis-` | 0 | 0 / 0 | 524 | 0 | 0 | 524 |
| `-ness` | 1,185 | 860 / 325 | 4,731 | 125 | 125 | 4,606 |
| `-ment` | 161 | 143 / 18 | 410 | 36 | 36 | 374 |
| `-able` | 73 | 48 / 25 | 2,365 | 50 | 50 | 2,315 |
| `-less` | 0 | 0 / 0 | 2,370 | 0 | 0 | 2,370 |
| `-ful` | 0 | 0 / 0 | 826 | 0 | 0 | 826 |
| `-tion` | 41 | 37 / 4 | 19 | 6 | 6 | 13 |

Additional suffix patterns found in the same audit:
- `-ation`: 276 T1 matches (262 supported, 14 review-required); 553 T2 records.
- `-ion`: 307 T1 matches (274 supported, 33 review-required); 247 T2 records.

The absence of OEWN matches for the four pilot prefixes and for `-less` / `-ful` does not count against those affixes. It means this OEWN relation is not providing pair corroboration for those particular candidate edges; use MorphyNet provenance, lexical evidence, affix analysis, and human review instead.

## Classified-affix preassessment

The separate classified-affix review queue provides a heuristic preassessment for the ten pilot affixes:

| Affix | Preliminary likely-valid derivations | Pending preassessment | Needs sense review |
|---|---:|---:|---:|
| `un-` | 430 | 130 | 0 |
| `re-` | 114 | 101 | 0 |
| `pre-` | 36 | 10 | 0 |
| `dis-` | 91 | 6 | 0 |
| `-ness` | 1,036 | 4 | 0 |
| `-ment` | 164 | 5 | 0 |
| `-able` | 185 | 19 | 0 |
| `-less` | 68 | 1 | 0 |
| `-ful` | 30 | 20 | 0 |
| `-tion` | 0 | 0 | 41 |

These are automated preassessment labels, **not human approvals**. Every classified-affix edge remains pending and production-unapproved.

## Boku expansion opportunity

Among exact OEWN pair matches, 2,591 MorphyNet edges connect a word already in Boku to a target absent from Boku. They represent **2,559 unique target words**. Of those targets, 1,369 have at least one lexically supported candidate edge, 1,191 have at least one review-required edge, and one target appears in both sets through different parent paths.

This is a high-value review queue for future vocabulary expansion, not an import list. Keep every relationship pending until endpoint validity, derivation, sense fit, provenance, and learner-facing utility pass the approval rubric. Human approvals and production approvals remain zero.
