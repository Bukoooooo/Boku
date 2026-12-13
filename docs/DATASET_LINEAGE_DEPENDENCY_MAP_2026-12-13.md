# Dataset lineage and upstream dependency map

Date: 2026-12-13  
Manifest: `data/research/dataset_source_manifest_2026-12-12.json`

This map separates direct export lineage from shared upstream corpus dependency. A distinct dataset ID or lineage group is not automatically an independent vote.

## Direct lineage groups

| Dataset / feature | Direct lineage group | Relationship |
|---|---|---|
| MorphyNet English derivations | `morphynet-unimorph-english-derivations` | Primary derivation export |
| UniMorph English derivation reformat | `morphynet-unimorph-english-derivations` | Same derivation lineage as MorphyNet, not independent corroboration |
| Fixie derivations | `morphynet-unimorph-english-derivations` | Derived from MorphyNet; not independent corroboration |
| UniMorph English inflection | `unimorph-english-inflection` | Separate feature export, not a derivation confirmation |
| UniMorph English segmentation | `unimorph-english-segmentation` | Separate feature export, not a derivation confirmation |
| MorphoSeg English segmentation | `morphoseg-wiktionary` | Separate segmentation resource |
| Etymology-DB | `wiktionary-etymology` | Parsed historical/etymological relationship resource |
| Linguabase | `linguabase` | Linguabase model-generated/curated lexical and semantic resource |
| Open English WordNet | `open-english-wordnet` | Sense-linked lexical and semantic resource |
| CatVar | `catvar` | Lexical family/POS candidate resource; OSL-1.1 release gate remains closed |

## Shared upstream dependencies

- **Wiktionary:** MorphyNet, MorphoSeg and Etymology-DB all declare Wiktionary upstream dependency. They are distinct datasets with different tasks and schemas, but agreement among them is not fully independent evidence.
- **MorphyNet derivation export:** Fixie and UniMorph English derivation reformat share this direct derivation lineage. Do not count their matching rows as multiple independent confirmations.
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
