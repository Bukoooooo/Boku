# Normalizer provenance and export-gate audit (2026-12-13)

## Findings and corrections

### CatVar export override removed

The general assertion normalizer previously read `ALLOW_OSL_CATVAR_EXPORT=1` and passed that environment-controlled value into the JSONL export policy. This meant a runtime setting alone could bypass the recorded pending OSL 1.1 review disposition.

The override has been removed. CatVar graph assertion kinds are unconditionally blocked from the general normalizer's optional JSONL output. The normalizer records the withheld count. Re-enabling CatVar export requires a deliberate reviewed code/policy change, not an environment variable.

### Explicit dataset-and-assertion allowlist

The initial CatVar denylist still allowed unknown dataset IDs and invalid dataset/assertion-kind combinations. Replaced it with an explicit allowlist scoped to `normalize_dataset_assertions.py`:

| Dataset ID | Allowed assertion kinds |
|---|---|
| `morphynet` | `derivation` |
| `unimorph` | `derivation`, `inflection` |
| `linguabase` | `family_candidate` |
| `open_english_wordnet` | `semantic_relation` |

Every unlisted dataset or dataset/kind pair is denied, including CatVar, MorphoSeg, Fixie segmentation/morpheme records, lexical definitions and unknown IDs. Etymology-DB uses its separate normalizer and separate review/export path; it is deliberately not admitted through this general-normalizer policy. Linguabase semantic assertions also use a separate normalizer and its own local-only output path.

The regression suite verifies the complete allowed-pair set, wrong-kind rejection, explicit exclusion of CatVar/Fixie/MorphoSeg, non-graph assertion rejection and malformed non-string identifiers. The policy returns a denial for malformed inputs rather than raising an exception.

### Attribution metadata aligned with the reviewed manifest

Normalizer attribution strings had drifted from the reviewed eight-source manifest. The general normalizer and the separate Etymology-DB and Linguabase normalizers now use the manifest's reviewed attribution wording. An AST-based test checks licence identifiers, attribution and lineage declarations against the manifest.

Etymology-DB remains explicitly split: the normalizer labels the data assertions CC BY-SA 3.0; the manifest records CC BY-SA 3.0 for data and Apache 2.0 for code. The test asserts both parts rather than flattening the two licences into one.

### UniMorph lineage remains feature-specific

The UniMorph dataset-level manifest lineage remains `mixed`. The normalizer no longer carries a misleading dataset-wide derivation fallback. Each UniMorph assertion call supplies its feature lineage:
- derivation reformat: shared MorphyNet/UniMorph/Fixie derivation lineage.
- inflection paradigms: UniMorph English inflection lineage.
- segmentation: UniMorph English segmentation lineage.

The regression test checks each feature-specific call against the manifest.

## Validation and integrated execution

- Earlier CatVar-only export gate: [49098770775](https://github.com/Bukoooooo/Boku/actions/runs/49098770775), passed.
- Full integrated normalization and reconciliation: [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693), **completed successfully**. All normalization, graph aggregation, endpoint comparison, relation-pair comparison and aggregate artifact upload steps passed.
- The integrated artifact contains aggregate-only JSON reports. It contains no lexical forms or raw source payloads. Temporary JSONL files were removed before upload.
- The new explicit allowlist test workflow [49104037105](https://github.com/Bukoooooo/Boku/actions/runs/49104037105) completed successfully. The follow-up integrated rerun [49104037132](https://github.com/Bukoooooo/Boku/actions/runs/49104037132) was still queued/pending at the latest check; do not mark the integrated rerun passed until it completes.

## Boundaries unchanged

No licence status was upgraded. CatVar remains withheld pending qualified OSL 1.1 review. Etymology-DB data/code licensing remains separate. No source was approved for learner-facing release, no private source payload was committed, no production import or deployment was performed, and `main` was not modified. Overall research completion remains 80%; human linguistic/content review, rights clearance and product-owner authorization remain outstanding.


## CatVar aggregate-fingerprint withholding correction (2026-12-13)

A deeper audit found that the original CatVar JSONL exclusion was incomplete: the normalizer still fed CatVar family-candidate assertions into candidate-form and typed/endpoint-pair SHA-256 fingerprint sets. Those hashes are potentially guessable and must not be treated as anonymous aggregates while OSL-1.1 review is unresolved.

The normalizer now gates both relationship-pair and lexical-form fingerprint generation through `aggregate_fingerprint_allowed(dataset_id, assertion_kind)`, using the same explicit audited dataset/assertion-kind allowlist as graph JSONL. Source-level assertion counts remain available for internal research accounting, but CatVar fingerprints are excluded. Both hash report files now declare this policy. Focused policy tests include explicit CatVar/unknown-source denial and allowlisted-source checks. The focused workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) passed after the correction; the integrated reconciliation [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) was still running at the latest check.

**Prior artifact clarification:** the earlier artifact from successful run [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693), artifact ID `16671717783`, was generated before the fingerprint correction and its aggregate counts may include CatVar. However, inspection of the workflow confirms that the uploaded artifact contains only the three final summary reports; the intermediate `candidate-form-hashes.json` and `relation-pair-hashes.json` files are not uploaded. The summary scripts publish overlap/count totals, not the underlying hash arrays or lexical forms. The artifact expires on 2026-12-20. It is superseded for current-policy comparisons by a successful post-correction run, but there is no evidence that CatVar hash arrays were published in that artifact.

No raw source files or lexical payloads were committed. No changes to `main`, no merge, no production import, and no licensing clearance are implied.


## Integrated workflow syntax regression and correction (2026-12-13)

An integrated attempt, [49105365475](https://github.com/Bukoooooo/Boku/actions/runs/49105365475), stopped during fixture validation because an earlier scripted file edit had split the JSONL newline string literal in `normalize_dataset_assertions.py`. The normalizer source was restored from the intact prior revision while retaining the fingerprint gate and report metadata. The corrected source passes the normalizer fixture and source-metadata checks in the subsequent integrated run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561); its general-dataset normalization step is still in progress. The dedicated export-policy workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) also passed all seven tests. Do not count the failed attempt as a completed integration.
