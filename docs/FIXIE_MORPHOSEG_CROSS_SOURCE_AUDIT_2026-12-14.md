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
| Substantive cross-source conflicts | 563 |
| Incomplete role metadata, not linguistic conflict | 15 |

Among the 2,412 words present in all three sources, 1,834 (76.04%) have both underlying-sequence and role agreement. The remaining 578 are retained in `fixie_morphoseg_boku_review_queue.jsonl.gz`. A follow-up metadata audit separates them into **563 non-metadata review cases** and **15 role-metadata gaps** (14 partial role-label records and one with no usable role labels).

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
| Segmentation-depth difference | 14 |
| Suffix-form / allomorph difference | 4 |
| Root-form / allomorph difference | 2 |
| Underscore encoding | 4 |

The labels are routing aids only. The suffix and root cases may reflect spelling/allomorph conventions; the depth cases may reflect different granularity; the underscore cases preserve source-specific tokens. All 34 remain `needs_review`.

A second evidence pass has assigned provisional dispositions to all 34 forms: 10 source-coverage gaps, 4 likely surface/allomorph conventions, 2 likely source-form anomalies (`employment`, `unemployment`), 4 unresolved underscore encodings, and 14 segmentation-depth, prefix-analysis, or inflection/nominalization cases. The per-word evidence and rationale are stored in `data/research/fixie_morphoseg_curated_family_review_dispositions_2026-12-14.json`. These dispositions do not approve edges.

## Independent lexical evidence for priority differences

External references help resolve several of the 8 role-agreement / underlying-form differences:

- **activated, educated, moved:** Cambridge's regular past-tense spelling rule says verbs ending in silent `-e` take written `-d`. This supports treating MorphoSeg's `-d` and Fixie's underlying `-ed` as orthographic representations of the same inflectional suffix, not as different family relations.
- **decision:** The NSW morphology sequence groups `-ion`, `-tion`, and `-sion` as related nominalizing suffix forms and gives `decide → decision`; the OCR spelling guide also lists `decide → decision` under `-sion`. The source difference is likely an allomorph/boundary convention.
- **employment, unemployment:** Etymonline and Wiktionary derive `employment` from `employ + -ment`. Etymonline lists `employe` separately as a noun from French `employé`. This supports Fixie's `employ` base and flags MorphoSeg's `employe` segment as a probable source-form anomaly.
- **strengthen, strengthening:** Etymonline derives `strengthen` from `strength + -en`. The MorphoSeg `strong_th` token remains an unresolved encoding or internal segmentation issue; do not treat it as a new base.

These references strengthen the triage but do not automatically approve any annotation. Source URLs and per-word notes are attached to the triage JSON.

## Additional independent evidence for boundary and reanalysis cases

The following external references refine, but do not automatically settle, the provisional classifications:

- **activation:** Etymonline traces `activation` to `activate` and `activate` to `active + -ate`. MorphoSeg's `act + -ive + -ate + -ion` and Fixie's `act + -ive + -ation` are compatible decomposition depths; the immediate English base is `activate`.
- **dependent / different:** the NSW morphology sequence explicitly uses `depend → dependent` and `differ → different` under the `-ent` suffix. This supports Fixie's suffix segmentation; MorphoSeg's whole-word Base label is a difference in segmentation depth.
- **impossible:** etymological sources support underlying `in- + possible`, with the prefix surfacing as `im-` before `p`. Fixie's underlying prefix notation and the surface spelling are compatible.
- **possibility:** Cambridge explicitly gives `possible + -ity → possibility`; MorphoSeg's whole-word Base label is not evidence against the suffix.
- **known:** British Council and U.S. government irregular-verb references list `know → knew → known`. This is an irregular inflection, not a productive derivational `-n` suffix.
- **training:** Etymonline identifies `training` as a verbal noun from `train`, supporting the relationship while leaving the inflection/nominalization type explicit.
- **usage:** Etymonline traces `usage` through Anglo-French/Old French to Latin `usus`. This confirms historical relation to `use`, but does not independently establish a productive modern English `use + -age` derivation. Keep the immediate-base edge unresolved.
- **variation:** Etymonline traces the word through Old French `variacion` and Latin `variationem` from `variare`. Fixie's `vary + -ation` is a plausible surface analysis, but the historical path alone does not prove that immediate English derivation.
- **varied:** `varied` is the past-tense/past-participle form of `vary`; the spelling change `y → i` before `-ed` is regular. Treat this as inflection, not derivation.
- **information / informed:** Etymonline traces `information` to Latin `informationem` from `informare`, and `inform` to `in- + formare`. Fixie's `inform + -ation` is the immediate English formation; MorphoSeg's `in- + form + -ation` reflects a deeper etymological decomposition. These levels may be compatible.
- **irresponsible / responsibility:** Etymonline and the OED support `ir- + responsible` and `responsible + -ity` as immediate English formations. MorphoSeg's `response + -ible` decomposition is a deeper analysis of `responsible`, not a reason to replace the immediate base.

Per-word source URLs and the evidence assessment are attached in the triage JSON. These findings refine the queue but do not auto-approve any family edge.

## Underscore-bearing source tokens

The two `act_ion` cases and the `strong_th` cases contain underscore-bearing MorphoSeg source tokens. The public dataset card describes ordered segment arrays and warns that affix notation can be inconsistent, but it does not define underscore semantics. Other viewer examples include `gen_ese_is` and `wag_le`. The audit now counts these tokens and preserves them literally in source assertions; it does not split on underscores or infer hidden morphemes.

## Role-metadata gap audit

The 15 underlying-sequence matches that could not receive a complete role comparison are metadata gaps, not proven linguistic disagreements: 14 MorphoSeg rows have some null `segment_pos` elements and one (`interface`) has no usable role labels. The full MorphoSeg source contains 5,560 null `segment_pos` elements across 4,554 rows; among Boku-matched MorphoSeg rows, 91 null elements occur across 78 rows. The 578-row Fixie/MorphoSeg Boku queue therefore contains 563 non-metadata review cases and 15 pure role-metadata gaps. Two additional records (`accused`, `democracy`) have partial role labels alongside a sequence/boundary difference, so they remain in the review queue rather than being counted as pure metadata gaps. The 563 non-metadata review cases split into 219 role-agreement/underlying-form differences and 344 cases where neither sequence nor roles agree. Automated cause routing further classifies the queue as 163 suffix-form/allomorph differences, 41 underscore-encoding cases, 12 root-form/allomorph differences, 9 mixed token differences, 1 hyphen-marker-only case, 308 segmentation-depth differences, 29 same-segment-count structural differences, and 15 role-metadata gaps.

The 163 suffix-form cases break down into 148 `-ed` versus `-d` past-tense spellings, 9 `-ion` versus `-sion` nominalizer forms, 3 plural `-s` versus `-ies` spellings, and 3 other cases (`consumption`, `factual`, `reflection`).

The 344 structural cases also break down cleanly: 7 underscore-encoding cases, 29 same-segment-count structural differences, and 308 segment-count differences. The 29 same-count cases have now been routed into 12 compound-versus-prefix boundary cases, 10 Greek combining-form/deeper-analysis cases, 3 -man compound-versus-suffix cases, 3 trans- prefix-versus-base role cases, and 1 partial-role-metadata plus inflectional-allomorph case. The full list and rationales are in `data/research/fixie_morphoseg_boku_same_count_review_2026-12-14.json`. Of the 308, MorphoSeg records a single Base where Fixie has multiple morphemes in 163 cases; MorphoSeg has more segments than Fixie in 91; and MorphoSeg has fewer segments (but more than one) in 54. Exact segment-count pairs and examples are stored in `data/research/fixie_morphoseg_boku_segmentation_depth_review_2026-12-14.json`. These are granularity differences, not automatic proof that either source is wrong. The first 160 are consistent with standard spelling/allomorph conventions. Independent references support MorphoSeg's `-tion` in `consumption`, Fixie's `-ual` in `factual`, and MorphoSeg's `-ion` in `reflection`. Details are stored in `data/research/fixie_morphoseg_suffix_difference_review_2026-12-14.json`.

All 578 queue records use the `wiki_morph` source label and have no `subcategory` override. The disagreements are not explained by the synthetic-boundary or compound-override subcategories. The cause counts are persisted in `data/research/fixie_morphoseg_boku_conflict_cause_summary_2026-12-14.json`.

## Independent evidence for root and mixed-token conflicts

A focused review of 21 root-form and mixed-token cases found several useful distinctions:

- **MorphoSeg-supported analyses:** `bathing` from `bathe`; `conversion` from the convert family; `diversion` from divert; `lesser` from less + -er; `rider` from ride; `accession` from accede; and `bureaucracy` from bureau + -cracy.
- **Fixie-supported analyses:** `employment`/`unemployment` from employ + -ment; `productive`/`productivity` from the product- stem; `residential` from resident + -ial; `handling` from handle; and `wrestling` from wrestle.
- **Both source analyses suspect:** `broker` and `brokerage`. Independent etymology traces broker to Anglo-French `brocour`, not to broke or brook; brokerage is broker + -age. Both source segmentations incorrectly split the borrowed word broker into a root plus `-er`.
- **Compatible prefix forms:** `embody`/`embodiment` use em-/en- surface/underlying prefix forms; `irregular`/`irrelevant` use the assimilated `ir-` form of `in-`.
- **Unresolved:** `designation` is traced to Latin `designare`; the external source does not establish a single immediate modern English base between the two source segmentations.

The 21 records and source URLs are preserved in `data/research/fixie_morphoseg_boku_root_mixed_review_2026-12-14.json`. These are provisional dispositions, not approvals.

## Interpretation and next steps

- The 796 role-agreement / underlying-difference cases are often allomorph or spelling-form differences; review the underlying forms before deciding whether they are true conflicts.
- The 900 neither-agree cases include different segmentation depth and competing synchronic/etymological analyses.
- The 36 underlying-agreement / role-difference cases need a closer look at missing or mismatched role labels.
- The 1,174 word-form gaps are coverage differences, not evidence of invalid words.
- Fixie and MorphoSeg share Wiktionary-derived lineage, so agreement must not be counted as two independent attestations.
- External evidence now supports a common suffix interpretation for the 3 final-e past-tense forms and the -sion form; it supports employ + -ment and strength + -en as bases for the other 4 priority forms.
- External evidence now supports the Fixie segmentations for dependent/different, impossible, and possibility; identifies known and varied as inflectional; supports training from train; and clarifies the deeper analyses for information/informed and irresponsible/responsibility.
- Keep usage and variation's immediate base relation unresolved, and inspect the 2 boundary-encoding cases next.
- After the curated-family set, review the remaining 578 Boku three-source records by cause. Keep all candidates unreviewed until source and linguistic evidence supports a decision.

**Decision boundary:** This audit does not approve any derivational edge, immediate-base relation, family membership, vocabulary addition, or production import.
