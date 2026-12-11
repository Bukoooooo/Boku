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


## Latest reproducible execution: workflow #1068

This addendum supersedes the earlier sample-execution figures above for the latest workflow run. The earlier #1066 figures are retained as historical execution records.

- Successful workflow: [#1068](https://github.com/Bukoooooo/Boku/actions/runs/48722755961)
- Run ID: `48722755961`
- Tested commit: `13cd9d58ed37a8976d133d0255f4d84b0510aff9`
- Research branch: `research/word-family-expansion-2026-12-09`
- Artifact ID: `16492081852`
- Artifact SHA-256: `515435861234eccd778182a68c456d028e1a1ff05d90d900f6da594ef906f2e9`
- Artifact size: 472,307,731 bytes
- Source queue: `build/morphynet-oewn-review-queue.jsonl.gz`
- Source queue records: **129,521**
- Source queue SHA-256: `748171919c2817dd3733d5973d657346831373f0a3c748cd07dceeebbb797292`

The ZIP artifact was downloaded and its SHA-256 independently checked against GitHub's artifact digest. The sample JSON and Markdown were read from the archive.

### Updated sample output

- Candidate target lemmas in the ten-affix pilot: **21,860**
- Selected target lemmas: **132**
- All incoming derivation edges retained: **199**
- Pilot-affix edges: **190**
- Other-affix context edges: **9**
- Pilot-affix review-required edges: **115**
- Pilot-affix clean lexical-support candidates: **75**
- Review-required edges across all retained edges, including context: **118**
- Non-review-required edges across all retained edges, including context: **81**
- Populated stratum/bucket combinations: **10**

The 132 targets are selected once across POS-specific nodes, and all incoming derivation edges are preserved for each selected target. Clean candidates and review-required targets remain separately sampled. The deterministic seed remains `boku-affix-pilot-2026-12-11-v1`.

### Updated stratum counts

| Primary stratum | Validation bucket | Population targets | Sampled |
|---|---|---:|---:|
| Competing affix segmentations | Clean candidate | 41 | 20 |
| Competing affix segmentations | Review required | 27 | 20 |
| Inflection-boundary flag | Clean candidate | 1 | 1 |
| Inflection-boundary flag | Review required | 1 | 1 |
| Lower-risk comparison | Clean candidate | 2,368 | 20 |
| Lower-risk comparison | Review required | 10,367 | 20 |
| POS or morphology conflict | Review required | 8,945 | 20 |
| Same-affix multiple parents | Clean candidate | 7 | 7 |
| Same-affix multiple parents | Review required | 3 | 3 |
| Source or endpoint anomaly | Review required | 100 | 20 |

The changed population and stratum counts reflect the exact queue generated in workflow #1068. They replace the #1066 counts for current reporting.

### Artifact-level graph integrity

The same artifact contains a POS-preserving candidate index with:

- **138,385** lexical nodes representing **131,682** lemmas.
- **16,059** candidate neighborhoods.
- **129,157** directed candidate edges, all with source provenance.
- **0** candidate edges missing from the index.
- **0** approved candidate edges and **0** approved neighborhoods.
- **35,186** nodes occurring in multiple candidate neighborhoods.

The explicitly approved learner-facing graph contains **0 families and 0 accepted edges**. This is the expected safe result while no human decisions have been recorded; the candidate index is research material, not a learner-facing family database.

### Workflow validation

Workflow #1068 completed successfully. The single build job completed all steps, including tests, candidate generation, the full evidence audits, the ten-affix sample, candidate-index integrity checks, approved-graph compilation, and artifact upload.

### Review and production boundary

This execution creates no human review decisions, no edge approvals, no family-membership approvals, and no production approvals. The sample is a deterministic review workload only. The 75 clean pilot candidates are not approved relationships. No changes were made to `main`, the website-development branch, or the live site.
