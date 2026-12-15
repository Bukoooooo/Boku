# Private-source human review protocol

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Pinned source snapshot: `Gwizdo/Boku-Datasets@7251b0194967b607fb8126efce2d09b7c068e7ca`

## Purpose and privacy boundary

This protocol describes how a qualified reviewer can resolve the locator/hash-only queues without publishing private lexical payloads. Public research artifacts must remain aggregate-only or locator/hash-only. Reviewers must inspect source rows in the private source repository at the pinned revision and must not copy raw words, definitions, clues, or segmentation payloads into public Boku documentation, issues, logs, or commits.

A source hash is an identity check, not evidence that a row is correct. A schema-valid assertion is not a linguistically verified fact. A queue item may be a valid alternative, a duplicate, a missing join, a source inconsistency, or a genuine error.

## Required review record

For every reviewed item or explicitly reviewed group, record:

- dataset ID and pinned version/revision;
- source file, row locator and source-record hash;
- review category/reason code;
- disposition: `accepted`, `rejected`, `needs_more_evidence`, or `not_applicable`;
- concise rationale referencing the source evidence without copying private lexical payloads;
- reviewer role, stable pseudonymous reviewer reference and review date; do not store a real name, email or direct personal identifier in the decision file.
- any policy or taxonomy decision used;
- whether the decision affects only the research candidate or is proposed for product use.

Do not overwrite source rows. Preserve original locators, hashes, licence IDs, attribution IDs and lineage groups. If several source rows are reviewed together, record each row locator separately.

## Review sequence by queue

### 1. Linguabase definitions and duplicate payloads

- Inspect all rows in a duplicate word-key group before deciding whether they are repeated copies, alternate definitions or distinct senses.
- Exact repeated payloads may be grouped for presentation only if every source locator and provenance record is retained.
- Multiple distinct definitions without source sense IDs remain `needs_more_evidence` unless an editorial policy and reliable sense evidence resolve them.
- Never select the first row, average or maximize scores, or union ranked association lists.

### 2. Linguabase semantic relations and sense joins

- Review duplicate word, word-axis and word-sense keys as source-row groups.
- Resolve duplicate sense inventories before deciding whether a sense-association label is a true mismatch.
- Keep all non-empty ambiguous joins as `insufficient_evidence` until a source-aware resolution is documented.
- Treat association rank and antonym strength as source model estimates, not objective confidence.
- Do not infer symmetry for association relations or convert topic-level opposite pools into lexical antonym edges.

### 3. Linguabase clues and group resources

- Review clue bundles for relevance, copyright/quotation restrictions, sensitive content, audience age suitability and model-rating reliability.
- Empty clue fields must remain empty; do not fabricate replacements.
- Treat `G`, `PG`, `PG-13`, `R`, `X`, `NR`, sensitivity and recommendation metadata as screening inputs, not approval.
- Group resources remain group resources. Do not turn category, topic, category-antonym or opposite-topic membership into derivation, inflection or lexical family edges.
- A zero structural queue means the parser/count checks passed, not that content is approved.

### 4. Etymology-DB

- Preserve exact upstream relation labels, endpoint languages, direction, term IDs and nested group tags.
- Do not infer missing IDs from spelling similarity or guess an English subject record for a related endpoint.
- Keep the 112 unresolved in-scope endpoint-ID cases and broader 9,319-item endpoint queue unresolved until source evidence is found.
- Do not reinterpret historical etymology as modern derivation. Keep `has_prefix_with_root` ambiguous unless upstream semantics are clarified.

### 5. MorphyNet, UniMorph and Fixie

- Review directed base/derived pairs with both endpoint POS values and affix/class evidence.
- Treat UniMorph derivation reformat and Fixie derivational segmentation as shared-lineage evidence, not independent votes.
- Do not convert ambiguous affix classes to derivations or inflections without source support.
- Keep multi-analysis pairs and class conflicts as alternatives until an explicit morphology policy resolves them.

### 6. Fixie and MorphoSeg segmentations

- Compare surface segmentation, underlying/original segmentation and segment-role labels separately.
- Preserve multiple valid analyses. Do not choose a single segmentation by frequency alone.
- Record missing role labels, role conflicts, unresolved alignments and length mismatches individually.
- Keep the historical MorphoSeg `val` file separate from canonical train/validation/test splits pending an owner decision about its legacy role.

## Licence and distribution review

Rights review is a separate gate from linguistic/content review. A qualified rights reviewer should assess the actual intended Boku distribution model before any source-derived data is published.

- Keep CC BY-SA 3.0 partitions identifiable and preserve attribution, licence links and change notices.
- Keep CatVar OSL 1.1 material isolated from public export until its applicability and compatibility are reviewed.
- Keep Etymology-DB data CC BY-SA 3.0 separate from its Apache 2.0 parser code.
- Confirm the Dropbox-origin Simple English Dictionary corpus rights; repository-level MIT notices do not independently clear the underlying corpus.
- Preserve the WordNet 3.1 data identification and Princeton's published WordNet 3.0 license text. Princeton states that this license text is supplied with any downloaded WordNet version, including the reviewed 3.1 package. This narrows the apparent version mismatch; qualified review of attribution and notice treatment under the selected Boku distribution model remains open. See the WordNet evidence refresh in `docs/DATASET_DISTRIBUTION_MODEL_DECISION_BRIEF_2026-12-13.md`.
- Do not add a Boku application-code licence without the owner's explicit choice.

## Private batch preparation

Use `research/datasets/prepare_private_review_batches.py` to split a local queue export into deterministic, reason-homogeneous batches of at most 50 records. It exports only an allowlisted set of dataset/version/file/locator/hash/status/tier/batch metadata; arbitrary fields are discarded, and the aggregate manifest contains no locators or hashes. Keep both the source queue and generated batches inside the controlled private review environment. The focused tests passed in [workflow 49082184572](https://github.com/Bukoooooo/Boku/actions/runs/49082184572), with 19 tests covering bounded deterministic batches, duplicate source-row locators even when hashes differ, strict status/reason metadata, duplicate JSON keys, payload allowlisting, and atomic output cleanup. See `docs/PRIVATE_REVIEW_BATCH_PREPARATION_2026-12-13.md` for usage and limitations.

Before handing any generated batch set to a reviewer, run `research/datasets/verify_private_review_batches.py` against the complete output directory and provide `--source-queue` pointing to the original private queue. This checks the manifest, exact file inventory, allowlisted fields, hashes, group homogeneity, canonical ordering, deterministic IDs, unique source-row identities across batches and aggregate counts. Crucially, it also reconciles every prepared locator/hash/reason/status/tier and dataset/file/version field against the original queue, catching missing, extra, altered or stale batch rows. It emits aggregate-only results. Its dedicated CI workflow [49084663864](https://github.com/Bukoooooo/Boku/actions/runs/49084663864) passed the original twelve tests, and the follow-up malformed-metadata hardening workflow [49127560953](https://github.com/Bukoooooo/Boku/actions/runs/49127560953) passed all fifteen tests. The follow-up adds explicit rejection of non-string statuses, non-string source hashes and malformed descriptor metadata. The initial test attempt failed because two new test fixtures wrote a literal escaped newline; the fixture was corrected and the final run passed. This is a structural integrity gate only, not linguistic approval or rights clearance. See `docs/PRIVATE_REVIEW_BATCH_INTEGRITY_2026-12-13.md`.

## Decision-record schema and validation

Human decisions should be recorded in a private JSONL file using `schemas/human-review-decision.schema.json`. The schema is strict: unexpected properties are rejected, including fields that could carry raw words, definitions, clues or other source payloads. Each decision records the dataset/version, source file, stable row locator, SHA-256 source-record hash, one of the four allowed dispositions, reason code, reviewer role, pseudonymous reviewer reference, rationale, evidence reference, UTC review timestamp and policy version.

When the original private queue is available, validate against it as well using `--source-queue path/to/original-queue.json` (and the same `--dataset-id` / `--dataset-version` fallbacks, if any, used during batch preparation). This requires every decision to match an exact queued dataset/version/file/locator/hash tuple; the validator reports only aggregate match counts. It prevents fabricated or stale decision references, but does not establish whether the human rationale or disposition is correct.

Validate the private file with:

```bash
python research/datasets/validate_private_review_decisions.py path/to/private-decisions.jsonl --summary path/to/aggregate-summary.json
```

The input JSONL must remain in the controlled private review environment and must never be committed or uploaded. The validator writes only aggregate status/reason/dataset counts and explicit privacy flags; it does not output individual locators, hashes, rationales or source payloads. Duplicate decisions for the same dataset/version/file/row locator under the same policy version are rejected even if a later record supplies a different source hash. The hash is evidence that the reviewed source row matches the pinned record, not part of the row's identity; a changed hash must not create a second independent decision for the same locator. The validator and schema have a dedicated passing CI workflow: `.github/workflows/private-review-decision-tests.yml` (latest run [49127750860](https://github.com/Bukoooooo/Boku/actions/runs/49127750860), success; **23 tests** cover UTC-only timestamp validation, malformed-input privacy checks, duplicate JSON-key rejection including nested objects, aggregate-only CLI output, protection against direct-path and hard-link overwrites of private inputs, refusal to overwrite existing or symlinked summary outputs, duplicate decisions for the same row locator even when the supplied source hash changes, optional exact source-queue matching, summary-output collisions with the original source queue, required pseudonymous reviewer references, and clean rejection of malformed or non-object JSON Schemas before processing decisions). Summary publication now stages a temporary file and atomically links it into place, failing if a destination appears concurrently.
## Safe publication of review results

Public research documents may publish aggregate counts, status totals, reason codes and source revision identifiers. They must not include raw private forms, definitions, clue text, segmentation strings, source payloads, or reversible encodings of those values.

Every accepted or rejected decision must remain traceable to the original source row and reviewer rationale. A decision in the research register does not authorize a production import. Production packaging, merge, deployment and live dictionary changes require separate explicit owner authorization.

## Related registers and evidence

- `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`
- `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`
- `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`
- `docs/DATASET_RESEARCH_COMPLETION_CRITERIA_2026-12-13.md`

## Cross-source relation grouping key (2026-12-14)

For relation-pair review queues flattened into source-row records, `review_group_hash` is an optional private linkage key. It allows reviewers to associate the MorphyNet, UniMorph and Fixie source rows belonging to the same pair without copying word forms into the queue. The key is a hash of normalized lexical endpoints and may be guessable; it is not anonymization. Keep it only in private review queues/batch files, never in public reports or manifests. Reviewers must still inspect the original source rows and record decisions separately; the hash is not evidence of linguistic correctness.

## Verified derivation queue readiness (2026-12-14)

The MorphyNet/UniMorph/Fixie relation review queue has passed actual-artifact flattening, batching and integrity verification in [run 49184143915](https://github.com/Bukoooooo/Boku/actions/runs/49184143915). It yields 11,378 unique source-row records across 233 batches, preserving cross-source group linkage. This means the review queue is structurally ready for a qualified reviewer. It does not mean review has started or that any relation has been accepted. The runner deleted its temporary batch files; an authorized reviewer must regenerate and retain them privately for actual review.


## Source snapshot descriptor binding update (2026-12-15)

Every human decision record and private review-batch item must now include `source_snapshot_sha256`. This is the SHA-256 of canonical JSON containing the pinned top-level source snapshot descriptor and the exact dataset entry from the source manifest. It is a manifest-descriptor identity, not a raw file or row hash. The decision validator includes it in exact source-row queue matching and duplicate-decision identity. Rights mappings also require the digest to match the rights decision scope. Review queues/batches prepared before this field was introduced are stale and must be regenerated from the current normalized source outputs before reviewers enter decisions. No decisions should be copied forward from old packets without exact snapshot matching.
