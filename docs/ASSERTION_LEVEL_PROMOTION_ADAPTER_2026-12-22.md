# Assertion-level review promotion adapter

**Branch:** `development/typed-relationship-staging-2026-12-22`

This adapter connects normalized dataset assertions to the typed staging index, but only when an assertion-specific human decision and an exact-scope rights decision are both supplied.

## Why this is separate from the older family CSV

The legacy family-review format identifies a `family_base` and `candidate_word`, and records a decision such as `accept_derivational`. It does not carry the normalized `assertion_id`, pinned source-record hash, or full distribution rights scope. It therefore cannot safely be treated as an assertion-level approval. It remains valid review evidence for its original workflow, but it is not a direct import file for this projection.

## Input contract

Three JSONL inputs are required:

- normalized assertion rows from `normalize_dataset_assertions.py`;
- explicit decision rows keyed by `assertion_id`, with `decision_id`, `status`, reviewer, ISO-8601 timestamp, rationale, evidence references and source partition;
- rights rows keyed by exact dataset/version/snapshot/partition/transformation plus output channel, distribution model, commercial-use flag and jurisdiction.

The adapter rejects duplicate decisions, unknown assertion references, unsupported assertion kinds, missing English endpoints/POS, missing source hashes, missing evidence, and any rights mismatch. Non-accepted decisions are counted but never emitted. It currently promotes only derivation, inflection and semantic-relation assertions. Family candidates, etymology, definitions and segmentation need their own explicit typed mapping and review contract; they are not guessed.

Output is always `staging_only` with `production_authorized=false`. It does not update vocabulary, legacy family data, WordCard UI, `main`, or deployment.

## Run

```bash
python -m unittest research.datasets.test_promote_reviewed_assertions -v
python research.datasets/promote_reviewed_assertions.py --assertions assertions.jsonl --decisions decisions.jsonl --rights rights.jsonl --output data/word-relationship-index.json --output-channel web_application --distribution-model noncommercial --commercial-use no --jurisdiction SA
```

The generated index should then be checked with `research/datasets/validate_word_relationship_index.py`.
