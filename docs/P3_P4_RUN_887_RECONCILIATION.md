# P3/P4 reconciliation against workflow run #887

**Status:** diagnostic research memo only.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Workflow:** #887, run ID `48585987610`  
**Artifact:** `16426052095`  
**Artifact input commit:** `5f0fd7c16b2cdd0e494b9a66257637a02088a2ad`  
**MorphyNet source SHA-256:** `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`

## Current partition

The run #887 OEWN 2025 overlay partitions the 188 cross-cluster proposals as follows:

| Tier | Definition in this snapshot | Count |
|---|---|---:|
| P1 | Both endpoints attested at the exact annotated POS | 30 |
| P2 | Exactly one endpoint attested at the exact annotated POS | 115 |
| P3 | Neither endpoint attested at exact POS, but both endpoints have concrete lemmas and explicit POS values; neither is a placeholder | 14 |
| P4 | At least one endpoint has unresolved lemma/POS information or is a placeholder | 29 |
| **Total** |  | **188** |

This replaces the older run #871 split of P1/P2/P3/P4 = 30/104/14/40. The P3 count happens to remain 14; the P4 count is now 29. Do not carry the old P4 inventory or old 54-case total forward as current.

P2 now has an individual evidence note for all 115 proposals in [the P2 independent etymology report](P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md). P3 now has individual notes for all 14 proposals in [the P3 independent etymology spot-check](P3_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md). These notes are not approvals or rejections.

## Source-row audit from the same run

| Verification status | Count |
|---|---:|
| Exact six-field MorphyNet source-row match | 150 |
| Normalized source-row match | 4 |
| POS-enrichment review | 18 |
| Generic-placeholder source unresolved | 16 |
| Source-row field mismatches | 0 |
| Unverified proposals | 0 |

The source-row audit verifies correspondence to the pinned source data. It does not validate the linguistic relationship. The 18 POS-enrichment cases and 16 placeholder cases retain their own audit statuses.

Across all 188 proposals, the artifact reports zero exact directed OEWN derivation-pair matches. Absence of an OEWN relation is not rejection evidence, especially for rare, technical, historical, or coined words.

## P3: both endpoints have concrete lemmas and explicit POS, neither exact-POS attested

| # | Exact recorded proposal | MorphyNet row | Diagnostic | OEWN source / target |
|---:|---|---:|---|---|
| 1 | `atwind#verb → betwynde#verb` | 89815 | surface-remainder mismatch review | not attested / not attested |
| 2 | `broadcast#adjective → cybercast#noun` | 57165 | surface-remainder mismatch review; source lemma has other-POS evidence | lemma attested at other POS / not attested |
| 3 | `Caucasus#noun → Transcaucasia#noun` | 49825 | near-base variant review; geographical naming requires historical evidence | not attested / not attested |
| 4 | `conserved#verb → cryoconserve#verb` | 173105 | near-base variant review; participial source may not be the immediate base | lemma attested at other POS / not attested |
| 5 | `Doppler#noun → isodop#noun` | 129366 | surface-remainder mismatch review; specialist technical evidence needed | not attested / not attested |
| 6 | `dritten#verb → bedirten#adjective` | 88303 | near-base variant review; historical/dialectal evidence needed | not attested / not attested |
| 7 | `ductal#adjective → panantigen#adjective` | 166319 | surface alignment unresolved; technical segmentation unverified | not attested / not attested |
| 8 | `epigenomic#adjective → pharmacoepigenome#noun` | 189864 | near-base variant review; technical combining-form and POS transition need evidence | not attested / not attested |
| 9 | `evaporated#verb → coevaporate#verb` | 171651 | near-base variant review; participial source may not be the immediate base | lemma attested at other POS / not attested |
| 10 | `existing#verb → non-referenceable#verb` | 206006 | surface-remainder mismatch review; source POS may be wrong | lemma attested at other POS / not attested |
| 11 | `graphene#noun → borophene#noun` | 126058 | surface-remainder mismatch review; specialist material-science coinage needs evidence | not attested / not attested |
| 12 | `occurence#noun → cooccurrence#noun` | 205859 | near-base variant review; preserve the source spelling exactly and check possible misspelling/variant | not attested / not attested |
| 13 | `springe#verb → besprenge#verb` | 15805 | near-base variant review; historical/dialectal status needs dated evidence | not attested / not attested |
| 14 | `translocon#noun → dislocon#noun` | 196813 | surface-remainder mismatch review; technical constituent analysis needed | not attested / not attested |

P3 does not mean “false.” It means the current general lexical overlay does not provide exact-POS endpoint attestation, while the proposal still has concrete lemma and POS values to investigate.

## P4: unresolved endpoint or POS information

| # | Exact recorded source → target | MorphyNet row | Diagnostic | OEWN source / target |
|---:|---|---:|---|---|
| 1 | `prefix#noun → asweat#adjective` | 195100 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 2 | `prefix#noun → befezzed#adjective` | 168483 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 3 | `prefix#noun → bering#verb` | 144408 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 4 | `prefix#noun → forehold#verb` | 82216 | raw source token `prefix` (POS N), generic placeholder; keep separate from the noun proposal below | unresolved placeholder / not attested |
| 5 | `prefix#noun → forehold#noun` | 82215 | raw source token `prefix` (POS N), generic placeholder; separate POS and source row from the verb proposal above | unresolved placeholder / not attested |
| 6 | `prefix#noun → heterodont#adjective` | 5162 | raw source token `prefix` (POS N), generic placeholder; target has POS ambiguity in source data | unresolved placeholder / not attested |
| 7 | `prefix#noun → megadiverse#adjective` | 107025 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 8 | `prefix#noun → petrodollar#noun` | 22085 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 9 | `prefix#noun → preformative#noun` | 102758 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 10 | `prefix#noun → telenursing#noun` | 105943 | raw source token `prefix` (POS N), generic placeholder; technical target does not reveal its lexical parent | unresolved placeholder / not attested |
| 11 | `prefix#noun → unforget#verb` | 148254 | raw source token `prefix` (POS N), a generic placeholder rather than a lexical base | unresolved placeholder / not attested |
| 12 | `afferentbaroafferent#unknown → baroafferent#adjective` | 181953 | literal unknown-POS source string; preserve raw TSV token, do not split heuristically | not attested / not attested |
| 13 | `allelictransallelic#unknown → transallelic#adjective` | 171994 | literal unknown-POS source string; upstream source-data anomaly review | not attested / not attested |
| 14 | `boratepolyborate#unknown → polyborate#noun` | 169712 | literal unknown-POS source string; technical chemistry source recovery needed | not attested / not attested |
| 15 | `clapbeclap#unknown → beclap#verb` | 89733 | literal unknown-POS source string; do not assume `clap` is the source without upstream evidence | not attested / not attested |
| 16 | `criticismautocriticism#unknown → autocriticism#noun` | 158397 | literal unknown-POS source string; preserve exact source spelling | not attested / not attested |
| 17 | `eruptiveaneruptive#unknown → aneruptive#adjective` | 202479 | literal unknown-POS source string; source tokenization unresolved | not attested / not attested |
| 18 | `finalsuperfinal#unknown → superfinal#noun` | 125847 | literal unknown-POS source string; source tokenization unresolved | not attested / not attested |
| 19 | `genotypeimmunogenotype#unknown → immunogenotype#noun` | 172143 | literal unknown-POS source string; specialist technical base unresolved | not attested / not attested |
| 20 | `meanbemean#unknown → bemean#verb` | 65873 | literal unknown-POS source string; do not infer `mean` as base without source verification | not attested / not attested |
| 21 | `metabolicphotometabolic#unknown → photometabolic#adjective` | 168150 | literal unknown-POS source string; technical combining-form segmentation unresolved | not attested / not attested |
| 22 | `midamid#unknown → amid#adjective` | 1858 | literal unknown-POS source string; do not reconstruct a base from spelling alone | not attested / not attested |
| 23 | `nuclideradionuclide#unknown → radionuclide#noun` | 9157 | literal unknown-POS source string; technical source recovery needed | not attested / not attested |
| 24 | `penguinlikeunpenguinlike#unknown → unpenguinlike#adjective` | 184587 | literal unknown-POS source string; possible playful formation cannot be assessed without the actual base | not attested / not attested |
| 25 | `regulatorymyoregulatory#unknown → myoregulatory#adjective` | 179279 | literal unknown-POS source string; medical combining-form segmentation unresolved | not attested / not attested |
| 26 | `roundaround#unknown → around#unknown` | 2790 | literal unknown-POS source and unresolved target placeholder | not attested / unresolved placeholder |
| 27 | `twain#adjective → atween#unknown` | 38805 | source lemma has other-POS evidence; target POS and historical/dialectal form unresolved | lemma attested at other POS / not attested |
| 28 | `twain#adjective → between#unknown` | 799 | source lemma has other-POS evidence; target is unresolved placeholder in this overlay | lemma attested at other POS / unresolved placeholder |
| 29 | `wayunderway#unknown → underway#noun` | 6242 | literal unknown-POS source string; target lemma is attested at another POS | not attested / lemma attested at other POS |

### P4 data-resolution breakdown

The detailed historical source-base audit and its run #887 tier reconciliation are documented in [P4 source-base reconstruction](P4_SOURCE_BASE_RECONSTRUCTION_REVIEW.md). All 16 current P4 concatenated-source anomalies now have individual candidate-base case studies in [P4 source-base case studies](P4_SOURCE_BASE_CASE_STUDIES.md). All 11 current P4 generic-prefix placeholders now have individual target-structure case studies in [P4 generic-placeholder case studies](P4_GENERIC_PLACEHOLDER_CASE_STUDIES.md), and both remaining known-source/unknown-target-POS cases have individual historical and POS notes in [P4 twain endpoint case studies](P4_TWAIN_POS_CASE_STUDIES.md). None of these reports repairs the raw source strings or approves any proposal.

- 11 proposals have the literal source lemma `prefix` with POS `N`, a generic placeholder rather than a lexical base. The raw upstream tokens are verified against the pinned TSV, but they do not identify lexical source lemmas.
- 16 proposals contain literal concatenated-looking source strings with raw MorphyNet POS codes `U/U` and no external lexical match. The target POS shown in the table is a resolved node POS from the review overlay when available, not the original TSV annotation. Preserve the exact raw source strings and `U/U` codes; treat them as source-data anomalies until checked against the original MorphyNet release. Do not split them into guessed words.
- The remaining two P4 cases involve known source lemmas with target POS/endpoint resolution problems (`twain → atween` and `twain → between`); both raw MorphyNet rows have POS codes `J/U`; the `roundaround → around` row is already included among the 16 unknown-source strings and also has an unresolved target placeholder. These flags overlap and must not be summed as mutually exclusive buckets.

## Recommended next steps

1. Recover the 11 generic-prefix source tokens from the original MorphyNet release and verify their exact row identity before any etymological assessment.
2. Audit the 16 unknown-POS source strings against the pinned TSV and upstream release. Preserve raw source strings, row numbers, and source hash; do not normalize or split them heuristically.
3. Resolve the explicit POS/placeholder issues in the two `twain` rows and the `roundaround → around` row using historical lexical sources.
4. The 14 P3 candidates now have individual evidence notes in the linked P3 report. Strengthen unresolved technical and specialist cases before any decision.
5. Keep the P3/P4 triage labels diagnostic only. They must not alter the human decision ledger, approval state, family graph, or learner-facing vocabulary.

## Decision and safety status

- Current run #887 partition: P1 30, P2 115, P3 14, P4 29.
- All 188 proposals remain pending.
- Approved: 0.
- Rejected: 0.
- Exact directed OEWN derivation-pair matches: 0.
- Human decision ledger: unchanged.
- Production families/edges: unchanged.
- Production application files and `main`: unchanged.

This document reconciles the current run's endpoint-resolution tiers only. It adds no linguistic approvals or rejections.
