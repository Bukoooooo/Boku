# CC BY-SA 3.0 Unported: database-rights scope and source-lineage review

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Status: legal-scope research for qualified review; not a legal opinion or clearance.

## Executive finding

The reviewed MorphyNet, UniMorph English, Fixie, MorphoSeg English and Etymology-DB source records declare CC BY-SA 3.0 or identify data as CC BY-SA 3.0. The specific Creative Commons legal code linked by the upstreams is the 3.0 Unported license.

Creative Commons' own database FAQ explains an important scope limitation: CC 3.0 Unported and most other 3.0 ports do not expressly license sui generis database rights. CC says that where a use implicates database rights alone, and not copyright, the CC 3.0 conditions do not apply; a separate permission may be needed, subject to jurisdiction-specific law and any implied-license analysis. This differs from CC 4.0, which expressly covers sui generis database rights where applicable.

This does not mean Boku is cleared to use the datasets without attribution or share-alike. Copyright may be implicated in database structure, selection/arrangement, original text, annotations, or a protected compilation. A source may also have additional upstream rights or permissions. The precise jurisdiction, source release, material extracted, and nature of Boku's transformation matter.

Keep all CC BY-SA 3.0-derived source partitions separate, retain attribution and modification metadata, and keep public exports and production use gated pending qualified review.

## Primary-source licence scope

### Creative Commons legal code

The canonical license identified by the upstreams is [CC BY-SA 3.0 Unported](https://creativecommons.org/licenses/by-sa/3.0/). The legal code:
- Defines a Collection separately from an Adaptation and says a qualifying Collection is not an Adaptation for purposes of the licence.
- Permits reproduction, incorporation into Collections, adaptations, distribution and public performance subject to the conditions.
- Requires a copy or URI of the licence, retention of relevant notices, attribution information, and an indication of modifications.
- Requires a distributed Adaptation to use the same licence, a later version with the same elements, or a qualifying jurisdiction licence with the same elements.
- Prohibits imposing additional restrictions or effective technological measures that prevent recipients from exercising the licensed rights.

The legal code itself says Creative Commons is not a law firm and does not provide legal advice.

### Creative Commons database-rights FAQ

Creative Commons' FAQ distinguishes CC 4.0 from earlier versions:
- CC 4.0 licenses sui generis database rights where those rights exist and the licensor has authority to grant them.
- For CC 3.0, the practical result is that conditions do not apply when only sui generis database rights, and not copyright, are implicated.
- The 3.0 Unported license does not expressly license sui generis database rights. CC says a user may need separate permission for a use that implicates those rights alone, although an implied license may arguably be found in some jurisdictions.
- Whether database rights exist depends on the jurisdiction and the database. CC describes the EU right as protecting a maker's substantial investment in obtaining, verifying or presenting database contents.

This is a scope issue, not a blanket exemption. A database can also contain copyright-protected selection/arrangement or copyrightable text and annotations. The same extraction can implicate more than one right.

## Source-by-source evidence and limits

| Source | Upstream evidence | Lineage / scope note | Open issue |
|---|---|---|---|
| MorphyNet | Repository README says its sources include English Wiktionary and identifies CC BY-SA 3.0. | English derivation records are in the shared MorphyNet/UniMorph derivation lineage. | Confirm exact archived source snapshot, relevant Wiktionary revisions and whether Boku's use implicates copyright, database rights, or both. |
| UniMorph English | English repository README identifies Wikipedia as source and links CC BY-SA 3.0. | Boku's English derivation file is a near-copy/reformat of MorphyNet and is not independent derivation corroboration. Inflection and segmentation are distinct UniMorph feature lineages. | Confirm exact repository revision, upstream source/revision and the precise rights applicable to each feature file. Do not assume the repository-level statement resolves all embedded content. |
| Fixie | Current dataset page says segmentations derive from MorphyNet and are licensed CC BY-SA 3.0; it asks users to credit Fixie and MorphyNet. | Its segmentations derive from MorphyNet; its affix meanings and POS-change annotations are described as written by Fixie Tools. | Separate inherited segmentation material from Fixie-authored annotation material. Verify the exact archived release and notice for the data actually ingested. |
| MorphoSeg English | Dataset card identifies a Wiktionary-derived Zenodo source, CC BY-SA 3.0, and asks downstream users to attribute both original Zenodo and processed repository. | Processed segmentation data have a declared Wiktionary lineage. A historical `val` file has exact byte identity to a pinned upstream revision, but remains separate from configured current splits. | Verify exact original Zenodo record metadata and source revision; preserve the processed-repository and original-release attribution chain. |
| Etymology-DB data | Upstream README says data were parsed directly from Wiktionary and all data are CC BY-SA 3.0; code is Apache 2.0. | The dataset is a parsed etymology relation database; code and data licences are explicitly distinct. | Confirm source dump/revision and whether a substantial database extraction, protected selection/arrangement, or copyrightable source text is involved. Do not apply Apache 2.0 to data. |

## Attribution and share-alike controls to preserve

Even while the scope question remains open, retain conservative source-level controls:
1. Preserve the exact source name, upstream URI, revision or release, and licence URI.
2. Preserve the upstream author/contributor attribution available from the source.
3. State that the records were extracted, normalized, filtered, reformatted, or otherwise modified, as applicable.
4. Keep source-specific records identifiable and separate from CC BY 4.0, CC0, OSL 1.1, MIT and unlicensed/proprietary source partitions.
5. Do not apply a proprietary or more restrictive blanket licence to a CC BY-SA adaptation.
6. Do not imply that a mixed collection must automatically be share-alike in its entirety. The CC 3.0 legal code distinguishes Collections from Adaptations; whether Boku's graph or a particular derived partition fits either category requires legal analysis.
7. Do not use CC BY-SA 3.0's database-rights limitation as a basis to remove attribution or share-alike metadata. Preserve it for downstream transparency and because copyright may be implicated.

## Questions for qualified rights review

1. Which jurisdictions' copyright and database-rights laws are relevant to Boku's hosting, distribution, and users?
2. For each pinned source release, is the relevant material a copyright-protected compilation, protected text/annotation, a database subject to sui generis rights, or some combination?
3. Does Boku's extraction of a substantial part of a database implicate database rights in any relevant jurisdiction?
4. Does Boku's normalization, selection, and typed graph construction create an Adaptation of source material, or is a given output a Collection of independent contributions?
5. For each source, which upstream notices, contributor credits, revision histories, and source URIs must be retained?
6. Are any individual source files, rows or annotations separately licensed or excluded from the dataset-level licence statement?
7. What technical separation and attribution display are required for a mixed graph that includes CC BY-SA 3.0, CC BY 4.0, CC0 and other source partitions?
8. Does Boku's network-hosted application or offline-first distribution change the relevant legal analysis?

## Product and export disposition

- No CC BY-SA 3.0 rights state is upgraded by this report.
- MorphyNet, UniMorph, Fixie, MorphoSeg and Etymology-DB remain source-specific partitions.
- No blanket licence is assigned to the integrated graph.
- No CC BY-SA-derived material is merged into a public, unqualified export.
- No production import or release is authorized.
- The distribution-model decision remains open.
- This report is a research aid for qualified review, not a legal opinion.

## Sources

- Creative Commons, CC BY-SA 3.0 Unported legal code: https://creativecommons.org/licenses/by-sa/3.0/legalcode
- Creative Commons, FAQ on databases and CC licences: https://creativecommons.org/faq/#can-databases-be-released-under-cc-licenses
- MorphyNet upstream README: https://github.com/kbatsuren/MorphyNet
- UniMorph English README: https://github.com/unimorph/eng
- Fixie English Morpheme Segmentation dataset page: https://ling.fixie.tools/morphology/data
- MorphoSeg English dataset card: https://huggingface.co/datasets/browndw/morphoseg-en
- Etymology-DB upstream README: https://github.com/droher/etymology-db

## Disposition

The CC BY-SA 3.0 source partition has a material legal-scope issue that is more specific than the generic "share-alike" label: the Unported 3.0 licence's treatment of sui generis database rights differs from CC 4.0. This does not resolve the status of any Boku output. Preserve all existing rights states and release gates pending qualified review.


## Feature-specific provenance clarification for UniMorph English

The UniMorph English repository's own README gives a repository-level source statement of "Wikipedia" and links CC BY-SA 3.0. Boku's pinned private snapshot audit separately found that `eng.derivations.tsv` is a near-copy/reformat of MorphyNet derivations, so that file is assigned to the shared MorphyNet/UniMorph derivation lineage and is not counted as independent corroboration. The `eng.args` inflection and `eng.segmentations` files remain separate UniMorph feature lineages. Do not use the repository-level "Wikipedia" statement to overwrite the more specific derivation-file lineage, or use the derivation lineage to assume that every UniMorph feature file has MorphyNet provenance. The current manifest intentionally represents UniMorph as feature-specific/mixed lineage; retain this separation in attribution and legal review. The exact revision and file-level source history still need to be preserved for any eventual redistribution.

## Additional MorphyNet / CogNet dependency finding (2026-12-14)

MorphyNet's paper explicitly uses CogNet as evidence for derivation enrichment and reports a non-zero 3% increase for English. CogNet v2's 2021 repository README declares CC BY-NC-SA 4.0; MorphyNet's 2021 README declares CC BY-SA 3.0. The MorphyNet English TSV has no per-row provenance field to isolate the CogNet-enriched subset. This is a separate potential NonCommercial/ShareAlike dependency from the CC BY-SA 3.0 database-rights scope reviewed above. It is not a final legal conclusion. The exact CogNet snapshot, whether inferential use constitutes an adaptation/database extraction, and the effect on dependent UniMorph/Fixie data remain unresolved under LIC-14. See `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`.
