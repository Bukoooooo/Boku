# Fixie–MorphoSeg cross-source audit

**Date:** 2026-12-14  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Workflow:** [Run 49216074065](https://github.com/Bukoooooo/Boku/actions/runs/49216074065)  
**Artifact:** `boku-morphoseg-integration-audit`, ID `16718417662`

## Source identity and lineage

The public Fixie v1.0 segmentation CSV is pinned to Hugging Face revision `fd619a80317b66db947ca4a2b86b62dcb657c1ea`. Its 8,740 rows and SHA-256 `b2f0f6213cd735e0472e6fb97d6bd9c89cd3d6a56ba6ab407437775a0fbdf29f` match the file hash recorded for the user's uploaded Fixie source. The comparison workflow verified the exact hash and row count before parsing.

Fixie says its segmentations come from MorphyNet, which was extracted from English Wiktionary. MorphoSeg is also Wiktionary-derived. These datasets therefore have correlated source lineage. Agreement is useful for locating consistent analyses, but it is **not independent corroboration**.

Both datasets are CC BY-SA 3.0. Attribution and upstream lineage remain attached to their respective source records.

## Overall word overlap

| Measure | Result |
|---|---:|
| Fixie segmentation rows | 8,740 |
| Fixie unique forms | 8,740 |
| Unique word forms shared with MorphoSeg | 7,566 |
| Fixie forms without a MorphoSeg match | 1,174 |
| MorphoSeg source rows for overlapping words | 7,589 |
| Word-form overlap | 86.57% |

## Segmentation and role comparison

The audit compared:
1. Fixie's `morphemes` sequence against MorphoSeg's `original_segments` sequence.
2. Fixie's `structure` labels against MorphoSeg's `segment_pos` segment-role labels.

| Comparison result | Rows |
|---|---:|
| Underlying sequence and roles both agree | 5,832 |
| Roles agree, underlying sequence differs | 796 |
| Underlying sequence agrees, roles differ or are unknown | 36 |
| Neither sequence nor roles agree | 900 |
| Incomplete MorphoSeg alignment | 2 |
| No MorphoSeg word match | 1,174 |

These are comparison buckets, not correctness judgments. Examples show several distinct causes:

- **Allomorphy / spelling alternation:** `abilities` has Fixie `able + -ity + -s`, while MorphoSeg has `able + -ity + -ies`; roles agree. Other examples include `-ed` versus `-d`, and `-sion` versus `-ion`.
- **Different segmentation depth:** Fixie analyses `action` as `act + -ion`; MorphoSeg has `act_ion` as one base unit.
- **Different lexical/etymological analyses:** Fixie treats `impossible` as `in- + possible`, while MorphoSeg records it as one base. `information` is `inform + -ation` in Fixie but `in- + form + -ation` in MorphoSeg.
- **Boundary and encoding differences:** `employment` has `employ + -ment` in Fixie and `employe + -ment` in MorphoSeg.

Do not automatically prefer one dataset. Preserve both analyses and route the differences for review.

## Boku-specific results

| Measure | Result |
|---|---:|
| Fixie forms in Boku vocabulary | 2,840 |
| Boku forms present in all three sources | 2,412 |
| Underlying sequence agreement | 1,849 |
| Role sequence agreement | 2,053 |
| Both underlying and role agreement | 1,834 |
| Boku three-source review queue | 578 |

Among the 2,412 words present in all three sources, 1,834 (76.04%) have both underlying-sequence and role agreement. The remaining 578 are retained in `fixie_morphoseg_boku_review_queue.jsonl.gz`.

## Curated-family review

Of the 188 active curated-family forms, 107 occur in Fixie. For those 107:

- 73 agree with MorphoSeg on both underlying sequence and roles.
- 34 enter the conflict queue:
  - 10 have no MorphoSeg word match;
  - 8 have matching roles but different underlying segments;
  - 16 disagree on both.

The 34 word/base/status records are preserved in `data/research/fixie_morphoseg_curated_family_conflicts_2026-12-14.json`. A provisional cause-based triage is stored in `data/research/fixie_morphoseg_curated_family_conflict_triage_2026-12-14.json`. Examples include `action`, `activation`, `dependent`, `different`, `impossible`, `information`, `responsibility`, `training`, and `usage`. The 10 coverage gaps include `differentiation`, `differently`, `explanation`, `independence`, `independent`, `independently`, `separated`, `separates`, `separating`, and `variable`.

## Provisional triage of the 34 curated-family conflicts

The 34 conflicts have been separated into review routes, without deciding which dataset is correct:

| Provisional route | Forms |
|---|---:|
| MorphoSeg coverage gap | 10 |
| Orthographic / allomorphic form difference | 8 |
| Base-versus-affix boundary difference | 8 |
| Prefix/root reanalysis | 4 |
| Boundary encoding / atomic base | 2 |
| Suffix decomposition difference | 1 |
| Prefix-versus-atomic-base difference | 1 |

The labels are routing aids only. The allomorph cases may reflect different conventions for surface versus underlying forms; the base-boundary cases may reflect different segmentation depth; the prefix/root cases may reflect historical versus synchronic analyses. All 34 remain `needs_review`.

## Interpretation and next steps

- The 796 role-agreement / underlying-difference cases are often allomorph or spelling-form differences; review the underlying forms before deciding whether they are true conflicts.
- The 900 neither-agree cases include different segmentation depth and competing synchronic/etymological analyses.
- The 36 underlying-agreement / role-difference cases need a closer look at missing or mismatched role labels.
- The 1,174 word-form gaps are coverage differences, not evidence of invalid words.
- Fixie and MorphoSeg share Wiktionary-derived lineage, so agreement must not be counted as two independent attestations.
- Next: review the 8 allomorph/spelling cases and 8 base-versus-affix cases against independent lexical evidence, then inspect the 4 prefix/root reanalyses and 2 boundary-encoding cases.
- After the curated-family set, review the remaining 578 Boku three-source records by cause. Keep all candidates unreviewed until source and linguistic evidence supports a decision.

**Decision boundary:** This audit does not approve any derivational edge, immediate-base relation, family membership, vocabulary addition, or production import.
