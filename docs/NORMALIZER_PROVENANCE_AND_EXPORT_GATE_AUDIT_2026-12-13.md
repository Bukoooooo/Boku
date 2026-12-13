# Normalizer provenance and export-gate audit (2026-12-13)

## Findings and corrections

### CatVar export override removed

The general assertion normalizer previously read `ALLOW_OSL_CATVAR_EXPORT=1` and passed that environment-controlled value into the JSONL export policy. This meant a runtime setting alone could bypass the recorded pending OSL 1.1 review disposition.

The override has been removed. `jsonl_export_allowed` now unconditionally blocks CatVar graph assertion kinds. The normalizer records the withheld count and does not write CatVar assertions to its optional JSONL output. Re-enabling CatVar export requires a deliberate reviewed code/policy change, not an environment variable.

The focused JSONL export policy workflow [49098770775](https://github.com/Bukoooooo/Boku/actions/runs/49098770775) passed. The test covers CatVar derivation, family-candidate and semantic-relation blocks, plus allowed non-CatVar graph assertions and excluded non-graph assertion kinds.

### Attribution metadata aligned with the reviewed manifest

Normalizer attribution strings had drifted from the reviewed eight-source manifest. The general normalizer and the separate Etymology-DB and Linguabase normalizers now use the manifest's reviewed attribution wording. A new AST-based test reads constants without importing network-dependent normalizer modules and checks licence identifiers, attribution and lineage declarations against the manifest.

Etymology-DB remains explicitly split: the normalizer labels the data assertions CC BY-SA 3.0; the manifest records CC BY-SA 3.0 for data and Apache 2.0 for code. The test asserts both parts rather than flattening the two licences into one.

### UniMorph lineage remains feature-specific

The UniMorph dataset-wide manifest lineage is `mixed`. The normalizer no longer carries a misleading dataset-wide derivation fallback. Each UniMorph assertion call must explicitly provide its feature lineage:
- `derivation_reformat`: shared MorphyNet/UniMorph/Fixie derivation lineage.
- `inflection_paradigms`: UniMorph English inflection lineage.
- `segmentation`: UniMorph English segmentation lineage.

The regression test inspects the normalizer's syntax tree and checks each feature-specific call against the manifest's lineage declarations. This prevents all UniMorph records from accidentally inheriting one lineage.

## Validation

- JSONL export release-gate tests: [49098770775](https://github.com/Bukoooooo/Boku/actions/runs/49098770775), passed.
- Integrated relation-pair workflow: [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693). Its validation/test stage completed successfully, including the new source-metadata consistency tests. The subsequent private-dataset normalization and reconciliation stages were still running at the time of this report; this is not a completed end-to-end workflow result.

## Boundaries unchanged

No licence status was upgraded. CatVar remains withheld pending qualified OSL 1.1 review. Etymology-DB data/code licensing remains separate. No source was approved for learner-facing release, no private source payload was committed, no production import or deployment was performed, and `main` was not modified. Overall research completion remains 80%; human linguistic/content review, rights clearance and product-owner authorization remain outstanding.
