# Etymology-DB identifier integrity and diacritic mismatch audit

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Scope: public upstream implementation and issue evidence relevant to the Etymology-DB endpoint/ID review queue. No private source rows were accessed and no identifiers were repaired.

## Verified identifier construction

At the pinned upstream commit `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`, `elements.py` defines identifiers as follows:

1. Join the language string and exact term string with a literal caret (`^`).
2. Compute UUID version 5 using `uuid.NAMESPACE_OID`.
3. Base64-url encode the 16 UUID bytes and remove trailing padding.

The source code does not normalize Unicode, remove diacritics, case-fold, or normalize whitespace before hashing. The related-language path expands a language code to the full language label before computing the related-term ID.

Pinned implementation:
- https://raw.githubusercontent.com/droher/etymology-db/35bf42b83b5911e7778e3ed0d0837dc9d12537f9/elements.py

## Upstream-confirmed failure mode

Upstream issue #15, opened 2025-09-02 and still open when checked on 2026-12-15, documents a concrete orphan-reference case involving Latin `ēloquor` versus the Wiktionary lemma/title `eloquor`. The exact-diacritic spelling produces a different UUID from the spelling without the macron. Rows can therefore reference an ID for which no corresponding `term_id` row exists in the export, even though a visually related undiacritic spelling is present.

The issue author's example demonstrates that removing the diacritic yields the hash for `Latin, eloquor`; it is a user-proposed client workaround, not an upstream correction or a general safe normalization rule.

Upstream evidence:
- Issue: https://github.com/droher/etymology-db/issues/15
- Comment with reproducible UUID example: https://github.com/droher/etymology-db/issues/15#issuecomment-3243640442

## Impact on Boku's existing queue

The existing Etymology-DB audit reports 2,189 absent/inconsistent related-term IDs within its 9,319-row endpoint/ID review queue. The upstream issue establishes diacritic-sensitive hashing as a real possible cause for some missing target IDs. It does **not** establish how many of Boku's 2,189 cases have that cause, and it does not explain the remaining endpoint gaps.

The queue must therefore distinguish:
- exact ID resolves to an exact source term row;
- exact ID does not resolve, but a same-language term with a Unicode-diacritic-stripped spelling exists;
- exact ID does not resolve, but a case/spacing/punctuation variant exists;
- no plausible same-language surface candidate exists;
- conflicting candidate surfaces or IDs exist.

These are diagnostic buckets only. A stripped-diacritic match must never be silently substituted for the exact ID. Diacritics can be linguistically meaningful, and even a matching stripped form may identify the wrong lemma, language entry, sense, or historical form. Hash reconstruction is only a consistency check when the exact source term and language string are known.

## Required safe handling

For each orphan reference, retain the original ID and source row unchanged. Recompute the expected ID only from the exact source language and exact source term under the pinned upstream algorithm. If that fails, classify the orphan; do not repair by deleting diacritics, fuzzy matching, string similarity, or guessing. A reviewer may inspect the corresponding Wiktionary entry and revision and record a separately justified relation disposition. Keep all such rows review-only until that review is complete.

## Decision and safety state

- This finding narrows the investigation path for LEX-01 but does not close any of its 2,189 cases.
- No private data was accessed, printed, or exported.
- No row or ID was changed or approved.
- No production file, `main`, or live site was modified.
