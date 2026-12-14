# Etymology-DB-only curated-family leads: preliminary triage

Date: 2026-12-14  
Research branch: `research/dataset-integration-2026-12-12`  
Evidence checkpoint: [Etymology-DB/Linguabase audit run 49211000818](https://github.com/Bukoooooo/Boku/actions/runs/49211000818)

## Scope

The compact single-token review template contains 65 Etymology-DB-only candidate/anchor pairs connected to existing curated Boku family bases:
- 64 are new relation candidates.
- 1 is an existing Boku word requiring family-link review.
- All 65 use the raw Etymology-DB relation label `has_prefix_with_root`; the broader source-only pair queue also has other relation labels, but they did not survive this curated-family/single-token filter.
- 7/65 candidate rows match Linguabase core v1.1.
- 3 candidate forms have OEWN headwords, but Etymology-DB supplies no POS, so OEWN POS cannot be compared with the source. No direct OEWN derivation-pair evidence was established for these Etymology-DB-only rows.

The label `has_prefix_with_root` must be preserved as published. The upstream parser's naming/structure does not reliably tell us whether every case is a prefix-root or suffix-root analysis. Do not infer an exact affix from the relation label alone.

## The 7 Linguabase-core matches

| Candidate | Boku status | Anchor → family base | OEWN headword/POS | Linguabase score/rank | Preliminary review focus |
|---|---|---|---|---|---|
| `counteractive` | New relation candidate | active → act | Headword; adjective | 0.823992 / 340,746 | Plausible adjective connected to counteracting. Check immediate formation and sense; OEWN headword presence is lexical attestation only, not relation proof. |
| `inactivate` | New relation candidate | activate → act | Headword; verb | 0.751312 / 473,824 | Plausible prefixal verb meaning to make inactive. Verify the exact base/path and usage before linking. |
| `differential` | Already in Boku | different → differ | Headword; adjective and noun | 0.954012 / 85,865 | Existing headword, so only review the family link. Keep mathematical and general senses distinct. |
| `interactivity` | New relation candidate | activity → act | No OEWN headword | 0.887906 / 220,414 | Plausible noun connected to interactive/activity, but requires independent POS and usage verification. |
| `comfortability` | New relation candidate | comfortable → comfort | No OEWN headword | 0.796965 / 390,494 | Attested in Linguabase core but uncommon. Check whether it is standard contemporary English and whether `comfort` or `comfortableness` is preferred. |
| `diff` | New relation candidate | differ → differ | No OEWN headword | 0.639086 / 676,179 | Likely abbreviation/clipping in common usage, not a straightforward derivational family member. Review separately; do not treat core presence as approval. |
| `macromanagement` | New relation candidate | management → manage | No OEWN headword | 0.788257 / 406,452 | Compound/prefixal technical term. Keep in compound review rather than silently flattening it into a simple suffix family. |

## Remaining 58 candidates

The other 58 candidate rows do not match Linguabase core. This does not prove they are invalid, but it provides no familiarity support from this dataset. Combined with the absence of OEWN headwords for most candidates and the absence of candidate POS in Etymology-DB, these should remain deferred until a reviewer can establish:
1. standard contemporary English lexical status;
2. candidate POS and a credible dictionary/usage source;
3. the immediate morphological base and direction;
4. whether the relationship is derivation, compounding, borrowing, clipping, or another word-formation process;
5. whether the candidate is appropriate for Boku's intended vocabulary.

## Interpretation limits

- Linguabase core presence/familiarity is a weak editorial signal, not proof of correctness, commonness, POS, derivation, or learner suitability.
- OEWN headword presence is lexical attestation only. No direct OEWN relation corroborates these Etymology-DB-only edges.
- Etymology-DB parses Wiktionary etymology templates and shares Wiktionary lineage with MorphyNet; source-only means absent from the compared MorphyNet pair set, not independently verified.
- The 65 rows are research leads, not accepted family members. No human decisions were entered and no production data was changed.

## Provenance

Etymology-DB data: CC BY-SA 3.0, pinned `2023-12` snapshot. Linguabase core: CC0 1.0, v1.1 November 2026. Preserve source attribution and the Etymology-DB share-alike obligation for adapted data. The detailed evidence, source metadata, and sense context remain in the workflow artifact.
