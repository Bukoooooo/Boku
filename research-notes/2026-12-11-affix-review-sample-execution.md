# Ten-affix pilot sample execution

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`

## Pinned source

- Successful workflow run: [#1066](https://github.com/Bukoooooo/Boku/actions/runs/48716320295)
- Tested commit: `25929ac75ddb141b987ebd29af40584709bd97ab`
- Artifact ID: `16489640671`
- Source file: `build/morphynet-oewn-review-queue.jsonl.gz`
- Source queue records: **129,521**
- Source queue SHA-256: `661eadc910530a70ee894646d1da9d99c423c939cfa951537c864abfee8be85b`

The queue preserves every MorphyNet derivation edge in the exported **Boku-anchored graph**, along with source-row evidence, validation status, and direction-neutral OEWN pair matches. It is complete for that exported graph, not for the entire MorphyNet source dataset. The candidate generator selects connected components that contain an existing Boku vocabulary word or a curated family seed. Source components with no such anchor are not included.


## Source-coverage boundary

The same pinned artifact reports **223,473** unique MorphyNet derivation edges in the full source input, while the exported Boku-anchored graph contains **129,521** MorphyNet derivation edges. The difference is **93,952** source edges outside the selected anchored components. This follows the generator's explicit scope rule: it selects components connected to the existing Boku vocabulary or curated family seeds.

Therefore:
- The **22,191-edge** ten-affix population and **22,043 target** count above describe the Boku-anchored graph only.
- They must not be presented as counts for all MorphyNet edges.
- The unanchored source components remain a separate vocabulary/family discovery opportunity. They are not rejected or invalid merely because they are outside the current Boku-anchored export.
- The review queue and sampler are complete for the selected graph, while whole-source coverage is intentionally false.

## Current ten-affix population

The pilot contains **22,191** MorphyNet edge records across **22,043** distinct target nodes:

- **2,491** clean lexical-support candidates.
- **19,700** review-required edges.
- **1,460** exact OEWN lemma/POS pair matches. These corroborate pair-level derivational relatedness only, not direction or sense.
- **82** edges in the unresolved lemma/POS tier.

| Affix | Total edges | Clean candidates | Review required |
|---|---:|---:|---:|
| `un-` | 5,437 | 560 | 4,877 |
| `re-` | 2,358 | 215 | 2,143 |
| `pre-` | 1,648 | 46 | 1,602 |
| `dis-` | 524 | 97 | 427 |
| `-ness` | 5,932 | 1,040 | 4,892 |
| `-ment` | 571 | 169 | 402 |
| `-able` | 2,450 | 204 | 2,246 |
| `-less` | 2,379 | 69 | 2,310 |
| `-ful` | 832 | 50 | 782 |
| `-tion` | 60 | 41 | 19 |
| **Total** | **22,191** | **2,491** | **19,700** |

The earlier coverage note used a prior workflow artifact. These figures supersede its population counts for this execution.

## Sampling method

A new deterministic sampler selects **20 targets per populated primary stratum and validation bucket**, or all targets when a stratum contains fewer than 20. It uses a fixed SHA-256 ranking seed rather than relying on Python's random-number implementation.

Primary strata are assigned by explicit precedence:

1. Source or endpoint anomaly.
2. POS or morphology conflict.
3. Inflection-boundary flag.
4. Competing affix segmentations.
5. Multiple parents under the same affix.
6. Lower-risk comparison.

Each primary stratum is split into two separate populations: clean lexical-support candidates and review-required targets. Secondary flags remain on each target even when a primary stratum is selected.

The unit of sampling is the target, not an isolated edge. **Every incoming MorphyNet derivation edge for each selected target is retained**, including non-pilot affixes, so reviewers can compare competing analyses without losing source rows or alternate parents.

## Executed sample

<badge color="success">Reproducible sample generated</badge>

- Candidate targets: **22,043**
- Selected targets: **133**
- All incoming derivation edges retained: **200**
- Pilot-affix edges: **188**
- Other incoming context edges: **12**
- Pilot-affix review-required edges: **111**
- Pilot-affix clean candidates: **77**
- Across all retained edges, including context: **114** review-required and **86** non-review-required.
- Populated stratum/bucket combinations: **10**

| Primary stratum | Validation bucket | Population targets | Sampled |
|---|---|---:|---:|
| Competing affix segmentations | Clean | 41 | 20 |
| Competing affix segmentations | Review required | 27 | 20 |
| Inflection-boundary flag | Clean | 1 | 1 |
| Inflection-boundary flag | Review required | 1 | 1 |
| Lower-risk comparison | Clean | 2,368 | 20 |
| Lower-risk comparison | Review required | 10,372 | 20 |
| POS or morphology conflict | Review required | 9,140 | 20 |
| Same-affix multiple parents | Clean | 7 | 7 |
| Same-affix multiple parents | Review required | 4 | 4 |
| Source or endpoint anomaly | Review required | 82 | 20 |

The sample contains examples requiring distinct treatment, including multi-analysis targets such as `disagreeable`, `disagreement`, and `redefinition`; a boundary case such as `disjointed`; and unresolved POS cases such as `compulsoriness`. These are review examples, not pre-decided outcomes.

Within the 188 pilot edges in the sample, the most frequent review reasons are endpoint lexical-support gaps (99 records) and endpoint POS evidence needing review (37 records). The reason counts overlap. The sample also includes four prefix/base-shape warnings. OEWN tiers in the pilot sample comprise 26 exact pair matches, 142 resolved pairs without a match, and 20 unresolved lemma/POS records.

## Reproducibility and workflow integration

The sampler is implemented in `scripts/build_affix_review_sample.py` and covered by eight focused tests. It is integrated into the research workflow immediately after the complete MorphyNet/OEWN queue is built. The workflow artifact now includes:

- `build/word-family-affix-review-sample.json`
- `build/word-family-affix-review-sample.md`

The sample records the SHA-256 of its exact source queue and the deterministic seed. The tests cover separate clean/review-required buckets, multi-parent targets, complete incoming-edge retention, preservation of source-row provenance, non-pilot context edges, stable sampling under input reordering, anomaly precedence, and duplicate-ID rejection.

## Review boundary

This execution has not reviewed or approved any individual edge. The 2,491 clean candidates are not approvals, and the 19,700 review-required edges remain in the complete review population. The sample only selects a manageable and reproducible workload. Human reviewers must still apply the approval rubric to every selected edge, retain competing parents, and decide family membership separately.

No review ledger was populated. No learner-facing approval or production approval was created. `main`, the website-development branch, and the live site were not modified.
