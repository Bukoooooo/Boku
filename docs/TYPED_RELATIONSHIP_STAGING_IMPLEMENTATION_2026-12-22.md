# Typed relationship staging layer

**Branch:** `development/typed-relationship-staging-2026-12-22`  
**Status:** implementation foundation only; no lexical relationship has been approved or imported.

## Purpose

Create a strict boundary between the large research candidate graph and the small learner-facing relationship index. The existing `dataset-assertion.schema.json` and candidate graph remain research evidence stores. They are not application data.

## Files introduced

- `schemas/word-relationship-index.schema.json`: closed schema for the learner-facing projection.
- `data/word-relationship-index.json`: empty staging index. It deliberately contains zero relationships.
- `research/datasets/validate_word_relationship_index.py`: fail-closed structural and duplicate-identity validator.
- `research/datasets/test_validate_word_relationship_index.py`: validator tests, including per-source exact-scope rights matching.\n- `word-relationships.mjs` and `tests/word-relationships.test.mjs`: read-only WordCard lookup helpers and regression tests.

## Promotion rules

A relationship can enter the learner-facing projection only when all of the following are true:

1. It is a typed relation. Derivation, inflection, semantic relation and etymology remain separate.
2. Both endpoints have explicit English forms and Boku part-of-speech mappings. Sense IDs are retained when the source is sense-specific.
3. An editorial decision explicitly accepts the relation and records reviewer, timestamp, rationale and evidence reference.
4. A distribution-specific rights decision explicitly clears the source partition, including upstream dependencies and attribution.
5. Provenance preserves dataset/version, licence, attribution and lineage.
6. Every contributing source has its own rights decision matching the exact dataset, version, snapshot hash, source partition and transformation, for the selected output channel, distribution model, commercial-use status and jurisdiction. A clearance for one source or distribution cannot cover another.\n7. The resulting artifact passes this schema and validator.

No spelling-similarity inference, automatic acceptance, or conversion of legacy family groups into confirmed derivations is permitted. Inflections are not derivational family links.

## Current status and boundary

The research closeout reports 4,628,037 unique edges (3,973,513 candidate and 654,524 review-only), with zero human-accepted and zero human-rejected edges. The existing private review workflows retain lexical review material outside the public repository. Their automated tests establish process integrity, not linguistic approval or rights clearance.

Accordingly, this staging index is intentionally empty. This is not a failed import: it is the correct output while approval evidence is absent. The existing `vocabulary.json`, `word-families.json`, WordCard behavior, `main`, and live deployment are unchanged.

## Validation

Run:

```bash
python -m unittest research.datasets.test_validate_word_relationship_index -v
python research/datasets/validate_word_relationship_index.py --index data/word-relationship-index.json
```

This validator does not grant production authorization. Production release remains governed by the separate release-authorization process.
