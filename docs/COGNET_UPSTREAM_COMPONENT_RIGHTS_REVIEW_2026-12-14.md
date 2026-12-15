# CogNet v2 upstream component rights and provenance review

Date: 2026-12-14  
Branch: research/dataset-integration-2026-12-12  
Status: source-chain research for qualified rights review; not a legal opinion or clearance.

## Executive finding

CogNet v2 is not a single-origin cognate list. Its 2021 paper identifies UKC and PanLex as the multilingual lexical databases supplying cross-language meaning pairs, with Wiktionary and Etymological WordNet supplying direct etymological evidence and Wiktionary-derived phonetic/transliteration data contributing additional evidence. The paper describes a layered evidence system rather than a simple copied word list.

The CogNet v2.0 repository README at commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a declares CC BY-NC-SA 4.0. The current official PanLex Database License page also declares CC BY-NC-SA 4.0 and requires written permission for commercial use. However, PanLex's 2014 research paper described monthly snapshots as CC0 1.0 and warned that source-level rights could still limit some uses. The exact PanLex snapshot and terms applicable to the 2021 CogNet v2 build are not identified. UKC's exact 2021 revision and source-specific licence schedule are also not pinned in the CogNet materials reviewed.

This establishes additional provenance and permission questions. It does not establish that every upstream licence attaches to every CogNet pair, or that every MorphyNet derivation inferred using CogNet is an adaptation of all of CogNet's inputs. Qualified review is required.

## CogNet v2 construction evidence

The 2021 paper, A large and evolving cognate database (published 2021-05-30), states:

- CogNet v2 contains about 8.1 million sense-tagged cognate pairs across 338 languages and 35 writing systems.
- Its second version relies on UKC and PanLex as multilingual lexical databases for pairs sharing a meaning.
- UKC included lexicons and lexico-semantic relations for over 1,100 languages, over 2 million words and over 3 million language-specific word meanings.
- UKC was built from human-curated wordnets and Wiktionaries converted into wordnets.
- CogNet added about 500,000 additional words retrieved from PanLex and aligned to UKC concepts.
- For direct etymological evidence, CogNet used Etymological WordNet and Wiktionary. Etymological WordNet had been automatically built from the 2013 Wiktionary version and supplied 94,832 cross-lingual etymological relations; Wiktionary reuse increased the total etymological relations to 673,000.
- Human-provided Wiktionary IPA transcriptions were converted to ASJP for phonetic similarity.
- The authors' WikTra transliteration tool was compiled from information collected from Wiktionary.
- Geographic proximity evidence used WALS.

The paper describes CogNet's output as annotated according to the type of evidence, distinguishing direct etymological evidence from indirect evidence. Its algorithm also applies transitive closure. This matters for linguistic interpretation: a cognate pair can be supported by a combination of semantic, etymological, phonetic, orthographic, geographic and transitive evidence, not necessarily a direct etymological assertion.

## Source-specific rights evidence

### CogNet v2.0

The CogNet v2.0 archive entry was committed to kbatsuren/CogNet on 2021-03-21 at commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a. The README at that exact commit describes 8.1 million cognate pairs and declares CC BY-NC-SA 4.0. The archive Git blob SHA-1 is b09638b53749e78a643859e8aad63eb7970efe3d; this is a Git object identifier, not an independently calculated archive SHA-256.

### PanLex

The current official PanLex Database License page says the database is provided under CC BY-NC-SA 4.0 and that commercial use is permitted only with written permission from PanLex. The page supplies a required attribution statement for licensed PanLex material.

The 2014 paper PanLex: Building a Resource for Panlingual Lexical Translation says monthly snapshots were offered under CC0 1.0. In the same passage, it cautions that the thousands of underlying sources' licence terms and ownership claims may limit some uses of PanLex snapshots. It also says each source's database record includes a licence category and any claim/grant quoted from source documentation, where present.

These statements must be reconciled by snapshot date and version. The CogNet v2 paper identifies PanLex as an input but does not identify the exact PanLex snapshot, the snapshot's licence notice, or the source records contributing the additional 500,000 words. Do not assume the 2014 CC0 statement applies to the 2021 snapshot, and do not assume the current CC BY-NC-SA 4.0 page proves the exact terms for the historic snapshot without further evidence.

### Universal Knowledge Core (UKC)

The CogNet paper describes UKC as a curated multilingual resource built from wordnets and Wiktionaries converted into wordnets. The current UKC about page acknowledges a broad set of source resources but the reviewed page does not provide one blanket data licence or a source-by-source rights schedule for the 2021 UKC snapshot used by CogNet. The exact UKC version and the licences of the component wordnets/Wiktionaries used by CogNet v2 remain unverified.

### Wiktionary and Etymological WordNet

The CogNet paper states that Etymological WordNet was automatically built from the 2013 Wiktionary version and contributed 94,832 cross-lingual etymological relations. It further states that direct Wiktionary etymology reuse increased the number of relations to 673,000. Wiktionary-derived IPA and WikTra transliteration information also contribute to CogNet's evidence pipeline. The exact Wiktionary revisions, Etymological WordNet archive and applicable licence notices used in the 2021 CogNet build are not pinned in the CogNet v2 README or archive entry.

## Relationship to MorphyNet

MorphyNet's 2021 paper uses CogNet cognate pairs as evidence for deriving new derivational relations across languages. CogNet's source chain therefore matters to the MorphyNet rights review, but the relationship is not equivalent to copying all UKC, PanLex, Wiktionary or Etymological WordNet rows into MorphyNet. The MorphyNet paper describes inference from cognate correspondences and an observed derivation pattern in another language.

Questions for counsel include whether the relevant CogNet/UKC/PanLex material is incorporated into inferred MorphyNet output in a manner that triggers licence conditions, whether any non-commercial restriction applies to the output, and whether a given output is an adaptation or an independently generated inference. Do not make that legal classification by assumption.

## Open questions for qualified review

1. Which exact PanLex snapshot and licence terms did CogNet v2 use when it was generated?
2. Did CogNet use PanLex's CC0 snapshot terms, the later CC BY-NC-SA 4.0 database terms, or a separate permission arrangement for the relevant 2021 snapshot?
3. Which PanLex source IDs contributed the approximately 500,000 words added to UKC concepts, and do their individual rights statements restrict reuse?
4. Which exact UKC release/revision did CogNet v2 use, and what source-specific licence/permission applied to its component wordnets and Wiktionaries?
5. Which Etymological WordNet archive and Wiktionary dump/revision supplied the 2013-based and later etymological evidence?
6. Which CogNet output partition was used by MorphyNet: direct-only, direct-plus-transitive, or the full direct-and-indirect cognate set?
7. Does the CogNet evidence type survive in the file consumed by MorphyNet, or was it discarded before derivation enrichment?
8. Which licence obligations, if any, propagate to the inferentially generated MorphyNet rows and downstream UniMorph/Fixie material?

## Current Boku disposition

- Keep CogNet recorded as a secondary upstream dependency of MorphyNet derivation enrichment.
- Keep CogNet v2.0 as a strong historical candidate, not a confirmed exact input identity.
- Keep the PanLex and UKC component rights chain unresolved.
- Do not treat PanLex's historical CC0 snapshot statement and current CC BY-NC-SA 4.0 database page as interchangeable; establish the exact 2021 snapshot and applicable terms.
- Do not infer that every CogNet or MorphyNet row inherits every upstream source licence.
- Keep MorphyNet English derivations, UniMorph's derivation reformat and Fixie's MorphyNet-derived segmentation gated from public/commercial distribution pending qualified review.
- Do not propagate the CogNet issue to unrelated UniMorph inflection/segmentation features without evidence.
- No source rights state or production approval is changed by this report.

## Sources

- CogNet 2021 paper: https://link.springer.com/article/10.1007/s10579-021-09544-6
- CogNet v2.0 commit: https://github.com/kbatsuren/CogNet/commit/819c3aeb373ec66621a7ea6b74ff082a91d8b03a
- PanLex Database License: https://panlex.org/license/
- PanLex 2014 paper: https://scispace.com/pdf/panlex-building-a-resource-for-panlingual-lexical-v1e6jbk9ie.pdf
- PanLex source registration documentation: https://dev.panlex.org/source-registration/
- PanLex assimilation principles: https://dev.panlex.org/assimilation-principle/
- UKC about page: https://ukc.datascientia.eu/about
- CC BY-NC-SA 4.0 legal code: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode

## Disposition

CogNet v2's use of UKC and PanLex, and its additional Wiktionary/Etymological WordNet evidence, is confirmed by its 2021 paper. The exact UKC/PanLex snapshots and component permissions remain unresolved. Keep this as a transitive rights-chain issue for qualified review; do not assign a blanket legal effect to all CogNet or MorphyNet rows.

## CogNet v2 licence and MorphyNet downstream-use finding (2026-12-14)

The public CogNet repository's 2021 README explicitly declares CC BY-NC-SA 4.0. The 2021-03-21 CogNet-v2.0.zip archive is present in the repository history, and the 2021-08-12 README describes v2 as 8.1M cognates across 338 languages. MorphyNet's paper uses CogNet as evidence for derivation enrichment and reports a 3% increase for English, while MorphyNet's README declares CC BY-SA 3.0. The precise CogNet archive used and the legal effect of using it as inference evidence remain unresolved. See `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`; LIC-14 remains open.


## Official UKC English release confirms a non-commercial source mix (2026-12-14)

The DataScientia Foundation's official LiveLanguage catalogue lists an English UKC Lexicon version 1.0 created and last updated 2023-04-17. It declares CC BY-NC-SA 4.0 and reports 134,487 words, 110,485 synsets, 142,462 senses, 70,631 sense relations and 88,146 synset relations. Its provenance metadata lists Wiktionary 2022.01, CogNet 2.1, KinDiv 1.0, UniMet 1.0, MorphyNet 2.0 and Princeton WordNet 2.1 (the page repeats the Princeton entry). The UKC About page separately acknowledges a broad source set including multiple wordnets, Wiktionary, CogNet, MorphyNet and Princeton WordNet.

This is a later 2023 UKC English release, not the exact 2021 UKC snapshot used by CogNet v2. The presence of CogNet 2.1 and MorphyNet 2.0 in the 2023 provenance must not be projected backward into the 2021 build; it does, however, establish that the later English UKC resource is explicitly non-commercial and has a mixed upstream source chain. The exact historical UKC snapshot and licence applicable to CogNet v2 remain unresolved. Preserve the distinction between (a) CogNet v2's documented 2021 UKC/PanLex inputs and (b) the later 2023 UKC English release's own CC BY-NC-SA 4.0 provenance record.


## Licence wording and archive identity refinement (2026-12-14)

The CogNet README at the 2021-08-12 revision says "This tool is available under" CC BY-NC-SA 4.0. The 2023-06-15 README update changes only "tool" to "resource" in that licence sentence. The CogNet-v2.0.zip archive remains identical at Git blob SHA `b09638b53749e78a643859e8aad63eb7970efe3d` across both trees. This later author edit strengthens the reading that the NC-SA declaration covers the CogNet data resource. It still does not establish which exact archive MorphyNet consumed or determine the legal effect of using cognate pairs as evidence for inferred derivations. See `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`; LIC-14 remains open.


## CogNet v2.0 archive and licence statement contemporaneous with MorphyNet (2026-12-14)

The CogNet README update commit `3e6054fab8efd5fef9c73d6f316a390a6d7f350b` (2021-08-12) expressly describes 8.1 million cognate pairs and declares CC BY-NC-SA 4.0. Its tree contains `CogNet-v2.0.zip` (47,162,529 bytes; Git blob SHA-1 `b09638b53749e78a643859e8aad63eb7970efe3d`), the same blob as the March 2021 archive entry. This is a contemporaneous licence statement and data archive candidate for MorphyNet's August 2021 enrichment. The MorphyNet paper was published 2021-08-05 and its English TSV received a coverage update 2021-08-25, so the timing and 8.1M scale are consistent. No MorphyNet build manifest or author statement ties this exact archive to the enrichment run; keep it a strong candidate, not confirmed identity. The blob SHA-1 is not a SHA-256 checksum, and no independent archive hash was computed.


## UKC chronology constrains the historical CogNet v2 input (2026-12-14)

The official UKC home page gives a release timeline: UKC went online in February 2021; it had a major update in August 2021; more than 500,000 Wiktionary words were imported in February 2022; and fine-grained provenance for words, concepts, lexical gaps and relations was introduced in October 2023. The CogNet-v2.0.zip archive object was committed to the CogNet repository in March 2021, before the August 2021 UKC update and long before the 2022 Wiktionary import and 2023 fine-grained provenance. The 2023 English UKC Lexicon v1.0's CC BY-NC-SA 4.0 licence and provenance list therefore cannot be treated as the exact licence/source manifest for the UKC snapshot used to build CogNet v2. The most plausible timeline is a pre-August 2021 UKC snapshot plus PanLex data, but the exact snapshot date, source versions and licence terms remain unverified. The later 2023 UKC provenance includes CogNet 2.1 and MorphyNet 2.0; this later feedback loop must not be projected backwards into the 2021 CogNet v2 build.

## CogNet v2 multi-source upstream rights chain (2026-12-14)

The 2021 CogNet paper states that v2 uses UKC and PanLex as input lexical databases, with about 500,000 additional words retrieved from PanLex. It uses Etymological WordNet and Wiktionary as direct etymological evidence; EWN itself was mined from the 2013 Wiktionary version. The paper says UKC was built from human-curated wordnets and Wiktionaries converted into wordnets. PanLex's official database licence is CC BY-NC-SA 4.0 and expressly says commercial use requires written permission. The current UKC acknowledgement page lists many upstream projects, including Princeton WordNet, Open English WordNet and Wiktionary. CogNet's output evidence field does not provide per-row source IDs. The exact historical UKC/PanLex snapshots and source-to-record mapping are not pinned. See `docs/COGNET_V2_UPSTREAM_SOURCE_RIGHTS_REVIEW_2026-12-14.md`; LIC-15 remains open.

## PanLex licence-layer caveat (2026-12-14)

The current PanLex Database License page declares CC BY-NC-SA 4.0 for the database contents and organization and requires written permission for commercial use. The 2014 PanLex paper described monthly snapshots under CC0 1.0 but warned that source-level licence terms and ownership claims may limit reuse. PanLex's assimilation principles say assimilated data are made available under CC0, while source-registration documentation tracks individual source permissions. These statements may describe different layers; the exact 2021 PanLex snapshot and source IDs used by CogNet v2 are not known. Do not treat the current database-level licence as a definitive licence for every individual PanLex fact, and do not treat the 2014 CC0 statement as overriding source-level rights. LIC-15 remains open.


## MorphyNet's explicit CogNet inference dependency (2026-12-16)

A direct re-check of the MorphyNet primary paper clarifies an important distinction for the upstream review. MorphyNet is not described as a purely Wiktionary-extracted list. Its method explicitly uses CogNet cognate pairs to infer derivational relations in a language when a corresponding derivation is attested in another language. The paper formalizes this as a combination of (1) a cognate pair between source words, (2) a cognate pair between target words, (3) a cognate relationship between affixes, and (4) an observed derivation in the other language. The paper gives Portuguese *acusar/acusação* and English *accuse/accusation* as an example.

The public MorphyNet README separately lists Wiktionary language sources and declares CC BY-SA 3.0 for the distributed resource. These statements are not contradictory: the README describes the resource's source collections and declared distribution licence, while the paper documents a cross-lingual inference mechanism that depends on CogNet. The inference method means the CogNet source chain remains relevant to a subset of MorphyNet derivations even where no CogNet row is reproduced verbatim.

Important limits:
- The paper does not establish that every MorphyNet derivation is CogNet-inferred. Directly attested derivations and inferred derivations must not be conflated.
- The paper's method description alone does not identify which individual English TSV rows were inferred, nor quantify the inferred subset.
- The public README's CC BY-SA 3.0 declaration is evidence of MorphyNet's own stated distribution terms, but it does not by itself resolve the legal effect, if any, of using CC BY-NC-SA 4.0 CogNet evidence to generate a subset of output relations.
- The CogNet upstream chain documented above includes UKC, PanLex, Etymological WordNet and Wiktionary. Those upstream questions remain unresolved and are not automatically cleared by MorphyNet's README.
- Do not apply a blanket legal conclusion to all 225,131 English derivational records. Obtain row-level inference provenance or author clarification, then have qualified rights review determine whether any inferred subset is restricted.

Operational treatment for Boku remains unchanged: MorphyNet English derivations are research candidates only, not cleared production data. Preserve MorphyNet provenance and any available evidence type; if row-level direct/inferred status is unavailable, mark the relation's lineage as unresolved rather than asserting it is directly sourced from Wiktionary. No records are promoted or imported by this clarification.

Primary sources:
- MorphyNet paper (method and CogNet inference rule): https://aclanthology.org/2021.sigmorphon-1.5/ and https://iris.unitn.it/bitstream/11572/313146/1/MorphyNet_SIGMORPHON%282%29.pdf
- MorphyNet repository README (source list and declared CC BY-SA 3.0): https://github.com/kbatsuren/MorphyNet
- CogNet v2 upstream rights review: docs/COGNET_V2_UPSTREAM_SOURCE_RIGHTS_REVIEW_2026-12-14.md
