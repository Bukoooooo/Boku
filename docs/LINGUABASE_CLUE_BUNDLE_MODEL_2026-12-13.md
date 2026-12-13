# Linguabase clue-bundle normalization contract

Date: 2026-12-13  
Source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Status: research-only; audience review required before display.

## Scope

`research/datasets/normalize_linguabase_clue_bundles.py` converts the core and full Linguabase clue tables into the separate `schemas/clue-bundle.schema.json` model. It preserves one bundle per source row, keyed by the exact source row locator and hash. Duplicate (word, meaning) rows are never collapsed or selected.

The verified 26 source fields are:

`clue_W1`, `clue_W2`, `clue_W3`, `clue_W4`, `clue_W5`, `clue_SYN`, `clue_DEF`, `clue_CAT`, `clue_FUN`, `clue_ASS`, `clue_PRO`, `clue_CON`, `clue_FIG`, `clue_EX`, `clue_ACT`, `clue_NEG`, `clue_SIT`, `clue_LOC`, `clue_SND`, `clue_OBV`, `clue_L1`, `clue_L2`, `clue_L3`, `clue_E1`, `clue_E2`, `clue_E3`.

The names are checked against the pinned source table schema before normalization.

## Preservation and validation

- Preserve word, meaning, senses, sense_words and all 26 clue cells.
- Preserve each raw clue value, parse trailing asterisk recommendation markers into `recommendation_stars`, and store a cleaned display-text candidate separately. The raw marker remains in `raw_value`.
- Treat null, blank and N/A as unusable, not as missing data to be fabricated.
- Flag long clues (>200 characters or >8 words), duplicate clue text within one row, unexpected recommendation markers, duplicate (word, meaning) keys and rows with no usable clue.
- Do not infer sense identities from the clue text or merge duplicate meaning rows.
- Every bundle is `needs_review`, `automatic_approval=false`, and `audience_review_status=pending`. A row that has no structural warning is still not approved for learner display.
- Source revision, file, row locator/hash, CC0 licence, attribution and lineage remain attached.

## Privacy and release controls

Clue text may include long excerpts, sensitive material or content unsuitable for some learners. The optional JSONL output therefore contains lexical and clue text and is written only to a local runner file. The workflow removes that file before uploading artifacts. Published artifacts contain aggregate counts and a locator/hash-only review queue, never clue text, meanings or lexical forms.

The source's quality and recommendation markers are not proof of linguistic accuracy, copyright clearance, age suitability or learner value. A separate audience/content policy and human content review remain mandatory. No clue bundle is imported into Boku's learner-facing app by this adapter.

## Verified private normalization checkpoint

Run `49059699482` passed with zero schema failures. It emitted 27,081 core and 33,016 full Boku-target bundles. The aggregate-only artifact reports 1,528 core and 5,952 full duplicate word/meaning keys; 23 core and 41 full rows have no usable clue. Its locator/hash-only review queue contains 17,176 items. All 60,097 emitted bundles remain needs-review and audience-pending. The local clue JSONL was deleted before artifact upload.


## Preview verification

The corrected adapter passed in run `49059699482`: 27,081 core and 33,016 full Boku-target bundles, zero schema failures, and 17,176 locator/hash-only review items. All emitted bundles remain `needs_review` and audience-review pending. The public artifact contains no raw clue text, meanings or lexical forms; the runner-local clue JSONL was removed before upload.
