# Boku third-party data distribution decision brief

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Status: decision support only. No distribution model is selected by this document.

## Decision to be made

Choose how Boku will handle source-derived vocabulary and linguistic data when the research is complete. This is separate from choosing a licence for Boku-authored application code.

The choice matters because Boku is designed as an offline-capable static web application. Data delivered to a browser for offline use can be copied by the recipient; it should not be treated as private merely because it is bundled inside application assets.

## Options

| Model | What users receive | Practical consequences | Current blockers |
|---|---|---|---|
| A. Bundled offline data | Selected source-derived records are included in the website/PWA and downloaded to users' devices | Best offline experience. Treat included data as redistributed; provide clear source-specific attribution, licence links, change notices and share-alike treatment where required. Keep partitions and provenance separable. | CC BY-SA adaptation/collection analysis; CatVar OSL 1.1; Simple English corpus rights; WordNet 3.1 attribution and notice treatment under the chosen distribution model; editorial approval. |
| B. Served data | The application fetches records from a hosted endpoint rather than bundling all records | Can reduce initial download size and permit updates without a website release. Publicly served data is still made available to users; do not assume this avoids licence obligations. Offline behavior requires caching or a limited local dataset. | Same core rights questions remain; hosting, access control, privacy and availability design are additional work. |
| C. Internal/research-only | Candidate data and review artifacts remain in a controlled environment and are not exposed to learners | Safest interim state while source rights and linguistic decisions remain unresolved. Does not establish permission for unrestricted internal use; comply with source terms and access restrictions. | Does not deliver the expanded dataset to Boku learners. |
| D. Downloadable data packages | Users can download selected, clearly partitioned datasets or exports | Most explicit redistribution model. Each package needs its own manifest, licence/attribution bundle, change history and compatibility review. | Requires the same legal and editorial gates as bundled data, plus packaging and release versioning. |

## Research facts relevant to the decision

- The eight research sources do not share one licence. The current inventory includes CC0 1.0, CC BY 4.0, CC BY-SA 3.0 and OSL 1.1. Etymology-DB data and parser code have different licences.
- The post-CatVar-correction integrated edge audit found 4,628,037 unique exact edges: 3,973,513 candidate and 654,524 review-only. Per-edge provenance and licence partitions are retained in the aggregate research report. These metrics help trace source obligations but do not settle collection/adaptation or database-right questions.
- CatVar remains excluded from public export pending OSL 1.1 review.
- The Simple English Dictionary repositories publish MIT notices, but the documented Dropbox-origin corpus rights chain is not confirmed.
- Boku metadata and the pinned upstream package identify WordNet 3.1. Eight of nine upstream database/index files embed the Princeton 3.1/2011 notice, but the package root LICENSE is headed 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but not Boku's historical archive. This upstream packaging/notice discrepancy remains open for qualified review.
- MorphyNet, UniMorph and Fixie share derivational lineage. MorphoSeg and Etymology-DB also share Wiktionary lineage. Provenance and lineage must remain visible in any package.
- Linguabase is CC0 1.0, but its clue and group resources still need audience review. Licence status does not establish editorial suitability.
- No normalized candidate graph edge has been accepted or imported into production.

## Recommended staged policy for discussion

1. Keep the current research-only state until the owner selects a distribution model and the rights questions are reviewed.
2. Design future exports as separate source/licence partitions with a machine-readable manifest. Do not collapse all records into one Boku-licensed dataset.
3. Keep CatVar, the unresolved Simple English corpus and WordNet data out of public packages until the specific rights and notice-chain blockers are resolved.
4. For CC BY-SA sources, obtain a qualified legal assessment of the transformed relation/segmentation data and combined database before deciding whether to bundle or serve them.
5. Treat public serving as public availability, not as a workaround for redistribution obligations.
6. Decide the Boku application-code licence separately. A code licence does not relicense imported data.
7. Only after rights and editorial gates pass, create a versioned candidate package and seek explicit production authorization.

This staged policy is a conservative project recommendation, not a legal opinion and not an owner decision. It does not authorize a licence change, public export, merge, deployment or production import.

## Decision record

- Owner decision: **OPEN**
- Selected model: **Not selected**
- Decision date: **Not recorded**
- Rights reviewer: **Not assigned**
- Evidence reviewed: `docs/DATASET_LICENSE_REVIEW_2026-12-13.md`, `docs/DATASET_LICENSE_COMPATIBILITY_REVIEW_2026-12-13.md`, `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`


## Latest export-policy and integrated-evidence correction (2026-12-13)

The current policy is stricter than the historical wording in earlier sections of this document: CatVar is unconditionally excluded from graph JSONL **and** from candidate-form and relation-pair fingerprint arrays. The earlier `ALLOW_OSL_CATVAR_EXPORT` override was removed. Assertion/source counts may remain for research accounting, but CatVar lexical-form and relation-pair fingerprints are not emitted. Focused policy tests passed in [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547), and the post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) completed successfully. Its uploaded artifact was inspected and contains only three aggregate JSON reports, with no raw lexical forms, source payloads or hash arrays. CatVar is absent from the graph source breakdown and remains withheld pending qualified OSL 1.1 review.

Use run 49105409561 as the current integrated graph checkpoint: 4,628,037 unique edges, 3,973,513 candidate and 654,524 review-only, zero accepted/rejected. Strict typed relation-pair overlap with each general source is zero. The 89,101 endpoint-form overlap is a manual-review lead only, not evidence of relation equivalence. Any older graph counts or workflow IDs elsewhere in this document are historical snapshots, not current results.

No licence status was upgraded, no rights conclusion was made, and no distribution model was selected. The research-only boundary remains in force.


## WordNet 3.1 data / 3.0 notice evidence refresh (2026-12-13)

A direct source-file comparison now narrows the existing WordNet discrepancy:

- Boku `main:word-metadata.json` identifies the POS source as Princeton WordNet **3.1** in both `_sources.partsOfSpeech` and `_sources.partsOfSpeechWordNet` (file blob `e81eab01d0dd5ba106d930a83ea929957392fc04`).
- Boku `main:THIRD_PARTY_NOTICES.md` labels the data WordNet 3.1 but reproduces a notice headed **WordNet Release 3.0** (blob `3f3f9d88f95dd699a0704c5f83ca54a4d476960e`).
- The reviewed upstream `moos/wordnet-db` revision is `9e5cbc56523450c50d6655c8ba47bcb9fabf7935` (2019-12-31). Its README says the package contains WordNet 3.1 core database files downloaded from Princeton's current-version page and shows `version: '3.1'` / package `3.1.14`. The upstream `index.js` also sets `exports.version = '3.1'`.
- At that same upstream revision, `package.json` declares the wrapper package as MIT, while its separate `LICENSE` file begins `WordNet Release 3.0` and reproduces the Princeton WordNet 3.0 notice. The upstream README itself distinguishes the MIT package from the Princeton database notice.

**Preliminary interpretation, superseded by the follow-up below:** Boku's metadata and the upstream package identify the database as WordNet 3.1, while the bundled notice is titled WordNet Release 3.0. At the time of this preliminary review, that title raised a question about the notice's applicability. The package's MIT declaration must not be treated as an MIT licence for Princeton's database.

**Updated evidence and remaining action:** Princeton's official license page now establishes that its published WordNet 3.0 license text is supplied as the LICENSE file with any downloaded version. The upstream WordNet 3.1 package bundles that same notice. The earlier apparent version mismatch is therefore narrowed to the title of the published license text, not evidence of an incorrect data release. The remaining action is qualified review of attribution and notice treatment under Boku's selected distribution model. No rights status is upgraded by this evidence.

Source references:
- [Boku word metadata](https://github.com/Bukoooooo/Boku/blob/main/word-metadata.json)
- [Boku third-party notices](https://github.com/Bukoooooo/Boku/blob/main/THIRD_PARTY_NOTICES.md)
- [wordnet-db README at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/README.md)
- [wordnet-db package.json at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/package.json)
- [wordnet-db index.js at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/index.js)
- [wordnet-db bundled LICENSE at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/LICENSE)

This is provenance evidence only, not legal advice or rights clearance.


## Princeton license-scope clarification from official documentation (2026-12-13)

A follow-up review of Princeton's current WordNet license page refines the interpretation above. Princeton states that its license is available as the `LICENSE` file in **any downloaded version** of WordNet, and the page publishes the text titled **WordNet 3.0 license**. The upstream `moos/wordnet-db` README identifies its database files as WordNet 3.1 and explicitly points to its bundled Princeton LICENSE; its bundled file is headed WordNet Release 3.0. This means the 3.0 title is the name/version of the published license text and is not, by itself, evidence that the database files are actually 3.0 or that the upstream package paired the wrong notice with 3.1 data.

Current best-supported interpretation: Boku's POS data are identified as WordNet 3.1, and the WordNet 3.0 license text appears to be the Princeton notice intentionally supplied for downloaded WordNet versions, including the 3.1 database package. Do not describe the data as WordNet 3.0. Keep the source attribution and exact Princeton notice. The legacy manifest's formal rights state remains unchanged pending the project's qualified review; this research note is not a legal opinion or a rights-status upgrade.

Primary evidence:
- [Princeton WordNet license page](https://wordnet.princeton.edu/license-and-commercial-use): says the license is available as the `LICENSE` file in any downloaded WordNet version and publishes the WordNet 3.0 license.
- [wordnet-db README at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/README.md): identifies the core DB files as WordNet 3.1 and points to the Princeton LICENSE.
- [wordnet-db LICENSE at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/LICENSE): reproduces the WordNet Release 3.0 text.
- [Boku word metadata](https://github.com/Bukoooooo/Boku/blob/main/word-metadata.json): identifies the POS data source as WordNet 3.1.

This narrows the previous release/notice concern: it is a version-label distinction in the license text, not proof of a mismatched dataset release. The formal rights-review gate is retained conservatively.


## Superseding WordNet notice-chain evidence (2026-12-13)

The earlier statement that the WordNet discrepancy was narrowed to a license-title distinction is superseded. The pinned `moos/wordnet-db` revision identifies its data as WordNet 3.1 and embeds the 3.1/2011 notice in eight database/index files, while its root LICENSE is headed WordNet Release 3.0/2006. NLTK's separate `wordnet31` registry entry corroborates the 3.1/2011 notice and archive checksum, but does not prove Boku's historical archive. Princeton's official page publishes the 3.0 license text. Retain the 3.1 notice, keep the discrepancy open for qualified review, and do not treat the wrapper MIT licence as the database licence.


## Current source-rights and notice snapshot (2026-12-14)

This section supersedes earlier WordNet interpretations in this decision brief. The pinned `moos/wordnet-db` package identifies its database as WordNet 3.1; eight of nine database/index files embed a Princeton WordNet 3.1 / Copyright 2011 notice, while the package root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice and archive checksum but does not prove Boku's historical archive. Princeton's published 3.0 license text does not, by itself, resolve the exact notice chain for the pinned 3.1 package. Keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review; the wrapper MIT licence is not a database licence.

The legacy notice manifest currently records all seven reviewed sources as having notices present. This is a documentation state, not a clearance state. Current rights dispositions remain: top-English wordlists `notice_present`; pysyllables `notice_present`; CMUdict `notice_present`; Simple English Dictionary and Tushar Dictionary `data_chain_rights_confirmation_required`; syllpos `data_chain_rights_confirmation_required`; and WordNet `release_version_reconciliation_required`. The Brown-derived POS component of syllpos and its separate CMU-derived pronunciation component must remain distinct. The historical `pronouncing` 0.1.2 package is only a plausible, unconfirmed CMU-bearing candidate, not a proven dependency.

The eight research datasets retain their source-specific licence partitions and existing review dispositions. CatVar remains excluded from export pending OSL 1.1 review. CC BY-SA 3.0 sources remain subject to qualified share-alike and database-right analysis. No source rights state is upgraded by this snapshot, and no distribution model is selected.


## CatVar composite-source and network-deployment review refinement (2026-12-14)

CatVar 2.1's own upstream README lists a composite source inventory including WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, LDOCE and additional author-attributed pairs. Its project description also names the Porter stemmer as a construction method. The CatVar OSL-1.1 notice does not by itself prove that every upstream component was owned by or validly licensed to the CatVar distributor for Boku's proposed use. The OSL-1.1 text includes an external-deployment provision for derivative works made available as network applications. Counsel must determine both the upstream component rights chain and whether Boku's normalized assertions are a Derivative Work, collection, or other form of use. CatVar remains excluded from public exports and production; its manifest status remains `research_only_licence_review_pending`. No distribution model or rights clearance is inferred. See `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md`.


## CC BY-SA 3.0 Unported database-rights question (2026-12-14)

Creative Commons' own database FAQ says CC BY-SA 3.0 Unported does not expressly license sui generis database rights, and its conditions do not apply where only those database rights, not copyright, are implicated. CC 4.0 expressly covers sui generis database rights where applicable. This is not a clearance or a reason to remove attribution: copyright may still attach to database structure/selection and arrangement, original text or annotations, and the legal result depends on jurisdiction and the actual extraction/transformation. The 3.0 legal code distinguishes Collections from Adaptations; a qualifying Collection is not an Adaptation for that licence, while distributed adaptations carry share-alike conditions. The five relevant partitions (MorphyNet, UniMorph English, Fixie, MorphoSeg English and Etymology-DB data) remain separate and gated. Counsel must assess both database rights and copyright, the exact source revisions, and whether each Boku output is a Collection or Adaptation. No distribution model or rights clearance is inferred. See `docs/CC_BY_SA_3_0_DATABASE_RIGHTS_SCOPE_REVIEW_2026-12-14.md`.


## MorphyNet CogNet enrichment and NC-SA rights question (2026-12-14)

The 2021 MorphyNet paper documents a derivation-enrichment stage using CogNet cognate pairs, with a reported 3% increase in English derivations. The current CogNet repository declares CC BY-NC-SA 4.0, whereas MorphyNet's README declares CC BY-SA 3.0. The exact CogNet release used by the MorphyNet build is not pinned in the paper or Boku's source manifest, and the published TSV schema does not document per-row provenance identifying enriched relations. This is a potential licence-chain inconsistency that requires qualified review. It does not establish that CogNet's NC-SA terms necessarily govern every MorphyNet row, because the paper describes CogNet as evidence for an inference rather than saying cognate records are copied into the output. It also does not establish that the non-commercial condition is irrelevant. Until resolved, keep MorphyNet English derivations, UniMorph's derivation reformat and Fixie's dependent segmentation lineage separately identified and gated from public/commercial release. No licence status or distribution model is changed. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md.


## CogNet v2 upstream input rights and snapshot uncertainty (2026-12-14)

The CogNet v2 rights issue extends beyond its own CC BY-NC-SA 4.0 declaration. The 2021 CogNet paper identifies UKC and PanLex as inputs; UKC incorporates wordnets and Wiktionaries, and PanLex supplied about 500,000 additional words. PanLex's current official database page declares CC BY-NC-SA 4.0 and written permission for commercial use, while its 2014 research paper described CC0 snapshots and warned that source rights may still limit use. The exact 2021 PanLex snapshot, source-level records, applicable historical licence and UKC revision/component licences are not pinned. For Boku's commercial distribution question, do not rely solely on the MorphyNet README's CC BY-SA 3.0 declaration. The source chain must be reconciled with CogNet's inferential use of its input data. This is an open legal review, not a determination that all upstream licences attach to all MorphyNet output. Keep MorphyNet, UniMorph derivation reformat and Fixie-derived segmentation gated pending review. See docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md.


## MorphoSeg output source classes and candidate-input caveat (2026-12-14)

The exact Boku snapshot's official split metadata shows all six source labels are wiki_morph plus compound-override and synthetic punctuation variants. This supports the main dataset card's Wiktionary base lineage, although the later morph_parser build code uses morph_candidates as its primary candidate input and wiki_morph separately for evidence enrichment. The exact v7 source asset hash/build manifest remains unverified. The source-assets repo's MIT metadata is still not sufficient to clear raw data rights. Keep the existing CC BY-SA 3.0 attribution/share-alike controls and the open candidate-input rights review. See docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md.


## Linguabase CC0 source-to-table rights question (2026-12-14)

Linguabase's public CC0 1.0 declaration permits commercial use of the rights the project can dedicate. Its public provenance nevertheless describes 70+ structured linguistic sources, including WordNet, Roget's Thesaurus, NASA Thesaurus and Library of Congress classifications. The word_families table's only columns are word and relatives, and its README describes a merged superset of morphological/etymological candidate families without row-level source or relation-type provenance. The README excludes third-party dictionary entries that IDEA.org does not own, but does not specify which other source materials are included in each table or the licence/permission for each. The CC0 declaration is not treated as invalid; the open issue is whether all third-party inputs used in Boku's family-candidate source are owned or cleared for the CC0 dedication. Keep the core/target-anchor restriction and candidate-only status; no blanket legal clearance is inferred. See docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md.


## Linguabase source-chain limitation for commercial distribution (2026-12-14)

The Linguabase CC0 declaration is an upstream claim, not proof that all 70+ third-party source rights were waived or cleared. Its How It Was Built page calls WordNet a public-domain lexicon, but Princeton's official WordNet 3.0 licence retains Princeton copyright and requires preservation of copyright/disclaimer notices, despite allowing commercial use. Linguabase's exact WordNet release and table-level source mapping are not disclosed, and the word_families table contains no row-level provenance. Counsel must determine whether WordNet or other licensed third-party data contribute to the core family table and whether source notices are preserved. Until confirmed, keep Linguabase in its separate CC0 source partition, restrict to the cleaned core target-anchor adapter, and do not assume CC0 eliminates upstream obligations. See docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md.


## Linguabase Wiktionary source and CC BY-SA 4.0 question (2026-12-14)

Linguabase's public source page expressly confirms Wiktionary is one of its 70+ inputs. Wiktionary text is dual-licensed under CC BY-SA 4.0 and GFDL, whereas Linguabase declares CC0 1.0 for its release. The word_families table has no row-level source provenance and is described as assembled from etymological and morphological sources, so the exact contribution of Wiktionary to the family table is unknown. Counsel must determine whether any CC BY-SA 4.0 material is copied/adapted or database-extracted into the family table and whether its conditions apply to the relevant Boku output. Keep the core/target-anchor-only adapter and source partition controls. See docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md.

## OEWN / Taboo Wordnet upstream notice update (2026-12-14)

The pinned OEWN source identifies Taboo Wordnet as incorporated material, and its 2022 release notes identify new links and terms from that source. Taboo Wordnet's XML metadata explicitly declares CC BY 4.0. Preserve its citation and source-level licence declaration in addition to OEWN and Princeton WordNet notices. The J-Lex input permission chain and exact Taboo-derived scope in Boku's English-only subset remain open under LIC-13. This does not change the distribution decision or any source rights status.


## OEWN 2026 source-version candidate (2026-12-14)

The Boku snapshot pins the exact OEWN 2025 core archive, but OEWN 2026 was released 2026-12-11. The upstream README reports 2026 core at 136,018 words, 107,535 synsets and 348,517 relations versus 2025 core at 135,969 words, 107,519 synsets and 355,064 relations. The newer release adds 49 words and 16 synsets but has 6,547 fewer relations. The 2026 source layout and WN-LMF 1.5 changes require parser validation; the OEWN 2026 WNDB notice has a new 2026 copyright line. Keep the pinned 2025 archive and its existing notice until a relation-level comparison and explicit source-version decision are complete. Do not import the Plus/proper-name edition by default. See docs/OEWN_2026_RELEASE_UPGRADE_EVALUATION_2026-12-14.md.

## MorphyNet / CogNet noncommercial dependency (2026-12-14)

MorphyNet reports using CogNet as evidence for derivation enrichment, including a 3% increase in English derivations. CogNet v2 declares CC BY-NC-SA 4.0, while MorphyNet declares CC BY-SA 3.0. The English TSV does not identify enriched rows. This may create a NonCommercial/ShareAlike dependency, but the legal effect of inference and database rights requires qualified review. Until resolved, do not treat the MorphyNet/UniMorph derivation lineage or dependent Fixie material as cleared for unrestricted commercial distribution. LIC-14 remains open. This does not itself determine the final distribution model.

## Conditional CC BY-NC-SA compatibility consequence (2026-12-14)

Creative Commons' official CC BY-NC-SA 4.0 code requires adaptations to be shared under BY-NC-SA 4.0 or a designated compatible licence. Its database-rights section restricts extraction/reuse of all or a substantial portion to NonCommercial purposes and can make a new database Adapted Material. CC BY-SA 3.0 is not listed by Creative Commons as compatible with BY-NC-SA 4.0. If MorphyNet's CogNet-based enrichment qualifies as adaptation or protected database extraction, the MorphyNet CC BY-SA 3.0 declaration would not satisfy the BY-NC-SA 4.0 ShareAlike options. This is conditional; the paper's 3% English output increase is not a measure of the portion of CogNet extracted. LIC-14 remains open, and unrestricted commercial distribution of the affected derivation lineage is not cleared.

## MorphyNet version-count limitation (2026-12-14)

The paper's 3% English CogNet enrichment statistic describes its evaluated version with 200,365 English derivation entries. Boku's 225,131-row candidate matches a later 2021-08-25 coverage-upgrade file. Do not apply the 3% figure to the later snapshot or estimate an affected row count from it. The exact CogNet-influenced subset remains unknown under LIC-14.


## CogNet v2 input-source granularity and provenance loss (2026-12-14)

The primary CogNet v2 paper gives a more precise account of the upstream chain and a material limitation in the distributed output:

- The paper says CogNet v2 uses both UKC and PanLex as input lexical databases. It describes UKC as built from human-curated wordnets and Wiktionaries converted into wordnets, and says approximately 500,000 additional PanLex words were aligned to UKC concepts for the input vocabulary. It does not state that all UKC or PanLex data share one blanket licence.
- PanLex's own source-registration documentation says each fact in its database can be traced to a particular source and that source records carry a permission category and rights text. The published 2015 PanLex system paper reports heterogeneous source permission categories, including copyright, CC, public domain, request, PanLex-specific permission, and unknown. Consequently, a database-level licence statement must not be assumed to clear every underlying PanLex source or every source record imported into CogNet.
- CogNet v2's published TSV tuple is only (meaningID, word1, language1, word2, language2, evidence). The paper explains that meaningID is a shared-meaning identifier and evidence is a coarse class (direct etymological, direct with transitivity, or indirect). The schema as described does not expose the original PanLex source ID, UKC component/synset source, Wiktionary page revision, or EWN record ID for each output pair. This is a provenance-compression boundary: it prevents Boku from reliably allocating rights at row level using the CogNet TSV alone.
- The paper distinguishes EWN's 94,832 relations, mined from 2013 Wiktionary, from the additional Wiktionary entries that expand etymological evidence to approximately 673,000 relations. These are related Wiktionary lineages, not independent corroborating sources.
- The current UKC website reports that fine-grained provenance for words, concepts, lexical gaps and relations was added in October 2023. This is useful evidence that richer provenance exists in the current UKC platform, but it does not prove that the 2021 CogNet v2 output preserves those provenance fields or that historical source mapping is recoverable from Boku's pinned CogNet snapshot.

Required follow-up under LIC-07 / LIC-15: obtain the exact CogNet v2 archive and version used by the MorphyNet build; request or recover row-level source provenance for the UKC and PanLex input records; identify PanLex source IDs and each source's permission/rights text; identify UKC component resources and their applicable notices; and obtain the precise Wiktionary/EWN revisions and any external-material exceptions. If the upstream authors cannot provide that mapping, document the unresolvable provenance loss and keep the affected MorphyNet-derived English derivation partition withheld from redistribution pending qualified rights review.

No licence state is upgraded. No source data, graph edges or production vocabulary are changed.
## CogNet dependency and downstream distribution risk (2026-12-14)

The MorphyNet paper directly confirms that CogNet is used to enrich derivational morphology through cross-lingual inference. It reports a 25.6% overall increase in derivations and a 3% English increase. The CogNet author repository explicitly declares CC BY-NC-SA 4.0; MorphyNet's repository README declares CC BY-SA 3.0. The released MorphyNet TSV does not identify which rows were inferred through CogNet, and the exact CogNet snapshot used by the build is not pinned. CogNet v2.0's author-repository archive commit from 2021-03-21 is a strong candidate, not a confirmed build dependency.

This means the MorphyNet English derivation partition, its UniMorph derivation reformat and dependent Fixie segmentation need a distinct rights-review hold. The non-commercial/share-alike relationship requires qualified legal assessment; it is not established that every row inherits CogNet terms, nor that using CogNet as inference evidence is automatically outside those terms. Do not include these partitions in public or commercial packages until the dependency, affected rows and licence compatibility are resolved. No rights status is upgraded.
