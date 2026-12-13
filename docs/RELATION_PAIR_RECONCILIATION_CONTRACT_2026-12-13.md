# Relation-pair reconciliation: implementation contract

**Status:** pair-level audit tool prepared; production pair-level comparison pending JSONL-enabled preview runs.  
**Branch:** `research/dataset-integration-2026-12-12`

The existing preview artifacts contain endpoint-form hashes, not subject/object relation-pair hashes. Therefore they cannot establish whether two sources support the same directed or symmetric lexical relationship. The next audit must not infer pair equivalence from endpoint-form overlap.

## Fingerprint contract

`research/datasets/audit_relation_pair_hashes.py` consumes normalized assertion JSONL and emits only hashes and aggregate counts.

- Endpoint forms are normalized by the existing normalizer and immediately SHA-256 hashed.
- Directional relations retain subject/object orientation.
- Symmetric relations canonicalize the two endpoint hashes in sorted order.
- Structural `direction=none` assertions and assertions without two lexical endpoints are excluded from pair comparison.
- The typed-pair fingerprint includes relation label, direction, source POS tags, and available sense identifiers.
- A second endpoint-pair fingerprint ignores relation label but preserves direction. This finds candidate pairs requiring semantic mapping review, not automatic equivalence.
- Source ID and lineage group remain separate dimensions. Distinct datasets in the same lineage group are not independent corroboration.

## Required interpretation

A matching endpoint pair with different relation labels is a reconciliation candidate only. For example, an OEWN semantic relation, a broad Linguabase family relation, and a historical Etymology-DB relation must not be merged merely because they connect the same two forms. Relation direction, POS, sense, source semantics, licensing, and lineage all remain relevant.

The first actual run should use the same pinned source revisions as the audited previews. It should keep raw assertion JSONL transient inside the CI job, run this hash-only reducer, upload only the reducer's JSON report, and delete the transient JSONL before job completion. No raw lexical assertion file should be committed or uploaded as an artifact.

## Gate before production

- Pair-level report has zero schema/parser failures.
- Directional and symmetric fixture tests pass.
- Shared-lineage pairs are counted once for independent corroboration.
- Conflicting relation labels and POS/sense mismatches remain separate review categories.
- No pair is automatically approved or imported into Boku.


## Tool validation checkpoint

The relation-pair fingerprint helper has four passing fixture tests in GitHub Actions run [49047294561](https://github.com/Bukoooooo/Boku/actions/runs/49047294561):

- directional endpoint order is preserved;
- symmetric endpoint order and endpoint-associated POS/sense metadata are canonicalized together;
- relation labels remain part of the typed fingerprint while endpoint-pair fingerprints can surface label disagreements;
- structural and incomplete endpoint assertions are excluded.

The test run completed successfully. The actual cross-dataset pair comparison remains pending because the existing normalization artifacts contain endpoint-form hashes only. The next implementation step is to produce transient pair fingerprints inside each pinned-source CI run, upload only hash-only outputs, and compare those outputs without exporting assertion JSONL.


## Hash-only pair artifacts and reconciliation

The normalizers now emit `relation-pair-hashes.json` alongside their existing aggregate previews. The general dataset normalizer records typed pair hashes and endpoint-only pair hashes grouped by dataset ID and lineage, and includes an explicit source-to-lineage map so the overlap matrix can flag pairs of datasets that share the same upstream lineage. The Etymology-DB normalizer records the same fingerprints only for rows where both endpoints are explicitly English, and separates hashes by validation status. The comparator counts only `candidate` Etymology pairs in its primary overlap matrix; `conflict` and `insufficient_evidence` overlaps are reported separately as review-only. Etymology rows with a non-English endpoint are deliberately excluded from cross-source English lexical-pair comparison, while their source assertions and existing aggregate counts remain preserved.

Typed fingerprints include endpoint language, direction, relation label, endpoint POS values, and available sense identifiers. Ordered endpoint-pair fingerprints preserve endpoint language and direction while ignoring relation label, POS, and sense. A third unordered endpoint-pair fingerprint ignores direction as well, solely to find possible reverse-oriented matches for manual review. For symmetric relations, endpoint metadata is canonicalized together, including deterministic tie-breaking. No forms, definitions, or raw assertions are written to these artifacts.

Run the artifact comparator after downloading both workflow artifacts:

```bash
python research/datasets/compare_relation_pair_artifacts.py \
  --general path/to/dataset-audit/relation-pair-hashes.json \
  --etymology path/to/etymology-db-normalization/relation-pair-hashes.json \
  --output relation-pair-reconciliation.json
```

The comparator reports typed-pair and endpoint-pair overlap between each general source and Etymology-DB, plus a pair-overlap matrix among general sources. Ordered endpoint-only overlap deliberately ignores relation labels, POS, and sense IDs, while preserving direction. Unordered endpoint-only overlap ignores direction too, allowing possible reverse-oriented matches to be found. Both are manual review leads only and do not prove equivalent relation meaning or direction. Typed overlap is stricter, but still does not establish source independence or correctness.

The general normalizer's lineage groups remain visible in its artifact. MorphyNet, UniMorph English derivations, and Fixie share a derivational lineage and must not be counted as independent corroboration. The Etymology-DB source is Wiktionary-derived and its README states that individual parsed rows are not validated upstream. All candidates remain unapproved. No merge, approval, or production import is performed.

CI coverage:
- `relation-pair-audit-tests.yml` tests the fingerprint helper, including directional order, symmetric canonicalization, relation-label sensitivity, language sensitivity, and structural/missing-endpoint exclusion.
- `relation-pair-artifact-tests.yml` tests artifact validation, overlap calculations, English-only Etymology scope, and malformed-hash rejection.
- Actual cross-dataset counts must be taken from completed normalization workflow artifacts, not inferred from the tests.


Run the GitHub Actions workflow **Integrated relation-pair reconciliation** from the Actions tab, or let its branch push trigger run it. It executes both normalizers in the same runner, compares the locally generated hash files, and uploads only the aggregate overlap report. No separate run IDs are required, and the pair-hash arrays are not uploaded as artifacts. The job needs the existing Hugging Face token secret for the private general datasets.

SHA-256 fingerprints are stable, potentially guessable identifiers. They contain no plaintext forms, but they are not anonymization or confidentiality controls. Both pair-hash arrays and candidate endpoint-form hash arrays are kept only in the workflow runner's local workspace and are not included in standalone normalization artifacts. The integrated workflow publishes only aggregate endpoint-form and relation-pair overlap metrics.
