# P3/P4 split-boundary review: unattested endpoints and unresolved source nodes

**Status:** diagnostic research memo only.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** historical workflow artifact from run #871, artifact `16408056031`; superseded for current tier counts by run #887.  
**Historical scope:** 54 remaining cross-cluster proposals in run #871: 14 P3 and 40 P4.

> **Snapshot status (2026-12-11):** This memo records the older run #871 partition of 14 P3 + 40 P4 proposals (54 total). It is **superseded for current tier counts** by workflow #887. The newer overlay partitions all 188 proposals into 30 P1 (both endpoints exact-POS attested), 115 P2 (exactly one endpoint exact-POS attested), and 43 proposals with neither endpoint exact-POS attested. The current 43-case remainder has not yet been repartitioned into P3 versus P4 in this memo. Do not use the old 14/40 split or its “188/188 reviewed” summary as current batch accounting. The individual P3/P4 observations below remain useful historical leads, but their membership and source-row diagnostics require reconciliation against run #887. The current authoritative 43-case inventory is [P3/P4 reconciliation against run #887](P3_P4_RUN_887_RECONCILIATION.md).

## What these tiers mean

- **P3 (14):** neither endpoint is attested by OEWN at the exact annotated POS. Some endpoints do have other-POS entries, but that does not validate the source POS or the proposed relation.
- **P4 (40):** at least one endpoint lemma or POS is unresolved, or a generic non-lexical placeholder is used. P4 is an endpoint-resolution queue, not a linguistic review queue.

Across these 54 records, the MorphyNet source-row audit reports 18 exact row matches, 2 normalized matches, 18 POS-enrichment reviews, and 16 unresolved generic-placeholder source rows. There are no substantive field mismatches and no unverified rows. POS enrichment means the TSV has POS U while the proposal resolves it to a specific POS; it is not an exact source-POS match. This verifies provenance correspondence only. All 54 proposals remain pending and none has an exact directed OEWN pair match.

## Source-row audit profile

| Verification status | Count |
|---|---:|
| Exact source-row match | 18 |
| Normalized source-row match | 2 |
| POS-enrichment review | 18 |
| Generic-placeholder source unresolved | 16 |
| Field mismatches | 0 |
| Unverified | 0 |

## P3: both endpoints lack exact-POS OEWN attestation

| # | Candidate edge | Source row | Diagnostic observation |
|---:|---|---:|---|
| 1 | `ductal#adj → panantigen#adj` (`para-`) | 166319 | Neither endpoint found in SCOWL/OEWN; proposed remainder does not align. Technical terminology needs a specialist source and exact segmentation. |
| 2 | `broadcast#adj → cybercast#noun` (`cyber-`) | 57165 | `broadcast` is attested as noun/verb, not adjective; `cybercast` is unattested. POS mismatch and coined-compound risk. |
| 3 | `Caucasus#noun → Transcaucasia#noun` (`trans-`) | 49825 | Both endpoints have noun evidence, but exact target segmentation and historical naming relation need verification. Geography/name formation is not automatically ordinary derivation. |
| 4 | `existing#verb → non-referenceable#verb` (`non-`) | 206006 | `existing` is attested as adjective, not verb; target is unattested. Likely POS or lemma-resolution issue. |
| 5 | `conserved#verb → cryoconserve#verb` (`cryo-`) | 173105 | `conserved` is attested as adjective, not verb; target is unattested. Check whether the intended base is `conserve`, not the participial form. |
| 6 | `dritten#verb → bedirten#adj` (`be-`) | 88303 | Both forms unattested in general lexical resources; historical/dialectal status and source-specific evidence required. |
| 7 | `translocon#noun → dislocon#noun` (`dis-`) | 196813 | Neither endpoint externally attested; technical constituent analysis required. Similar endings alone are not proof of a shared base. |
| 8 | `Doppler#noun → isodop#noun` (`iso-`) | 129366 | Source has a noun entry, target is unattested. Verify technical term and whether `isodop` is formed from `Doppler` or another technical element. |
| 9 | `evaporated#verb → coevaporate#verb` (`co-`) | 171651 | `evaporated` is attested as adjective, not verb; target unattested. Check whether the true base is `evaporate`. |
| 10 | `epigenomic#adj → pharmacoepigenome#noun` (`pharmaco-`) | 189864 | Neither endpoint attested; likely technical combining-form construction, with POS transition and base segmentation unresolved. |
| 11 | `graphene#noun → borophene#noun` (`boro-`) | 126058 | Neither endpoint attested by these general resources. Technical coinage/analogy risk; verify specialist nomenclature and whether `-phene` is the shared constituent. |
| 12 | `occurence#noun → cooccurrence#noun` (`co-`) | 205859 | Source spelling `occurence` is nonstandard relative to `occurrence`; target spelling is valid-looking but both lack attestation here. Preserve source spelling and flag possible source typo/variant rather than silently correcting it. |
| 13 | `springe#verb → besprenge#verb` (`be-`) | 15805 | Both forms unattested in the checked resources; archaic/dialectal status and source etymology need specialist confirmation. |
| 14 | `atwind#verb → betwynde#verb` (`be-`) | 89815 | Both forms unattested; likely historical/dialectal spelling territory. Require dated dictionary or historical corpus evidence. |

## P4: unresolved lemma/POS endpoints

P4 records with a generic source placeholder do not contain a lexical source lemma to review. The target may be a valid word, but no parent-child relation can be evaluated until the original source endpoint is recovered. A placeholder must never be treated as a word or imported into a family.

| # | Recorded source → target | Source row | Resolution issue / review direction |
|---:|---|---:|---|
| 15 | `afferentbaroafferent#unknown → baroafferent#adj` (`baro-`) | 181953 | The pinned TSV literally records `afferentbaroafferent` as the source lemma with POS U. This is an upstream lexical/source-data anomaly, not a proven parser concatenation. Verify against the original MorphyNet release and specialist terminology. |
| 16 | `allelictransallelic#unknown → transallelic#adj` (`trans-`) | 171994 | The pinned TSV literally records `allelictransallelic` with POS U. Treat as an upstream source-data anomaly until independently checked; do not split it heuristically. |
| 17 | `roundaround#unknown → around#unknown` (`a-`) | 2790 | The pinned TSV literally records `roundaround` with POS U; the target node is a placeholder with WordNet adverb evidence and MorphyNet multi-POS annotations. Resolve the target POS and source lemma using independent lexical evidence. |
| 18 | `genotypeimmunogenotype#unknown → immunogenotype#noun` (`immuno-`) | 172143 | The pinned TSV literally records `genotypeimmunogenotype` with POS U. Both forms are absent from checked general lexical resources; verify whether this source string is a valid lemma or corrupted upstream data. |
| 19 | `wayunderway#unknown → underway#noun` (`under-`) | 6242 | The pinned TSV literally records `wayunderway` with POS U; target has adjective evidence but MorphyNet noun POS. Resolve the source lemma and explicit target POS conflict from independent evidence. |
| 20 | `[unresolved source] → asweat#adj` (`a-`) | 195100 | Generic source placeholder. Recover source token; target is unattested. No relation decision possible yet. |
| 21 | `[unresolved source] → petrodollar#noun` (`petro-`) | 22085 | Generic source placeholder; target lexical entry alone cannot reconstruct the missing base. |
| 22 | `[unresolved source] → unisex#adj` (`uni-`) | 6664 | Generic source placeholder. Target is attested, but source lemma and intended segmentation are missing. |
| 23 | `[unresolved source] → revamp#verb` (`re-`) | 5234 | Generic source placeholder. Target is attested; do not assume its historical `re-` is a productive prefix or reconstruct a base from spelling. |
| 24 | `[unresolved source] → heterodont#adj` (`hetero-`) | 5162 | Generic source placeholder; target has multiple MorphyNet POS assignments and no exact checked lexical support. Resolve both raw source and target POS. |
| 25 | `[unresolved source] → outstrip#verb` (`out-`) | 5583 | Generic source placeholder; target attested as verb. Recover source before considering the prefix relation. |
| 26 | `[unresolved source] → bering#verb` (`be-`) | 144408 | Generic source placeholder; target has noun evidence, not the annotated verb POS. Check proper-name/variant possibilities and recover source. |
| 27 | `[unresolved source] → telenursing#noun` (`tele-`) | 105943 | Generic source placeholder; technical target is unattested in checked resources. Source and combining-form segmentation unresolved. |
| 28 | `[unresolved source] → unforget#verb` (`un-`) | 148254 | Generic source placeholder; target unattested. Do not infer a base or accept a productive formation from the spelling alone. |
| 29 | `[unresolved source] → dioxin#noun` (`di-`) | 13916 | Generic source placeholder; target has noun evidence. The initial letters `di-` may not be a prefix. Recover source and historical segmentation. |
| 30 | `[unresolved source] → preformative#noun` (`pre-`) | 102758 | Generic source placeholder; target unattested. Prefix-like spelling alone is insufficient. |
| 31 | `[unresolved source] → forehold#verb` (`fore-`) | 82216 | Generic source placeholder; target unattested and multi-POS flagged. Recover the source and verify target lemma/POS. |
| 32 | `[unresolved source] → megadiverse#adj` (`mega-`) | 107025 | Generic source placeholder; target unattested in checked resources. Likely modern technical/descriptive formation, but source cannot be inferred. |
| 33 | `[unresolved source] → amain#adv` (`a-`) | 14802 | Generic source placeholder; target has adverb evidence and multiple MorphyNet POS assignments. Historical `a-` may be lexicalized; source is required. |
| 34 | `[unresolved source] → befezzed#adj` (`be-`) | 168483 | Generic source placeholder; target unattested. Historical/rare form requires a source dictionary and exact base. |
| 35 | `[unresolved source] → forehold#noun` (`fore-`) | 82215 | Same target spelling as row 31 but a different annotated POS and source row. Keep separate until POS evidence is resolved; do not merge with the verb proposal. |
| 36 | `twain#adj → between#unknown` (`be-`) | 799 | `twain` is attested as noun, not adjective; `between` has adverb evidence but unknown target POS. Resolve both endpoints' POS and historical relationship. |
| 37 | `twain#adj → atween#unknown` (`a-`) | 38805 | Source is attested as noun, not adjective; target unattested. Historical/dialectal variant and source POS require review. |
| 38 | `boratepolyborate#unknown → polyborate#noun` (`poly-`) | 169712 | Source is concatenated unknown-POS. Target unattested; technical chemical terminology needs raw source recovery and specialist evidence. |
| 39 | `clapbeclap#unknown → beclap#verb` (`be-`) | 89733 | Source is concatenated unknown-POS; target unattested. Recover source row rather than treating `clapbeclap` as a lemma. |
| 40 | `criticismautocriticism#unknown → autocriticism#noun` (`auto-`) | 158397 | Source is concatenated unknown-POS; target unattested. Recover original base and inspect the source parser. |
| 41 | `regulatorymyoregulatory#unknown → myoregulatory#adj` (`myo-`) | 179279 | Source is concatenated unknown-POS; technical target unattested. Resolve source token and medical combining-form segmentation. |
| 42 | `electronantielectron#unknown → antielectron#noun` (`anti-`) | 13545 | Source is concatenated unknown-POS; target has noun evidence. Recover original base; do not assume `electron` was the parsed source until verified. |
| 43 | `eruptiveaneruptive#unknown → aneruptive#adj` (`an-`) | 202479 | Source is concatenated unknown-POS; target unattested. Recover source tokens and check whether the initial sequence is a prefix or lexical element. |
| 44 | `even#adj → anent#unknown` (`on-`) | 2644 | `even` has multiple POS; target unresolved and unattested. The source POS is not enough to establish the historical base. |
| 45 | `finalsuperfinal#unknown → superfinal#noun` (`super-`) | 125847 | Source is concatenated unknown-POS; target unattested. Resolve tokenization and target POS before morphology. |
| 46 | `meanbemean#unknown → bemean#verb` (`be-`) | 65873 | Source is concatenated unknown-POS; target unattested. Likely source-row tokenization issue; preserve pending. |
| 47 | `metabolicphotometabolic#unknown → photometabolic#adj` (`photo-`) | 168150 | Source is concatenated unknown-POS; target unattested. Technical combining-form candidate only after source recovery. |
| 48 | `midamid#unknown → amid#adj` (`a-`) | 1858 | Source is concatenated unknown-POS; target unattested. `a-` segmentation may be spurious; recover the raw source row. |
| 49 | `nuclideradionuclide#unknown → radionuclide#noun` (`radio-`) | 9157 | Source is concatenated unknown-POS; target unattested in checked resources. Recover source and validate technical constituent boundaries. |
| 50 | `penguinlikeunpenguinlike#unknown → unpenguinlike#adj` (`un-`) | 184587 | Source is concatenated unknown-POS; target unattested. Could be a productive playful formation, but cannot be assessed without the actual base token. |
| 51 | `showforeshow#unknown → foreshow#verb` (`fore-`) | 35516 | Source is concatenated unknown-POS; target has verb evidence. Recover source token; historical/lexicalized `fore-` requires evidence. |
| 52 | `stayforestay#unknown → forestay#noun` (`fore-`) | 16689 | Source is concatenated unknown-POS; target has noun evidence. `forestay` may be a lexicalized nautical term; do not assume derivation from `stay`. |
| 53 | `till#noun → until#unknown` (`un-`) | 2095 | `till` has noun/verb entries; target has multiple MorphyNet POS assignments but no exact checked POS. Historical relationship and target POS need dedicated review. |
| 54 | `two#noun → betwixen#unknown` (`be-`) | 88619 | `two` is attested as adjective/noun, but target is unattested and unknown-POS. Likely historical spelling/variant issue; use historical dictionary evidence. |

## Cross-cutting findings

1. **P4 is primarily a data-resolution problem.** Sixteen records use the literal generic source token `prefix` in MorphyNet, so the source lemma is genuinely unavailable in those rows; three proposals have placeholder target nodes. Other P4 rows literally contain suspicious concatenated-looking source lemmas with POS U (for example `afferentbaroafferent`, `genotypeimmunogenotype`, and `criticismautocriticism`). The pinned TSV audit shows these strings are present in the source rows themselves, so this is not evidence of a parser bug. Treat them as upstream lexical-data anomalies requiring independent verification.
2. **POS conflicts explain several P3/P4 flags.** `broadcast`, `existing`, `conserved`, `evaporated`, `twain`, `even`, `till`, and `underway` have source/target POS disagreements or multiple-POS ambiguity. Preserve the source annotation and record the discrepancy; do not silently substitute a different POS.
3. **Technical combining forms need specialist evidence.** `cryo-`, `pharmaco-`, `boro-`, `baro-`, `immuno-`, `myo-`, `radio-`, and `photo-` may be technical constituents, but no relationship should be inferred without recovering the source lemma and checking the formation.
4. **Historical and dialectal forms need dated evidence.** `dritten`, `bedirten`, `springe`, `besprenge`, `atwind`, `betwynde`, `atween`, and `betwixen` should not be judged by modern general dictionaries alone.
5. **A source-row match is not a linguistic endorsement.** The 18 exact and 2 normalized matches verify exact/normalized source-row alignment; the 18 POS-enrichment and 16 placeholder cases retain their distinct audit statuses. None certifies every analysis in the source dataset.
6. **No absence-based rejection.** OEWN/SCOWL non-attestation is expected for rare, technical, historical, and coined forms. The absence of an entry cannot be used as a rejection rule.

## Recommended next steps

- Add an **upstream source-data anomaly audit** for suspicious concatenated-looking P4 lemmas and literal `prefix` placeholders. Compare exact pinned TSV fields against the upstream release and preserve the raw row, source hash, and independent evidence. Do not rewrite the source lemmas or assume a tokenization defect.
- Keep unresolved generic endpoints as explicit placeholders. Do not create lexical nodes, candidate families, or guessed source lemmas from them.
- Add a separate POS-resolution queue for the mismatches listed above, preserving original POS fields and every possible POS option.
- Keep P3 rare/technical/historical candidates pending until a suitable specialist or historical lexical source is available.
- After the upstream source-data anomaly audit, consolidate the P1/P2/P3/P4 observations into a relationship-shape diagnostic. Do not let diagnostic labels modify the decision ledger.

## Final status for this review phase

- Historical P1/P2/P3/P4 profile in run #871: 30 / 104 / 14 / 40.
- Current run #887 profile: P1 30, P2 115, P3 14, P4 29. The authoritative current inventory is in [P3/P4 reconciliation against run #887](P3_P4_RUN_887_RECONCILIATION.md).
- P2 independent spot-check: all 115 P2 proposals have individual evidence notes. P3 independent spot-check: all 14 P3 proposals have individual evidence notes. These notes are not approvals.
- Do not interpret diagnostic tier coverage as linguistic adjudication.
- Proposals approved: 0
- Proposals rejected: 0
- Human decision ledger: unchanged
- Production families/edges: unchanged
- Production application files and `main`: unchanged

Every proposal remains available for a later evidence-based decision. This review adds hypotheses and data-quality priorities only.
