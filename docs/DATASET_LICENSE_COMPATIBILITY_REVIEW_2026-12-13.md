# Boku dataset and repository licensing review

**Status:** preliminary research only. This is not legal advice or a final compatibility determination. No license files, notices, production data, or website files were changed by this review.

## 1. Existing Boku repository state

- The public repository root has no `LICENSE` file. Unless a separate license grant exists, public visibility alone does not grant general reuse rights in Boku's own code.
- `THIRD_PARTY_NOTICES.md` includes MIT notices for `pysyllables` and `syllpos`, plus the Princeton WordNet 3.0 license text. The separate CMU Pronouncing Dictionary redistribution notice has now been added on this research branch after verification against upstream `cmusphinx/cmudict`.
- `README.md` identifies the top-English word-list compilation as CC BY 3.0 and the Simple English Dictionary data as repackaged from `tusharlock10/Dictionary`. The top-English CC BY 3.0 attribution has now been added to `THIRD_PARTY_NOTICES.md` on this research branch; the two repository-level MIT notices for the Simple English Dictionary chain are now present, but rights in the Dropbox-origin dictionary corpus remain unconfirmed.
- The two Simple English Dictionary repositories inspected, `nightblade9/simple-english-dictionary` and `tusharlock10/Dictionary`, each publish an MIT license. The repackaging README traces the JSON data to files uploaded to Dropbox, so the MIT status of the repository distributions should not be treated as a complete independent clearance of every upstream dictionary entry; confirm the corpus rights before redistribution.
- The `david47k/top-english-wordlists` README states that its compilation is CC BY 3.0; no standalone LICENSE file was present in the repository root during this check.
- `moos/wordnet-db` README identifies WordNet 3.1 database files (package 3.1.14). Eight data/index files embed the Princeton WordNet 3.1 / Copyright 2011 notice, while the repository root `LICENSE` remains headed WordNet 3.0 / Copyright 2006. `package.json` declares MIT for the package code, not as a replacement for the database notice. Boku now reproduces the embedded 3.1 data notice, but the upstream mismatch remains open for qualified review.

## 2. New research datasets

| Source | Declared data license | Key obligations / caution |
|---|---|---|
| Linguabase | CC0 1.0 | Public-domain dedication/waiver; preserve provenance and attribution records as good practice. |
| Open English WordNet | CC BY 4.0 | Appropriate credit to Open English WordNet and its required Princeton WordNet attribution, license link, and indication of modifications when sharing. |
| MorphyNet | CC BY-SA 3.0 | Attribution and share-alike conditions for distributed adaptations; preserve change notices. |
| UniMorph | CC BY-SA 3.0 | Same; derivation records share lineage with MorphyNet and must not be described as independent corroboration. |
| Fixie | CC BY-SA 3.0 | Same; Fixie derives from MorphyNet, so preserve lineage and attribution. |
| MorphoSeg English | CC BY-SA 3.0 | Same; verified official splits are v7; extra private `val` file remains excluded. |
| Etymology-DB | CC BY-SA 3.0 for data; Apache 2.0 for code | Keep data and parser-code licenses separate; upstream says individual rows are unvalidated. |
| CatVar | Open Software License 1.1 | OSL 1.1 contains reciprocal distribution conditions for derivative works. Its application to this dataset and compatibility with the other data licenses require legal review. |

## 3. Preliminary implications

1. Do not treat all normalized assertions as one undifferentiated redistributable dataset. Each assertion already retains a source, license, attribution and lineage; preserve those fields through any later export.
2. Keep CC BY-SA 3.0-derived material separately identifiable from CC BY 4.0, CC BY 3.0, CC0 and MIT material. Whether a combined Boku graph is a collection, adaptation, database adaptation, or a combination is a legal characterization question; do not assume the answer from the file format.
3. Keep CatVar's OSL 1.1 material isolated until counsel confirms whether the license applies to the dataset as supplied and what downstream distribution would require.
4. Do not silently relicense source-derived records under a Boku-wide license. A future Boku code license is a separate decision from the licenses on vocabulary data.
5. Keep complete source notices and links for the Simple English Dictionary repositories, but do not treat the Dropbox-origin corpus as cleared until its rights are confirmed. The top-English and CMU notices have also been added on this research branch; retain the existing MIT and Princeton notices.
6. Keep source-level attribution in the UI or a clearly linked credits page, and include machine-readable attribution and modification metadata in downloadable datasets.
7. No raw source files or unreviewed candidate assertions should be published as part of this research phase.

## 4. Required decisions before release

- Decide whether Boku's own application code is intended to be open source. The current repository does not declare a code license; do not add one without the owner's choice.
- Decide whether source-derived datasets will be redistributed, served only as part of the application, or kept internal. This changes the practical notice and share-alike analysis.
- Obtain legal review of CC BY-SA 3.0 and OSL 1.1 treatment in the intended Boku distribution model, including the transformed graph and any combined database.
- Confirm the precise WordNet data release referenced by Boku's existing `word-metadata.json` and its notice.
- Verify the complete attribution chain for every existing and newly added dataset before any production import.

## 5. Primary license/source references

- CC BY-SA 3.0 legal code: https://creativecommons.org/licenses/by-sa/3.0/legalcode
- CC BY-SA 3.0 deed: https://creativecommons.org/licenses/by-sa/3.0/deed.en
- CC BY 4.0 legal code: https://creativecommons.org/licenses/by/4.0/legalcode
- CC BY 4.0 deed: https://creativecommons.org/licenses/by/4.0/
- CC BY 3.0 legal code: https://creativecommons.org/licenses/by/3.0/legalcode
- OSL 1.1 license text (SPDX): https://spdx.org/licenses/OSL-1.1.html
- Princeton WordNet license: https://wordnet.princeton.edu/license-and-commercial-use
- CMU Pronouncing Dictionary license: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Existing Boku notices: `THIRD_PARTY_NOTICES.md`
- Existing Boku source inventory: `README.md`

## 6. Release gate

**Do not merge the research branch, import candidate assertions into production vocabulary, or publish a combined data export until the license decisions above are resolved.** This document records issues and evidence; it does not grant rights or make a legal compatibility ruling.


## Integrated edge-level licence provenance observation

The integrated candidate graph audit (run `49058667667`) found 3,982,766 unique exact edges. Each edge had a single source licence ID in its provenance set: CC0-1.0 (3,225,447), CC BY-SA 3.0 (523,292), or CC BY 4.0 (234,027). No exact edge combined source assertions under different licence IDs. This is useful for partitioning and legal review, but it is not a legal compatibility decision: source collections may still be subject to attribution, share-alike, database-right, redistribution and downstream-use obligations even when no individual edge is multi-licensed.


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

**What this establishes:** Boku's metadata and the upstream package identify the database as WordNet 3.1; the notice text distributed beside it is explicitly the WordNet 3.0 notice. It does not establish that the actual database files are WordNet 3.0, nor that the 3.0 notice is legally sufficient for the 3.1 data. The package's MIT declaration must not be treated as an MIT licence for Princeton's database.

**Next evidence needed:** written clarification from the upstream package maintainer and/or Princeton rights contact identifying the correct licence/notice applicable to WordNet 3.1 and whether the bundled 3.0 notice is intended to cover it. Until then, preserve the existing notice, keep the release-version reconciliation gate open, and do not upgrade the source's rights status or publish a new data package on the assumption that the mismatch is harmless.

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


## WordNet version and notice evidence refinement (2026-12-13)

The earlier provisional interpretation in this section is superseded by the more complete source-chain review below. Boku's `word-metadata.json` identifies the POS data as Princeton WordNet 3.1. The inspected `moos/wordnet-db` revision `9e5cbc56523450c50d6655c8ba47bcb9fabf7935` identifies its database files and package version as 3.1; eight of nine database/index files embed a Princeton WordNet 3.1 / Copyright 2011 notice, while its separate root `LICENSE` is headed Princeton WordNet Release 3.0 / Copyright 2006. Princeton's official page publishes the 3.0 license text. NLTK's separate `wordnet31` registry corroborates the 3.1 notice and gives a package hash, but does not prove Boku's historical archive. The upstream notice/packaging discrepancy therefore remains unresolved for qualified review. The MIT wrapper-code licence is not a substitute for the database notice.

Keep the existing Princeton notice and attribution. Do not treat the wrapper's MIT package license as a license for the database. This evidence narrows the discrepancy but does not amount to legal clearance or change any rights status; qualified review remains part of the release gate.

Primary evidence: Princeton license page https://wordnet.princeton.edu/license-and-commercial-use ; upstream README https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/README.md ; upstream LICENSE https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/LICENSE .


### Additional legacy dictionary lineage finding: NLTK WordNet 3.0

The pinned Tushar Dictionary `data_maker.py` imports `nltk.corpus.wordnet` and derives definitions, POS, hypernym context, examples, synonyms and antonyms from `wn.synsets(word)`. The standard NLTK data registry identifies the default `wordnet` corpus as Princeton WordNet 3.0. The Tushar repository does not pin its NLTK/corpus runtime; its original `words.txt` input was recovered from the initial commit and byte-identically matched to the pinned dwyl file, but the Dropbox-generated output archive and exact generation-time WordNet corpus remain unverified. Boku includes a separate WordNet 3.0 notice for this probable dependency. The Tushar/Simple English data chain remains gated pending rights confirmation.


### Moby Word II source wordlist in Tushar Dictionary

The Tushar initial-commit `words.txt` is byte-identical (same Git blob SHA) to `dwyl/english-words` `words.txt` at a pinned March 2019 revision. The dwyl README traces this list to an InfoChimps Moby Word II dataset and explicitly says copyright remains with the original source. InfoChimps metadata records a public-domain grant from Grady Ward (January 2001) and a Project Gutenberg request to include the full header or schema credit. Tushar deleted its copy of `words.txt` in a later commit, and its copy did not preserve the Moby/Project Gutenberg header. The dwyl repository's Unlicense must not be mistaken for an independent data grant. This improves provenance substantially but leaves the header/attribution condition and rights scope for qualified review. The downstream Dropbox archive and generation-time NLTK corpus remain unverified. No redistribution clearance is inferred.


The 15-category Moby Word II reconciliation is recorded in `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. The recovered 466,547-row Tushar/Dwyl list has 466,049 of 466,544 distinct normalized entries in the union of 15 Moby word-list categories, leaving 495 unmatched. This strengthens source-family attribution but is not byte identity with the original Moby archive or proof that all downstream generated records derive solely from Moby. The original Project Gutenberg Etext states a public-domain grant from Grady Ward (January 2001); Infochimps metadata also records a Project Gutenberg header/schema-credit request. The Tushar input omits that header. Preserve the rights review gate; no legal conclusion or rights-state upgrade follows from the set comparison.


## WordNet version/notice reconciliation correction (2026-12-13)

The earlier evidence-refresh section described the WordNet 3.0 title as merely the version of a published license text and treated the discrepancy as narrowed. That interpretation is superseded. The pinned `moos/wordnet-db` package's README and eight database/index files identify WordNet 3.1 and embed the 3.1/2011 notice, but its root LICENSE is headed WordNet 3.0/2006. The NLTK `wordnet31` registry corroborates the 3.1 notice but does not establish Boku's historical archive. Keep `release_version_reconciliation_required` pending qualified review. The package MIT licence applies to wrapper code, not the database.


## Superseding WordNet 3.1 notice-chain correction (2026-12-14)

The earlier interpretation in this document that the WordNet 3.0 title may simply be the license-text version intentionally supplied for WordNet 3.1 is superseded by the later source-file inspection. The pinned `moos/wordnet-db` package identifies its database as WordNet 3.1; eight of its nine database/index files embed a Princeton WordNet 3.1 / Copyright 2011 notice, while the package root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry corroborates a 3.1/2011 notice and a package checksum, but does not prove the exact historical archive used by Boku. Princeton's official page publishes the 3.0 license text. Preserve both pieces of evidence, do not relabel the database as 3.0, and keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. The wrapper package's MIT licence is not a database licence. This correction does not change any rights status or grant redistribution permission.


## CatVar upstream-component rights-chain refinement (2026-12-14)

CatVar 2.1's own README identifies the resource as University of Maryland © 2003 under OSL 1.1, but also lists a composite source inventory: WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, LDOCE, and additional pairs attributed to the CatVar authors. Its description also names the Porter stemmer as part of the development method. This means the OSL notice is not, by itself, evidence that every upstream component was owned by or validly licensed to the CatVar distributor for every downstream use. OSL-1.1 section 4 limits the grant to the licensor's own rights; section 7 includes a warranty about ownership or valid current licensing; section 5 expressly addresses external deployment of derivative works over a network. Whether Boku's normalized CatVar candidates are a Derivative Work, and whether each upstream component was properly cleared, remain questions for qualified review. Keep CatVar excluded from public graph JSONL/fingerprint arrays and production, and retain `research_only_licence_review_pending`. See `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md` for source-by-source questions and primary references. No rights status changed.


## CC BY-SA 3.0 Unported database-rights scope refinement (2026-12-14)

A focused review of Creative Commons' own database FAQ found a material nuance missing from the earlier generic share-alike summary. The upstreams link CC BY-SA 3.0 Unported. Creative Commons explains that CC 3.0 Unported does not expressly license sui generis database rights; where only those database rights, and not copyright, are implicated, the CC 3.0 licence conditions do not apply. CC notes separate permission may be needed for such database-rights-only use, subject to jurisdiction-specific law and possible implied licence. This is different from CC 4.0, which expressly covers sui generis database rights where applicable. This does not clear Boku: copyright may still apply to database structure/selection and arrangement, expressive text or annotations, and the legal result depends on jurisdiction and the exact material/use. The CC 3.0 legal code separately distinguishes a Collection from an Adaptation and imposes attribution, licence URI, change indication, and share-alike conditions on distributed adaptations. Keep conservative source-level attribution and partition controls; do not use the database-rights nuance to drop notices or share-alike metadata. See `docs/CC_BY_SA_3_0_DATABASE_RIGHTS_SCOPE_REVIEW_2026-12-14.md` for source-by-source evidence and questions. No rights state changed.


## MorphyNet's CogNet enrichment dependency (2026-12-14)

The MorphyNet README declares CC BY-SA 3.0, but the 2021 generation paper documents that derivation enrichment uses CogNet cognate pairs and reports a 3% increase in English derivations. The current CogNet repository declares CC BY-NC-SA 4.0. The exact CogNet release used by MorphyNet is not pinned, and the published MorphyNet output schema does not document row-level enrichment provenance. This creates a potentially material non-commercial restriction question for the enriched portion of MorphyNet and downstream derivative/reformatted resources, including UniMorph's derivation reformat and Fixie's dependent segmentation. It is not a conclusion that CogNet's NC-SA terms necessarily govern every MorphyNet row: the paper describes CogNet as inferential evidence, not copied cognate records in the output. Keep the question open and obtain qualified review. No rights status changed. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md.


## Historical CogNet v2.0 candidate and MorphyNet file-version gap (2026-12-14)

The CogNet v2.0 archive entry was committed 2021-03-21 at 819c3aeb373ec66621a7ea6b74ff082a91d8b03a; the README at that exact commit describes 8.1 million cognate pairs and declares CC BY-NC-SA 4.0. MorphyNet's 2021 paper also describes CogNet as an 8.1-million-pair resource. MorphyNet's English derivation TSV was added 2021-08-05 at b4293fb68c540644e3963f03a9f122d00bd00012 (186,279 records) and updated 2021-08-25 at f6cecb96a8bda785542f1c620462f0f4ca45ba86 (225,131 records). Both six-field TSV versions have no row-level source/enrichment marker; their README versions link CC BY-SA 3.0. Boku's pinned private dataset snapshot does not record which upstream MorphyNet commit was ingested. These facts make CogNet v2.0 a strong historical candidate, but do not prove exact use. The CogNet archive's Git blob SHA-1 is b09638b53749e78a643859e8aad63eb7970efe3d; this is not a SHA-256 checksum. The archive bytes were retrieved as base64 but not unpacked or independently hashed. Keep the potential NC-SA issue open and do not assign a definitive licence effect to all MorphyNet records. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md.


## CogNet v2 UKC/PanLex source-chain refinement (2026-12-14)

The 2021 CogNet paper states that v2 uses UKC and PanLex as meaning-pair inputs, with about 500,000 additional words from PanLex. It describes UKC as built from human-curated wordnets and Wiktionaries. The same paper identifies Etymological WordNet (built from 2013 Wiktionary), later Wiktionary etymological relations, Wiktionary IPA/WikTra and WALS as evidence sources. PanLex's current official Database License page declares CC BY-NC-SA 4.0 and written permission for commercial use; its 2014 paper described CC0 snapshots but warned that underlying source rights could limit reuse. The exact PanLex snapshot/terms applicable to CogNet v2, source IDs, UKC revision and component licences are not pinned. This is a transitive rights-chain question, not a finding that every upstream licence attaches to every CogNet/MorphyNet row. Keep LIC-08 open. See docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md.


## Linguabase CC0 source-chain and WordNet notice refinement (2026-12-14)

Linguabase declares CC0 1.0 but its public How It Was Built page describes 70+ source resources and calls WordNet a "public domain lexicon". Princeton's official WordNet page states that WordNet 3.0 is commercially usable under a specific licence, but the licence retains Princeton copyright and requires the copyright notice/disclaimer/statements on all copies and modifications. This is a permissive commercial-use licence, not a CC0/public-domain dedication. Linguabase does not identify the exact WordNet release or map the 70+ sources to tables, and its word_families table has no row-level source provenance. No WordNet use in word_families is proven, but if any WordNet material is included, its notice obligations may survive the Linguabase CC0 declaration. Keep LIC-10/LIC-11 open and preserve the default core/target-anchor-only use. See docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md.


## Open English WordNet 2025 dual-notice completeness (2026-12-14)

The exact reviewed OEWN 2025 release's `WNDB_License.txt` contains both the CC BY 4.0 notice for the Open English WordNet team and the Princeton WordNet 3.1 copyright/disclaimer notice. The Boku source manifest already records CC BY 4.0, attribution to both Princeton WordNet and the OEWN team, and Princeton WordNet as an upstream dependency. `THIRD_PARTY_NOTICES.md` Section 15 now reproduces the full source notice from the pinned release, in addition to the separate Princeton WordNet 3.1 notice in Section 3. This preserves the two-layer attribution and notice requirements for the exact 2025 archive; it does not alter the separate WordNet 3.1 upstream root-LICENSE discrepancy recorded elsewhere.

## MorphyNet / CogNet CC BY-NC-SA dependency (2026-12-14)

MorphyNet's paper explicitly uses CogNet as cognacy evidence for derivation enrichment. The paper reports a 3% English increase for its evaluated version (200,365 English derivation entries), but Boku's 225,131-row candidate matches a later 2021-08-25 coverage-upgrade file; the 3% statistic cannot be applied to Boku's snapshot. CogNet v2's 2021 README declares CC BY-NC-SA 4.0; a 2023 upstream edit changes the licence sentence from “This tool” to “This resource” while the CogNet-v2.0.zip Git blob remains unchanged. MorphyNet declares CC BY-SA 3.0. If the CogNet-based output is Adapted Material or includes all/substantial database contents, CC BY-NC-SA 4.0's NonCommercial and ShareAlike conditions may apply; CC BY-SA 3.0 is not listed as compatible by Creative Commons. The English TSV has no row-level source field, the exact CogNet snapshot is not pinned, and the legal character of inference versus protected extraction remains unresolved. The UniMorph derivation reformat and dependent Fixie material require downstream review. LIC-14 remains open; no rights status is upgraded. See `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`.

## CogNet v2 upstream PanLex / UKC source chain (2026-12-14)

CogNet v2 uses UKC and PanLex as input lexical databases and about 500,000 additional words from PanLex. PanLex's official database licence is CC BY-NC-SA 4.0 and requires written permission for commercial use. UKC was built from human-curated wordnets and Wiktionaries converted into wordnets; its current acknowledgements list many source projects. CogNet also uses Etymological WordNet and Wiktionary as direct etymological evidence. The exact historical source snapshots and per-row provenance are not available in the reviewed materials. This adds an upstream rights/authority question beyond CogNet's own CC BY-NC-SA 4.0 declaration. LIC-15 remains open; no source status is upgraded.

## UKC 2023 English catalogue cross-check (2026-12-14)

The LiveLanguage catalogue's English UKC Lexicon record (created/updated 2023-04-17) declares CC BY-NC-SA and lists Wiktionary 2022.01, CogNet 2.1, MorphyNet 2.0, Princeton WordNet 2.1, KinDiv and UniMet as provenance. The current UKC About page lists many more upstream wordnet and lexical-resource projects. This confirms a later UKC English release is a multi-source NC-SA resource, but it is not the 2021 UKC snapshot used by CogNet v2. Do not use the 2023 record as a proxy for the historical snapshot. The exact 2021 UKC licence and source-to-record mapping remain open under LIC-15.

## CogNet v2 PanLex contribution-count discrepancy (2026-12-14)

The CogNet v2 paper gives two different approximate counts for its PanLex input: Section 5 says about 500,000 additional words; Section 10 says about 800,000. The paper does not explain whether these represent different processing stages or an editorial inconsistency. Neither number should be treated as an exact count of PanLex records in CogNet v2. Exact snapshot and source mapping remain open under LIC-15.

## PanLex licence-layer reconciliation (2026-12-14)

PanLex's current database-level page declares CC BY-NC-SA 4.0 for the contents and organization of the database and requires written permission for commercial use. However, the 2014 PanLex paper describes monthly snapshots under CC0 1.0 while warning that source-level licences and ownership claims may limit reuse; PanLex's assimilation principles also say assimilated facts are made available under CC0; and its source registry tracks permission-kind and rights text for individual sources. These statements may apply to different layers (database compilation/organization, assimilated facts, and source materials). The exact PanLex snapshot and source IDs used by CogNet v2 are unknown, so LIC-15 must reconcile the layers rather than applying one licence to every fact.


## Historical Wiktionary revision licensing in CogNet v2 (2026-12-14)

Do not apply the current Wiktionary CC BY-SA 4.0 notice retroactively to the source versions described by CogNet v2. Wikimedia's 29 June 2023 transition states that newly edited material moves to CC BY-SA 4.0 while older revisions remain CC BY-SA 3.0. The CogNet v2 paper is from 2021 and identifies EWN mined from the 2013 English Wiktionary version; both source dates predate the transition. CC BY-SA 3.0 is therefore the stronger baseline for those historical Wiktionary revisions, subject to exact revision and external-material checks. The exact EWN archive licence notice has not yet been directly recovered. This is a version-specific provenance clarification, not a rights clearance.

The CC BY-SA 3.0 adaptation clause allows the same licence or a later version with the same licence elements. CC BY-NC-SA 4.0 adds a NonCommercial element, so it should not be assumed to be an automatically permitted downstream licence for an adaptation of BY-SA 3.0 material. The actual legal classification of CogNet's inference, compilation and database use remains unresolved. Keep LIC-15 open and do not upgrade any source rights status.

Sources: Creative Commons transition announcement (2023-06-29), https://creativecommons.org/2023/06/29/wikipedia-moves-to-cc-4-0-licenses/; Wikimedia Foundation announcement, https://diff.wikimedia.org/2023/06/29/stepping-into-the-future-wikimedia-projects-transition-to-creative-commons-4-0-license/; Wikimedia FAQ on old revisions, https://meta.wikimedia.org/wiki/Terms_of_use/Creative_Commons_4.0/FAQ/en; CC BY-SA 3.0 legal code, https://creativecommons.org/licenses/by-sa/3.0/legalcode.en.
