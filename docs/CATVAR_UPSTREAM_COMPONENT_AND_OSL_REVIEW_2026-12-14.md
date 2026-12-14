# CatVar upstream-component and OSL 1.1 review

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Status: evidence refinement for qualified rights review; not a legal opinion or clearance.

## Executive finding

CatVar 2.1 identifies itself as a University of Maryland resource © 2003 and licensed under Open Software License 1.1 (OSL-1.1). Its own source inventory shows that the database is a composite resource assembled from multiple upstream materials and manually supplied pairs. The OSL notice on CatVar therefore does not, by itself, establish that every incorporated upstream component was owned by the CatVar licensor or sublicensed to it on terms permitting the downstream use under consideration.

Keep CatVar excluded from public graph exports, fingerprint arrays and production data. Preserve the existing `research_only_licence_review_pending` manifest state. Do not infer that OSL-1.1 is invalid, that any upstream licence necessarily conflicts, or that the data are cleared. Those are questions for qualified review.

## Primary evidence

The CatVar 2.1 upstream repository README identifies the resource as © 2003 University of Maryland, All Rights Reserved, licensed under OSL 1.1. It enumerates the release files and cites Habash and Dorr's 2003 work.

The same README's source inventory attributes components as follows:

| Component named by CatVar | Attribution stated by CatVar | Review implication |
|---|---|---|
| WordNet 1.6 word/POS lists | Nizar Habash, University of Maryland, from WordNet 1.6 | Trace the exact WordNet 1.6 release and its applicable notice/terms; do not substitute Boku's separate WordNet 3.1 review. |
| Brown Corpus words | Nizar Habash, University of Maryland, from Brown Corpus | Trace the exact Brown subset/version and permission terms; compare with the separate Brown evidence already recorded for syllpos, without assuming identical files or processing. |
| ENGLEX words | Nizar Habash, University of Maryland, from ENGLEX | Identify the original ENGLEX licence/permission and whether CatVar's redistribution rights cover the extracted material. |
| NOMLEX pairs | Greg Martin, University of Maryland, from NOMLEX | Identify the exact NOMLEX release, source rights and the scope of the extraction permission. |
| LCS verb lexicon words | Nizar Habash, University of Maryland, from LCS Verb Lexicon | Identify the underlying LCS resource and applicable rights. |
| LDOCE pairs | Rebecca Green, University of Maryland, from LDOCE | Identify the exact Longman dictionary edition and extraction/redistribution permission. |
| ENGLEX pairs | Nizar Habash, University of Maryland, from ENGLEX | Same ENGLEX rights-chain question as above. |
| Additional pairs | Nizar Habash, University of Maryland (extensions) | Establish authorship and whether any third-party material is embedded in the extensions. |
| Porter stemmer | Listed in CatVar's description of its development methods | Determine whether the stemmer contributes only to the construction method or whether any code/output is included in the distributed files. Do not treat a methodological reference as proof of embedded code. |

CatVar's web description also names the Brown Corpus section of the Penn Treebank, PC-Kimmo/ENGLEX, NOMLEX, LDOCE, WordNet 1.6, LCS Verb and Preposition databases, and the Porter stemmer among its development resources. It reports that the second release contains 63,146 clusters and 109,807 words. These figures describe the source resource, not Boku's normalized output.

## OSL-1.1 provisions relevant to Boku

The SPDX-published OSL-1.1 text provides several material provisions:

- Section 1(c) requires copies of the Original Work or Derivative Works that are distributed to the public to be licensed under OSL-1.1.
- Section 3 addresses machine-readable source-code availability for the Original Work.
- Section 4 says the licence grants no rights to the licensor's intellectual property except as expressly stated.
- Section 5 defines External Deployment to include making the Original Work or Derivative Works available as an application intended for use over a computer network, and treats external deployment of a Derivative Work as a distribution under OSL-1.1.
- Section 6 requires retention of specified notices and a prominent attribution notice in the source code of Derivative Works.
- Section 7 contains a licensor warranty that copyright is owned by the licensor or that the Original Work is distributed under a valid current licence from the copyright owner.

These clauses make a hosted Boku feature a relevant scenario to put before counsel if it uses CatVar-derived material. They do not answer whether Boku's particular normalized clusters or extracted relations are a Derivative Work, whether an independent compilation/collection analysis applies, or whether all upstream components were properly licensed to the CatVar distributor.

## Questions for qualified rights review

1. What exact CatVar 2.1 files and revision were used in Boku, and do their embedded headers/signatures match the published University of Maryland release?
2. Does the University of Maryland OSL-1.1 notice cover the complete composite database, including each upstream extraction, or are any components separately permissioned/restricted?
3. For WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS and LDOCE, what exact source editions and rights/permissions were in force when CatVar 2.1 was assembled and distributed?
4. Does the CatVar licensor's warranty in OSL-1.1 section 7 provide adequate basis for the particular upstream extracts, or is separate evidence/permission needed?
5. Does Boku's transformation of CatVar clusters into typed word-family candidate assertions constitute a Derivative Work under OSL-1.1, an unmodified/modified copy, or a separate collection? What evidence supports that classification?
6. If a covered Derivative Work is made available through Boku's network-hosted application, what source-code, licence, attribution, assent and notice steps would be required under OSL-1.1?
7. Can CatVar be technically and legally isolated from CC BY-SA, CC BY, CC0 and legacy source partitions without imposing incompatible terms or misleading recipients?
8. If the upstream component rights cannot be established, should CatVar be excluded entirely, or can a separately permissioned subset be identified with reliable component-level provenance?

## Additional source-structure finding (2026-12-15)

The official CatVar 2.1 README exposes source signatures on the main database rows and documents the source bit/signature mapping. Its main resource is a composite of WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS, LDOCE and Habash extensions. The README also describes a separate supplementary verb-preposition database, built solely from the LCS verb/preposition lexicon. The original CatVar paper explicitly says this supplementary database is kept separate because verb-preposition clusters are not typically morphologically related.

This matters to Boku's feature model:
- Keep the main CatVar database and the prep-verb supplement as distinct source partitions.
- Never convert prep-verb cluster membership into a WordCard word-family or prefix/suffix relation.
- Preserve the main database's source signature as provenance. A source signature is a lineage hint, not a licence grant or proof that a row contains only one upstream source.
- Do not use CatVar membership as independent corroboration for WordNet 1.6-derived relations.
- Do not infer that the signature can resolve embedded-source rights without exact component-level permission evidence.

Primary evidence:
- Official CatVar 2.1 README and source inventory: https://github.com/nizarhabash1/catvar
- Official CatVar project description: https://clipdemos.umiacs.umd.edu/catvar/
- Habash and Dorr, 2003 paper: https://aclanthology.org/2003.mtsummit-systems.9/

The README reports 63,146 clusters and 109,807 words for the second release, while its detailed file inventory reports 51,972 clusters and 82,675 unique words for the main CatVar file and a separate 242-cluster/261-unique-word prep-verb file. These are different release/profile scopes, not interchangeable totals. The prep-verb source table also describes 635 pair records, so row counts, pair counts, cluster counts and unique-word counts must not be conflated.

## Technical and product controls retained

- CatVar remains excluded from graph JSONL and aggregate fingerprint arrays; no runtime override is authorized.
- CatVar may remain in internal source accounting and research-only candidate inspection subject to the existing access controls.
- No CatVar-derived relation is accepted or imported into production.
- No source licence or rights status is upgraded by this report.
- Do not combine CatVar-derived records into a single unqualified export with CC BY-SA or other source partitions.
- Preserve the CatVar source ID, exact revision/file locators, source signatures and source-component lineage if the private evidence permits. Do not publish raw private source payloads or signature/hash arrays.

## Sources

- CatVar 2.1 repository and source inventory: https://github.com/nizarhabash1/catvar
- CatVar project description and component list: https://clipdemos.umiacs.umd.edu/catvar/
- SPDX text of Open Software License 1.1: https://spdx.org/licenses/OSL-1.1.html
- Habash and Dorr, *A Categorial Variation Database for English* (NAACL 2003): https://aclanthology.org/N03-1013/
- Habash and Dorr, *CatVar: a database of categorial variations for English* (MTSummit 2003): https://aclanthology.org/2003.mtsummit-systems.9/

## Disposition

This evidence makes the CatVar rights question more specific, not resolved. Keep `catvar` at `research_only_licence_review_pending`; keep it out of public exports and production. No legal conclusion, upstream component permission, or product-owner approval is inferred.
