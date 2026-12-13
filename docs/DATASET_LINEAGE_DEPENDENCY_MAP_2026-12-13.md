# Dataset lineage and upstream dependency map

Date: 2026-12-13  
Manifest: `data/research/dataset_source_manifest_2026-12-12.json`

This map separates direct export lineage from shared upstream corpus dependency. A distinct dataset ID or lineage group is not automatically an independent vote.

## Direct lineage groups

| Dataset / feature | Direct lineage group | Relationship |
|---|---|---|
| MorphyNet English derivations | `morphynet-unimorph-english-derivations` | Primary derivation export |
| UniMorph English derivation reformat | `morphynet-unimorph-english-derivations` | Same derivation lineage as MorphyNet, not independent corroboration |
| Fixie English segmentation | `morphynet-unimorph-english-derivations` | Derived from MorphyNet; assigned to the shared dependency group to avoid independent-evidence inflation, but emits segmentation/morpheme-entry assertions only |
| UniMorph English inflection | `unimorph-english-inflection` | Separate feature export, not a derivation confirmation |
| UniMorph English segmentation | `unimorph-english-segmentation` | Separate feature export, not a derivation confirmation |
| MorphoSeg English segmentation | `morphoseg-wiktionary` | Separate segmentation resource |
| Etymology-DB | `wiktionary-etymology` | Parsed historical/etymological relationship resource |
| Linguabase | `linguabase` | Linguabase model-generated/curated lexical and semantic resource |
| Open English WordNet | `open-english-wordnet` | Sense-linked lexical and semantic resource |
| CatVar | `catvar` | Lexical family/POS candidate resource; OSL-1.1 release gate remains closed |

## Shared upstream dependencies

- **Wiktionary:** MorphyNet, MorphoSeg and Etymology-DB all declare Wiktionary upstream dependency. They are distinct datasets with different tasks and schemas, but agreement among them is not fully independent evidence.
- **MorphyNet derivation export:** Fixie segmentation and UniMorph English derivation reformat are assigned to the MorphyNet dependency group. Fixie is not itself a derivation edge export. Do not count Fixie/MorphyNet agreement as independent derivational confirmation.
- **Princeton WordNet:** Open English WordNet is a sense-oriented lexical/semantic resource. Its semantic relations must not be converted into morphological derivations.
- **Linguabase:** Its core semantic tables contain model-derived rankings, associations, antonym axes and sense-specific associations. These are one source lineage, not multiple independent sources simply because they are stored in separate tables.
- **CatVar:** Keep separate from guaranteed derivational families. Its OSL-1.1 release gate prevents inclusion in the local lexical graph JSONL until the license review is approved.

## Evidence-counting rules

1. Exact duplicate derivation exports are counted once by direct lineage group.
2. Distinct lineage groups are reported as provenance partitions, not proof of independent evidence. The graph builder labels these `distinct_lineage_groups` and never describes them as independent evidence.
3. Shared upstream dependencies can make different lineage groups dependent; Wiktionary-derived resources are the main example.
4. Source dataset count, source lineage group count and upstream dependency count are separate metrics.
5. Exact graph overlap requires full typed edge identity, including relation label, direction, endpoint surface/normalized forms, source POS, Boku POS, available sense identifiers and validation status.
6. Endpoint-only overlap is a review lead, not evidence that two relations mean the same thing.
7. Etymology-DB relations remain historical/etymological unless a specific modern morphological interpretation is independently validated.

The machine-readable source manifest contains the per-source dependency declarations. The source-manifest validator enforces the feature-specific UniMorph lineage map and shared Wiktionary dependency declarations. No evidence count in this map authorizes automatic approval or production import.


## Candidate graph inclusion by dataset

| Dataset | Graph-eligible assertion kinds | Separate resources or exclusions |
|---|---|---|
| CatVar | None in the current local graph input | Family/POS candidates remain outside graph JSONL and candidate-form/relation-pair fingerprint arrays; only aggregate source counts may remain for research accounting. |
| Fixie | None in the current local graph input | Segmentation and morpheme-entry resources remain separate; the segmentation dataset derives from MorphyNet but is not itself a derivation edge export. |
| Etymology-DB | `etymology` | Structural `group_*` nodes and incomplete endpoints are skipped as edges; historical relations remain distinct. |
| Linguabase | `family_candidate`, `semantic_relation` | Lexical definitions and standalone sense labels are not graph edges; clue/grouping resources remain separately gated. |
| MorphoSeg | None | Segmentation and role analyses remain separate; extra `val` file is excluded. |
| MorphyNet | `derivation` | Direct English derivation candidate edges. |
| Open English WordNet | `semantic_relation` | Sense-linked semantic edges; not morphology. |
| UniMorph | `derivation`, `inflection` | Segmentation and morpheme-entry resources remain separate; derivation uses shared MorphyNet lineage. |

The graph-only JSONL filter enforces these assertion-kind boundaries. It does not delete or discard the excluded resources from their dedicated normalization, segmentation, clue, or review pipelines.


## Integrated graph lineage verification (run 49058667667)

The full graph audit found 3,982,766 unique exact edges and no exact edge supported by multiple source datasets or multiple lineage groups. The source/lineage counts were:

- Linguabase: 3,225,447 unique edges (`linguabase`).
- Open English WordNet: 234,027 (`open-english-wordnet`).
- Etymology-DB: 305,625 (`wiktionary-etymology`).
- MorphyNet: 92,107 derivation edges.
- UniMorph: 125,560 total, comprising 92,106 derivation edges sharing the MorphyNet/UniMorph derivation lineage and 33,454 inflection edges in a separate lineage.

The combined MorphyNet/UniMorph derivation lineage therefore contributes 184,213 unique edges, but not independent corroboration. The strict edge identity found zero cross-source exact matches in this integrated graph snapshot. Endpoint-pair overlap that ignores labels/direction remains a manual-review lead only.

## Current integrated graph lineage verification (run 49061565381)

The updated duplicate-preserving integrated graph contains 4,628,037 unique edges. All edges still have one source dataset and one lineage group; no exact cross-source edge overlap or multi-lineage candidate edge was found. Linguabase now contributes 3,870,718 edges after 645,271 review-only semantic edges were retained. MorphyNet/UniMorph derivation lineage remains 184,213; Open English WordNet 234,027; Etymology-DB 305,625; and UniMorph inflection 33,454. Candidate edges remain 3,973,513; review-only edges are 654,524. These are provenance counts, not independent evidence or approval.


## Latest export-policy and integrated-evidence correction (2026-12-13)

The current policy is stricter than the historical wording in earlier sections of this document: CatVar is unconditionally excluded from graph JSONL **and** from candidate-form and relation-pair fingerprint arrays. The earlier `ALLOW_OSL_CATVAR_EXPORT` override was removed. Assertion/source counts may remain for research accounting, but CatVar lexical-form and relation-pair fingerprints are not emitted. Focused policy tests passed in [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547), and the post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) completed successfully. Its uploaded artifact was inspected and contains only three aggregate JSON reports, with no raw lexical forms, source payloads or hash arrays. CatVar is absent from the graph source breakdown and remains withheld pending qualified OSL 1.1 review.

Use run 49105409561 as the current integrated graph checkpoint: 4,628,037 unique edges, 3,973,513 candidate and 654,524 review-only, zero accepted/rejected. Strict typed relation-pair overlap with each general source is zero. The 89,101 endpoint-form overlap is a manual-review lead only, not evidence of relation equivalence. Any older graph counts or workflow IDs elsewhere in this document are historical snapshots, not current results.

No licence status was upgraded, no rights conclusion was made, and no distribution model was selected. The research-only boundary remains in force.


## MorphyNet's secondary CogNet enrichment dependency (2026-12-14)

The direct source map above is incomplete if it treats MorphyNet English derivations as Wiktionary-only. The 2021 MorphyNet generation paper documents Wiktionary extraction followed by derivation enrichment using CogNet cognate pairs. It reports a 3% increase in English derivations. CogNet's current repository declares CC BY-NC-SA 4.0; MorphyNet's README declares CC BY-SA 3.0. The exact CogNet release used is not pinned, and the published output schema does not document a row-level enrichment marker. This creates a secondary upstream dependency and a potentially material non-commercial restriction question, but does not establish that every MorphyNet row is derived from CogNet or that the CogNet licence necessarily governs every output. The same provenance uncertainty flows to UniMorph's derivation reformat and Fixie's MorphyNet-derived segmentation lineage. Record CogNet as a secondary derivation-enrichment dependency, not as an independent Boku corroborating source. Keep the affected partitions gated pending qualified review. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md.


## Historical upstream revision candidates (2026-12-14)

The current source snapshot's exact upstream commit identity is still unverified, but file-history evidence narrows the candidates:

- MorphyNet English: `f6cecb96a8bda785542f1c620462f0f4ca45ba86` (2021-08-25) has 225,131 data rows, matching Boku's inventory. Its preceding 2021-08-05 version has 186,279 rows.
- UniMorph English: `66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b` (2023-02-16) is a common-tree candidate containing `eng.derivations.tsv`, `eng.args` and `eng.segmentations`. Its derivation file has 225,132 lines and is a reformat/near-copy of the MorphyNet derivation file.

These candidates strengthen, but do not replace, the lineage declarations above. The exact private snapshot files have not been byte-compared with the upstream blobs. Keep the candidate commits out of the manifest's verified upstream revision fields until a trusted private-file digest comparison is available. See `docs/MORPHYNET_UNIMORPH_UPSTREAM_REVISION_RECONCILIATION_2026-12-14.md`.

## CogNet NonCommercial dependency propagation (2026-12-14)

MorphyNet's derivation enrichment used CogNet as evidence and the authors report a non-zero English increase. CogNet v2 declares CC BY-NC-SA 4.0; MorphyNet declares CC BY-SA 3.0. The MorphyNet TSV does not expose row-level provenance. The UniMorph derivation file is a near-copy/reformat of MorphyNet, so it shares the same possible dependency. Fixie is a dependent segmentation resource derived from MorphyNet and must be assessed for propagation, but not assumed to contain the same CogNet-derived rows. Keep these lineages separate from UniMorph inflection/segmentation and from MorphoSeg's independent Wiktionary/Zenodo lineage. LIC-14 remains open; see `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`.

## MorphyNet Wiktionary extractor source gap (2026-12-14)

The MorphyNet paper points to `kbatsuren/WiktConv` as the Wiktionary extractor, but the public GitHub repository currently returns not found and no public repository is found. The MorphyNet data repository contains data files, not the extractor. The exact historical Wiktionary dump/revision and extraction rules remain unknown. This blocks a reproducible Wiktionary-only baseline for isolating CogNet-enriched derivations; see `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md` and LIC-14.
