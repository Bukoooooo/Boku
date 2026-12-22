# Normalizer-to-Promotion Integration Audit (2026-12-22)

## Scope

Inspected the actual `research/datasets/normalize_dataset_assertions.py`, its source-metadata tests, the dataset assertion schema, the assertion validator, and the assertion-level promotion adapter on `development/typed-relationship-staging-2026-12-22`.

This is a static integration audit. The private Hugging Face assertion JSONL was not downloaded or inspected in this pass, so no claim is made about the number of real records that would pass promotion.

## Confirmed compatibility

The normalizer's `source_meta()` emits the provenance fields required for assertion-level traceability:

- dataset ID and pinned dataset version
- exact source file and row locator
- SHA-256 hash of the raw source row
- pinned source snapshot SHA-256
- transformation ID
- licence ID and attribution ID
- lineage group

The normalizer derives assertion IDs deterministically from dataset, pinned revision, source file, row locator, assertion kind, and normalized endpoints. The source metadata tests already compare the normalizer's licence, attribution, lineage, and pinned versions against the reviewed source manifest.

The normalizer emits typed relation metadata for MorphyNet derivations, UniMorph derivations and inflections, and Open English WordNet semantic relations. It preserves relation labels, direction, affix fields, feature bundles, and semantic labels where supplied.

## Intentional promotion boundaries

- Linguabase and CatVar broad-family records are emitted as `family_candidate`, not as derivation. The current promotion adapter correctly refuses to promote this untyped family-candidate category.
- Segmentation, morpheme entries, definitions, and etymology are not silently converted into word-to-word derivational relationships.
- UniMorph inflection and derivation use separate assertion kinds and feature-specific lineage groups.
- MorphyNet and UniMorph derivation share a declared lineage group. They must not be counted as independent corroboration.
- Open English WordNet semantic edges preserve sense and synset identifiers in source evidence; a lemma-level semantic relationship still needs the required editorial decision and rights clearance before staging.

## Remaining gate: explicit POS

The normalizer's `pos_map()` deliberately maps unrecognized source tags to `unknown`. Its endpoint builder retains that value in `boku_pos`. The promotion adapter requires non-empty endpoint POS values from its supported allowlist and therefore rejects an accepted review decision if either endpoint still has unsupported or unknown POS.

This is the correct fail-closed behavior. Do not replace `unknown` with a guessed POS, infer POS from spelling, or weaken the promotion gate. A future POS-resolution step must use explicit lexical evidence and preserve its own provenance/review decision.

## Remaining runtime verification

The next integration check requires a private, pinned assertion JSONL artifact and its matching human-review decisions, rights decisions, and assertion mappings. Run the promotion adapter against those exact artifacts and report counts by rejection reason. Do not synthesize missing hashes, attribution, POS, evidence, reviewer identity, or rights scope.

The staging relationship index remains empty until individual assertions have valid independent editorial decisions and exact-scope rights clearance. No production import, WordCard change, merge, or deployment is authorized by this audit.
