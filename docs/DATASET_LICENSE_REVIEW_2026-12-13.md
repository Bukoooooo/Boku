# Boku Dataset License and Redistribution Review

**Date:** 2026-12-13  
**Scope:** Research assessment of source-license obligations before any dataset-derived assertions are copied into Boku's public website or repository.  
**Status:** Risk register, not legal advice or a final legal opinion.

## Executive finding

The eight research datasets do not share one license. They include CC0, CC BY 4.0, CC BY-SA 3.0 and Open Software License 1.1. Etymology-DB also distinguishes CC BY-SA 3.0 for its data from Apache 2.0 for its code. Boku's GitHub repository currently has no declared repository-level license (GitHub reports `license: null`; no root `LICENSE` file was found).

**Do not publish the normalized candidate assertions as one unqualified dataset or relabel all of them under a single Boku license.** Keep each assertion's source, license, attribution and lineage attached. CatVar-derived output should remain research-only until OSL 1.1 applicability and compatibility are reviewed.

## Source license inventory

| Source | License identified | Key obligations / handling | Research disposition |
|---|---|---|---|
| CatVar 2.1 | Open Software License 1.1 | The license text requires distributed copies of the Original Work and Derivative Works to be licensed under OSL 1.1 and contains source-code availability provisions. Whether extracted lexical clusters constitute a derivative work of this dataset is not resolved. | **Hold from public export.** Keep as internal research candidates pending legal review. |
| MorphyNet | CC BY-SA 3.0 | Attribution, license link, indication of changes; distributed adaptations must use CC BY-SA 3.0 or an applicable same-elements license. | Preserve source attribution and share-alike status on any distributed adaptation. |
| UniMorph English | CC BY-SA 3.0 | Same CC BY-SA obligations. Its derivation table is a near-copy/reformat of MorphyNet in this snapshot, so do not count it as independent corroboration. | Preserve its own source attribution, but keep lineage linked to MorphyNet. |
| Fixie | CC BY-SA 3.0 | Attribution and share-alike for adaptations. Its derivational segmentation lineage derives from MorphyNet. | Keep separate source metadata and lineage; do not describe it as independent confirmation. |
| MorphoSeg English | CC BY-SA 3.0 | Attribution, license link, changes noted; share-alike may apply to adaptations. | Attribute both `browndw/morphoseg-en` and the original Prazak et al. (2021) Zenodo release, DOI 10.5281/zenodo.5172856. The historical `val` file's exact upstream identity is verified; keep it separate from current configured splits pending role clarification. |
| Etymology-DB data | CC BY-SA 3.0 | Attribution and share-alike for adaptations. | Keep data license distinct from the repository's code license. |
| Etymology-DB code | Apache 2.0 | Preserve license and notices; Apache 2.0 applies to code, not automatically to the parsed data. | Do not use Apache 2.0 as the data license. |
| Open English WordNet | CC BY 4.0 | Attribution, license link, indicate modifications; no share-alike condition. The private snapshot is an exact match to official 2025-edition. | Suitable for source-specific use if attribution and change notices are retained. |
| Linguabase | CC0 1.0 Universal | Public-domain dedication / waiver to the extent permitted; retain provenance and quality metadata as good practice. | Lowest licensing friction; quality and duplicate review still apply. |
| Existing Boku word-frequency compilation | CC BY 3.0, as stated in the upstream word-list README | Attribution, licence link, indicate changes. Upstream README identifies Google Books Ngram English 2012-07-01 as its data source. | Attribution added to `THIRD_PARTY_NOTICES.md` on this research branch. |
| Existing Simple English Dictionary data | Both the Simple English Dictionary and referenced Tushar Dictionary repositories publish MIT licences. The README traces the data to files uploaded to Dropbox. | Include each applicable copyright and permission notice, but first confirm the licence scope for the repackaged corpus. Repository-level MIT metadata alone does not establish the rights of every upstream entry. | Hold data redistribution pending provenance/rights confirmation. |

## Important license distinctions

### CC BY-SA 3.0

CC BY-SA permits sharing and adaptation, including commercial use, subject to attribution and share-alike conditions. It distinguishes an **Adaptation** from a **Collection**: assembling separate, independent works in an unmodified collection does not automatically make the entire collection an adaptation. The correct classification of Boku's extracted lexical relations and combined database is fact-specific and is not determined by this memo.

For any distributed adaptation, retain the required attribution and modification notice, include the license URI, and do not add restrictions that prevent recipients from exercising the CC BY-SA rights. Keep the CC BY-SA-derived records identifiable rather than hiding them in a single undifferentiated data file.

### CC BY 4.0 and CC BY 3.0

These licenses require appropriate credit, a link to the license and an indication of modifications when the material is shared. They do not impose the CC BY-SA share-alike condition. The attribution can be provided in a reasonable manner appropriate to the medium, but Boku should preserve record-level source links so an attribution page can identify which records came from which dataset.

### Open Software License 1.1

OSL 1.1 states that distributed copies of the Original Work and Derivative Works must be licensed under OSL 1.1, and it contains source-code availability requirements. CatVar is a lexical cluster dataset rather than ordinary application code, so the scope of those provisions for extracted cluster membership needs legal interpretation. Do not assume that OSL 1.1 can be combined with CC BY-SA-derived material under one license.

### CC0 1.0

CC0 is a public-domain dedication and waiver to the extent permitted by law, with a fallback license. Linguabase's CC0 status does not remove the value of preserving its provenance, source revision and model-estimate warnings.

## Boku repository status

- GitHub repository metadata reports no recognized license.
- No root `LICENSE` file was found on `main`.
- The README currently documents the word-frequency compilation as CC BY 3.0 and dictionary data as repackaged from MIT-licensed repositories.
- A missing repository license does not cancel the source licenses attached to imported data. Code licensing and data licensing should be decided separately.

## Required technical controls before public data release

1. **Keep per-assertion provenance.** Retain `dataset_id`, `dataset_version`, `source_file`, `source_record_locator`, `source_record_hash`, `licence_id`, `attribution_id`, `source_url` and `lineage_group`.
2. **Generate source-specific attribution material.** Include creator/project, dataset title, upstream URL, exact release/revision, license URI and a concise change description.
3. **Do not apply one license to every source.** A Boku code license cannot override CC BY-SA, CC BY, OSL or MIT obligations attached to data.
4. **Keep CatVar out of public export** until OSL 1.1 treatment is resolved.
5. **Keep raw source datasets private.** The current workflows publish only aggregate counts and locator/hash-only review queues; continue that boundary.
6. **Do not import unapproved candidates into production.** Licensing compliance does not imply linguistic validation.
7. **Separate code and data notices.** If a Boku code license is chosen later, publish separate data-source and third-party license notices.

## Current implementation status

- The assertion schema stores a license ID, attribution ID and lineage group on every assertion.
- The source manifest records each dataset's license and attribution.
- A follow-up audit verified and added the CMU Pronouncing Dictionary notice and top-English CC BY 3.0 attribution to `THIRD_PARTY_NOTICES.md` on this research branch. The Simple English Dictionary chain remains pending rights confirmation; see `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md` and `docs/THIRD_PARTY_NOTICES_PROPOSED_ADDITIONS_2026-12-13.md`.
- The Open English WordNet snapshot is pinned to the exact 2025-edition release.
- Etymology-DB data and code licenses are recorded separately.
- MorphyNet, UniMorph and Fixie derivation lineage is explicitly linked to avoid false independent-source counts.
- No raw source dataset files or normalized lexical payloads have been committed to the public Boku repository.
- CatVar is unconditionally blocked from graph JSONL and aggregate fingerprint arrays; no runtime override exists. Assertion/source counts may remain for research accounting only.
- No research data has been merged into `main` or published to the live site.

## Official license references

- [CC BY-SA 3.0 legal code](https://creativecommons.org/licenses/by-sa/3.0/legalcode)
- [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode)
- [CC BY 3.0 legal code](https://creativecommons.org/licenses/by/3.0/legalcode)
- [CC0 1.0 legal code](https://creativecommons.org/publicdomain/zero/1.0/legalcode)
- [Open Software License 1.1 (SPDX)](https://spdx.org/licenses/OSL-1.1.html)
- [MIT License](https://opensource.org/license/mit/)
- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)

## Decision still required

Before any public data release, obtain a jurisdiction-aware legal review of (a) whether the extracted CC BY-SA relation/segmentation data are adaptations or part of a collection, (b) whether CatVar OSL 1.1 applies to the extracted cluster assertions and how it interacts with the other source partitions, and (c) the separate license to use for Boku's own code and original data. Until then, the technical pipeline should continue preserving source-specific license metadata and keep all outputs review-only.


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


## WordNet 3.1 registry corroboration (2026-12-13)

A further version-specific check found that the NLTK data registry separately lists package id `wordnet31`, version 3.1, with Princeton's WordNet 3.1 / Copyright 2011 notice and a Princeton-style database licence declaration. The registry gives the `wordnet31.zip` package SHA-256 as `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`. This is independent corroboration that WordNet 3.1 has a version-specific 3.1/2011 notice. It does **not** establish that Boku's legacy files were generated from this exact NLTK archive.

Princeton's currently surfaced official license page still presents the WordNet 3.0 license text, while the pinned `moos/wordnet-db` database files embed a 3.1/2011 notice and its root `LICENSE` remains 3.0/2006. The upstream package README identifies its data as WordNet 3.1 and points to that root file. The contradiction therefore remains an upstream packaging/documentation inconsistency, not a reason to substitute the package's MIT code licence for the database notice.

**Disposition unchanged:** retain the 3.1/2011 data notice already reproduced in `THIRD_PARTY_NOTICES.md`; retain the 3.0/2006 root-file mismatch in the evidence record; keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. No licence status is upgraded and no legal clearance is inferred.

Evidence:
- NLTK data registry, `wordnet31` entry: https://github.com/nltk/nltk_data/blob/gh-pages/index.xml
- Princeton WordNet license and commercial-use page: https://wordnet.princeton.edu/license-and-commercial-use
- `moos/wordnet-db` README: https://github.com/moos/wordnet-db
- `moos/wordnet-db` root LICENSE: https://github.com/moos/wordnet-db/blob/master/LICENSE


## Superseding WordNet 3.1 notice-chain correction (2026-12-14)

The earlier interpretation in this document that the WordNet 3.0 title may simply be the license-text version intentionally supplied for WordNet 3.1 is superseded by the later source-file inspection. The pinned `moos/wordnet-db` package identifies its database as WordNet 3.1; eight of its nine database/index files embed a Princeton WordNet 3.1 / Copyright 2011 notice, while the package root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry corroborates a 3.1/2011 notice and a package checksum, but does not prove the exact historical archive used by Boku. Princeton's official page publishes the 3.0 license text. Preserve both pieces of evidence, do not relabel the database as 3.0, and keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. The wrapper package's MIT licence is not a database licence. This correction does not change any rights status or grant redistribution permission.
