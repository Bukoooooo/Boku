# Private relation review packet publication runbook

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Workflow: `.github/workflows/private-review-batch-publish.yml`

## Purpose

The relation-review queue has passed a runner-local preflight. This workflow provides an explicit, opt-in way to persist the verified locator/hash-only batches in the private Hugging Face dataset repository so authorized reviewers can access them.

**No packet has been uploaded by adding this workflow.** The workflow is manual-only and its publication input defaults to false.

## What the workflow does

1. Downloads the pinned relation-lineage audit artifact from the recorded GitHub Actions run.
2. Resolves the current commit of the private Hugging Face review-queue branch, then downloads the queue by that exact commit SHA.
3. Flattens the relation-pair audit into source-row review records.
4. Creates batches of at most 50 records and verifies them against the original queue, pinned source snapshot digests, pinned dataset versions and the canonical transformation ID.
5. If publication is explicitly selected, creates a new private Hugging Face branch for that GitHub run, uploads the packet, checks the remote file inventory and downloads every uploaded file again to verify its SHA-256.
6. Deletes runner-local queue, batch and upload staging directories regardless of success or failure.

The upload contains the batch manifest, batch JSONL files, packet metadata and a README. It does **not** upload the original relation queue, lineage artifact, lexical forms, definitions or raw source payloads.

## How to publish

1. Open the Boku repository's **Actions** tab.
2. Select **Publish private relation review batches**.
3. Choose **Run workflow** on `research/dataset-integration-2026-12-12`.
4. Set `publish_private_batches` to **true** only when the private Hugging Face token is authorized to write to `Gwizdo/Boku-Datasets`.
5. Run the workflow and wait for the remote byte-verification step to finish.

If the input remains false, the workflow runs the same preflight and cleanup but performs no Hugging Face write. If the token is read-only, publication will fail without changing Boku's public repository or production application.

## Where the packet goes

The workflow creates a private branch named:

`research/relation-review-batches-2026-12-15-run-<GitHub run ID>`

Within that branch, the packet is stored at:

`review-batches/relation-lineage-2026-12-15/`

The private `packet-metadata.json` records the exact Hugging Face queue commit, source-manifest snapshot revision, transformation ID and aggregate counts. The public GitHub Actions log reports only aggregate counts and the private branch name, not row locators, row hashes or the private queue commit SHA.

## Privacy and decision boundaries

The batch contains source-row locators, source-record hashes, snapshot digests, transformation IDs, reason buckets and review-group hashes. These are linkage identifiers, **not anonymization**. Keep the packet in the private repository and share it only with authorized reviewers.

Review decisions must be recorded separately using the current `schemas/human-review-decision.schema.json`. Every decision must match the exact dataset, version, source partition, row locator, row hash, snapshot digest and transformation ID. Use pseudonymous reviewer references. No automatic acceptance or rejection is performed.

Publishing the packet does not constitute linguistic acceptance, audience approval, rights clearance, product-owner approval, candidate release approval or production authorization. No source is cleared by this workflow.
