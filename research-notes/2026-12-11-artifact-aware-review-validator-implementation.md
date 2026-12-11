# 2026-12-11: Artifact-aware review validator implementation note

## Added research-only validator

Added `scripts/validate_review_decisions.py`. It accepts:
- one exported directed graph JSON;
- one pinned artifact manifest;
- edge decision records;
- family-membership decision records;
- the two per-record JSON Schemas.

It validates Draft 2020-12 schemas and date-time formats, checks that the graph identifies itself as the review-only exporter, and compares each decision's artifact provenance against the selected manifest.

## Cross-record checks implemented

- Duplicate graph edge IDs and node IDs.
- Stale edge IDs and node IDs.
- Edge source/target node IDs, lemmas, and POS against the exact graph edge.
- Exact source-row set equality, preserving JSON value types.
- Edge source dataset hash and license against the pinned dataset manifest.
- Duplicate decision IDs and multiple active decisions for the same edge.
- Membership node lemma/POS and all anchor node IDs against graph nodes.
- Every membership accepted-edge reference must exist and have an independently accepted edge decision.
- Duplicate active family/node membership decisions.
- Fail-closed nonzero exit on any hard error.
- Deterministic JSON report with explicit `research_only=true` and `production_approved=false`.

The manifest shape expected by the validator is a flat artifact identity (branch, commit SHA, workflow run ID, artifact ID, filename, SHA-256) plus a `datasets` object keyed by each dataset name, whose values contain `version`, `sha256`, and `license`.

## Tests and workflow wiring

Added `tests/test_validate_review_decisions.py` with eight subprocess fixture tests covering a valid edge/membership pair, exact source-row mismatch, stale edge ID, artifact hash mismatch, membership referencing a pending edge, and stale anchor node, missing graph endpoints, and malformed decision records.

The existing research workflow's unittest discovery automatically includes the new test file. The validator was also added to the workflow's Python syntax-check command. The schema validator dependency remains pinned at `jsonschema==4.23.0`.

## Important limits

- A research workflow run will validate the new tests and syntax checks. Do not claim the new tests pass until that run completes.
- The validator consumes a manifest supplied by the caller. A future workflow step must produce that manifest from the actual downloaded artifact, recording the artifact ZIP hash and the exact source dataset metadata.
- Membership `family_id` is intentionally not forced to equal an exploratory graph cluster ID. Approved learner-facing family groups may be manually curated across multiple exploratory clusters. A separate reviewed-family registry and boundary contract will be needed to validate family IDs.
- Etymological evidence URLs and sense IDs are schema-checked for presence/format, but source-page content is not independently fetched or re-verified by this validator.
- This tool does not write to either decision ledger, alter the graph, create a production export, or approve production data.

## Scope

Research branch only. No production, `main`, WordCard, or live website changes.
