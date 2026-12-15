# Private human-review decision intake guide

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: workflow is implemented and CI-tested; no human decision ledger has been submitted or processed.

## Purpose

Use the manual-only GitHub Actions workflow `Validate private human review decisions` to validate a submitted decision ledger against the exact private source-row queue it claims to review. The workflow is read-only against Hugging Face. It does not create branches, upload files, approve records, build a candidate package or authorize production.

## Private Hugging Face file layout

The decision ledger must be JSON Lines (one JSON decision object per non-empty line) stored beneath:

- `review-decisions/<review-task>/decisions.jsonl`

The original source queue used to create the review packet must be stored beneath:

- `review-queues/<review-task>/source-queue.json`, or
- `review-queues/<review-task>/source-queue.jsonl`

Both files may be on different private branches. Branch names must use the `research/<lowercase-hyphenated-name>` form. File paths are validated before download; absolute paths, parent traversal and unsupported file types are rejected.

## Decision record requirements

Every JSONL line must conform to `schemas/human-review-decision.schema.json`. In particular, each record identifies the exact dataset ID/version, source partition, source-row locator, source-row SHA-256, pinned source snapshot digest, and normalization transformation ID. The reviewer supplies a pseudonymous `reviewer_ref`, a valid reviewer role, one of the four dispositions (`accepted`, `rejected`, `needs_more_evidence`, `not_applicable`), a reason code, rationale, private evidence reference and UTC timestamp.

Do not put real names, email addresses, passwords, public URLs to private evidence, raw lexical payloads or raw source text into the decision ledger. Keep evidence references private and use only pseudonymous reviewer references.

## Running the workflow

1. Open the repository's Actions tab.
2. Select **Validate private human review decisions**.
3. Choose **Run workflow** on the research branch.
4. Enter the private decision branch and path, then the source-queue branch and path.
5. Run the workflow and inspect the aggregate validation summary artifact.

The workflow resolves each branch to a commit SHA before downloading the corresponding file. It then invokes `research/datasets/validate_private_review_decisions.py` with the original queue and pinned source manifest. A decision must match an exact queue row; duplicate decision identities for the same row, reviewer role and policy version are rejected.

## Output and privacy

Only `aggregate-summary.json` is eligible for a seven-day GitHub Actions artifact. It reports aggregate counts and error categories, not decision records, source locators, row hashes, reviewer references or source payloads. The workflow suppresses download progress output and genericizes private download errors to avoid echoing branch and file inputs into public logs. Runner-local decision files, source queue files and the Hugging Face cache are removed by an unconditional cleanup step.

The workflow has read-only repository permissions and contains no Hugging Face upload operation. It has not been manually run. No human decisions have been submitted or validated.

## What a successful validation does not mean

A schema-valid decision is not automatically a rights clearance or a Boku content approval. The decision must still be made by the appropriate qualified reviewer. Rights, lineage, linguistic correctness, audience suitability and project-owner approval remain separate. A validated ledger alone cannot populate the production owner allowlist or authorize a public export.
