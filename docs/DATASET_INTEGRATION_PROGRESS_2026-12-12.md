# Dataset Integration Progress

Date: 2026-12-12  
Branch: `research/dataset-integration-2026-12-12`  
Private source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`

## Overall progress

**48% complete**

This percentage measures research and pipeline readiness, not the percentage of records imported. No production import is approved or performed.

## Completed

- Inventory and first-pass structural inspection of all eight private dataset collections.
- Documentation and licence review, including the CatVar OSL 1.1 distinction and the separate data/code licences for Etymology-DB.
- Parquet/JSON/CSV/TSV schema and record-count audit, including corrected UniMorph header handling.
- Boku vocabulary and curated-family lexical coverage comparison across the datasets.
- MorphyNet/UniMorph derivation reconciliation: 222,638 exact directed pairs and matching normalized POS/affix analyses.
- Fixie class-aware reconciliation: separate derivational-only, inflectional-only and ambiguous affix classes; locator-only conflict queue.
- Locator-only relation review queue with 4,606 items in the latest successful audit.
- Draft normalized assertion schema with positive/negative tests for derivation, inflection, segmentation, morpheme entries, definitions, family candidates and sense-linked semantic relations.
- Source-specific adapters for derivations, inflections, segmentations, root/affix candidates, lexical definitions, broad family candidates and WordNet semantic relations.
- Source/attribution manifest and pipeline specification.
- Separate path-filtered workflows for inventory/coverage, relation audit, nested JSON inspection and normalization preview.

## In progress

- Boku-scoped normalization run. Default scope is Boku vocabulary plus curated family words; full-corpus processing is an explicit workflow option.
- Per-assertion JSON Schema validation and review-queue generation.
- Verification of WordNet relation-target coverage and Fixie/MorphoSeg role conflicts.
- Final deterministic deduplication and source-lineage scoring rules.

## Blockers and unresolved decisions

1. The actual Etymology-DB relationship export is missing from the private Hugging Face repository. Historical etymology cannot be integrated until that export is supplied.
2. The exact upstream release/version of the private Open English WordNet snapshot remains unconfirmed.
3. CC BY-SA 3.0 and OSL 1.1 redistribution obligations require final licence review before publication.
4. The MorphoSeg extra `val` split remains excluded from normalized assertions until its provenance is established.
5. Fixie affix-class ambiguity and Morphynet/Fixie/UniMorph classification conflicts require human review.

## Safety state

- `main` remains unchanged.
- No live website or production vocabulary files have been modified.
- No raw private dataset files have been committed to the public Boku repository.
- No dataset changes have been merged or published.
- All normalized outputs remain candidate/research-only.
