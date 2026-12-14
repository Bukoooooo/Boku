# CogNet v2 upstream source-rights and provenance review

Date: 2026-12-14  
Resource: CogNet v2.0 (2021)  
Related Boku action: LIC-15

## Executive finding

CogNet v2 is not a single-source database. Its published methodology says v2 uses the Universal Knowledge Core (UKC) and PanLex as its input lexical databases, and uses Etymological WordNet and Wiktionary for direct etymological evidence. The UKC itself was built from human-curated wordnets and Wiktionaries converted into wordnets. The CogNet v2 paper says it added about 500,000 words from PanLex to the UKC input vocabulary.

PanLex's official database licence page states that the PanLex database contents and organization are under CC BY-NC-SA 4.0 and that commercial use is permitted only with written permission from PanLex. This independently confirms a NonCommercial restriction in one of CogNet v2's named upstream sources. The UKC source acknowledgement page lists numerous wordnets and lexical resources, including Princeton WordNet, Open English WordNet, Wiktionary and other language-specific projects. Neither the CogNet v2 paper nor the reviewed CogNet repository README provides a per-record source map for the resulting 8.1 million cognate pairs.

This is an additional upstream rights and provenance question beyond CogNet's own CC BY-NC-SA 4.0 declaration. It is not a conclusion that the CogNet licence is invalid or that the authors lacked permission. The exact UKC/PanLex snapshots, the rights for individual source components and the source-to-record mapping remain unresolved.

## 1. CogNet v2 source architecture

The 2021 paper *A large and evolving cognate database* describes the v2 input and evidence chain:

- **Input lexical databases:** UKC and PanLex.
- **UKC:** a multilingual lexical database built from human-curated wordnets and Wiktionaries converted into wordnets.
- **PanLex:** about 500,000 additional words retrieved from PanLex and aligned to UKC concepts, expanding the input vocabulary to about 2.5 million words.
- **Direct etymological evidence:** Etymological WordNet (EWN), plus Wiktionary-derived etymological knowledge.
- **EWN:** the paper describes the EWN source as built by mining the 2013 version of Wiktionary.
- **Indirect evidence:** phonetic and orthographic similarity, including the authors' WikTra transliteration resource, which was compiled from Wiktionary information.

The CogNet v2 output is described as tuples containing a meaning ID, two words, their language codes and an evidence label. The evidence label distinguishes direct etymological evidence, direct evidence with transitivity, or indirect evidence. It does not identify which particular wordnet, PanLex source, Wiktionary dump or UKC component contributed each cognate pair.

## 2. PanLex licence and commercial-use condition

PanLex's official database licence page states that the contents and organization of the PanLex database are provided under CC BY-NC-SA 4.0. It also states that commercial use is permitted only by obtaining written permission from PanLex.

The PanLex source-registration documentation shows that source records can carry their own permission-kind metadata, including public domain, CC, permission-on-request, copyright notice, permission granted to PanLex, or no permission/licence statement. The exact PanLex source IDs and permission-kind values for the approximately 500,000 words used by CogNet v2 have not been identified.

Therefore:
- PanLex is a named, material upstream input to CogNet v2.
- The PanLex database itself carries a CC BY-NC-SA 4.0 declaration and an express written-permission requirement for commercial use.
- The exact PanLex snapshot and source-level permissions for the CogNet subset are not pinned.
- Do not assume that a single aggregate PanLex licence notice resolves every source-level permission in the PanLex database.

Official sources:
- PanLex database licence: https://panlex.org/license/
- PanLex source registration and permission metadata: https://dev.panlex.org/source-registration/

## 3. UKC source chain

The CogNet paper says UKC was built from high-quality, human-curated wordnets and Wiktionaries converted into wordnets. The current UKC source acknowledgement page lists resources used entirely or in part, including Princeton WordNet, Open English WordNet, Wiktionary, the Open Multilingual Wordnet, Arabic WordNet, FinnWordNet, Japanese Wordnet, and many other projects.

The UKC acknowledgement page is not a versioned source manifest for the UKC snapshot used in CogNet v2. The exact UKC release or dump date used by CogNet v2 is not pinned in the reviewed CogNet README. The source acknowledgement list also does not establish which individual UKC components contributed to which CogNet rows.

This matters because the UKC is an aggregation layer over many upstream wordnets and lexical resources with potentially different licences and notice requirements. The exact component permissions should be checked against the historical UKC snapshot rather than inferred from the current UKC website.

Official source:
- UKC source acknowledgements: https://ukc.datascientia.eu/about

## 4. Etymological WordNet and Wiktionary chain

The CogNet paper says it uses Etymological WordNet and Wiktionary as direct etymological evidence. It describes EWN as mined from the 2013 Wiktionary version, and says Wiktionary etymological entries were also used to expand the evidence set.

The EWN 2013 resource is a distinct dataset with its own attribution/licence history. It should not be treated as the same source as the later Etymology-DB partition in Boku. The exact EWN archive, Wiktionary dump and extraction mapping used in CogNet v2 are not pinned in the reviewed repository README.

## 5. Implications for MorphyNet and Boku

MorphyNet uses CogNet as evidence for cross-lingual derivation enrichment. If the use of CogNet in MorphyNet qualifies as an adaptation or protected database extraction, the CogNet CC BY-NC-SA 4.0 terms may affect the resulting MorphyNet derivation output. PanLex is a named CogNet v2 input with its own CC BY-NC-SA 4.0 declaration and commercial written-permission requirement. UKC and EWN add further multi-source provenance questions.

The possible restrictions can propagate through:
- MorphyNet English derivations;
- UniMorph English derivation reformat, which Boku previously found to be a near-copy/reformat of MorphyNet;
- Fixie segmentation material derived from MorphyNet;
- Boku's shared MorphyNet/UniMorph derivation graph lineage.

No source-level mapping currently identifies which Boku edges depend on which CogNet, PanLex, UKC, EWN or Wiktionary components. Keep these records rights-review pending.

## 6. Required evidence and disposition

1. Obtain the exact CogNet v2.0 archive and any author-supplied build manifest or source mapping.
2. Obtain the historical UKC snapshot/revision used by CogNet v2 and its source-to-record provenance.
3. Identify the PanLex snapshot and the source IDs/permission-kind values for the approximately 500,000 PanLex-derived words used by CogNet v2.
4. Determine whether written permission from PanLex is needed for any intended commercial use and whether it was obtained by the CogNet authors for their redistribution.
5. Pin the Etymological WordNet 2013 archive and the relevant Wiktionary dump/revision.
6. Confirm whether CogNet authors had authority to apply CC BY-NC-SA 4.0 to the whole resource and whether any upstream component notices or restrictions survive.
7. Determine the legal effect of using CogNet as evidence for MorphyNet derivation inference, including the CC BY-NC-SA 4.0 database-rights provisions.

## Result

CogNet v2's own CC BY-NC-SA 4.0 declaration is reinforced by a named upstream PanLex source that carries the same licence and requires written permission for commercial use. The CogNet v2 paper also identifies a multi-source UKC/EWN/Wiktionary chain without row-level source mapping. This is a documented provenance and rights-review gate, not a finding of invalid licensing or infringement. No Boku rights status is upgraded and no production data is changed.


## UKC 2023 catalogue cross-check (not a substitute for the 2021 snapshot)

The LiveLanguage catalogue provides a versioned English UKC Lexicon record created and last updated 2023-04-17. It declares **Creative Commons Attribution NonCommercial ShareAlike** and lists the following provenance: Wiktionary 2022.01, CogNet 2.1, KinDiv 1.0, UniMet 1.0, MorphyNet 2.0 and Princeton WordNet 2.1. The record is an open-access 6.9 MB English lexicon.

The UKC homepage also says fine-grained provenance for words, concepts and relations began in October 2023. The current UKC acknowledgement page lists many additional wordnet and lexical-resource projects used entirely or in part.

This is a useful cross-check that a later UKC English release is itself declared CC BY-NC-SA and is explicitly multi-source. It is **not** the historical UKC snapshot used by CogNet v2 in 2021. The 2023 record includes CogNet 2.1 and MorphyNet 2.0 as provenance sources, so it must not be used as a proxy for the 2021 UKC input without careful chronology. The 2021 snapshot, its licence declaration, and the source-to-record mapping remain unresolved.

Sources:
- LiveLanguage English UKC Lexicon (2023-04-17): https://datascientiafoundation.github.io/LiveLanguage/datasets/eng-ukc-lexicon-/
- UKC current About page and source acknowledgements: https://ukc.datascientia.eu/about
- UKC homepage notice about fine-grained provenance from October 2023: https://ukc.datascientia.eu/


## PanLex contribution-count discrepancy within the CogNet v2 paper (2026-12-14)

The CogNet v2 paper gives two different approximate PanLex contribution counts:

- Section 5 says about **500,000 additional words** were retrieved from PanLex and aligned with UKC concepts, bringing the input vocabulary to about 2.5 million words.
- Section 10 says CogNet v2 extended its input lexical database by about **800,000 words** retrieved from PanLex.

The paper does not explain in the reviewed text whether these numbers refer to different stages (for example, raw PanLex candidates versus aligned/retained additions), different snapshots, or an editorial inconsistency. Do not treat either figure as the exact number of PanLex records in CogNet v2. The source-to-record mapping and exact PanLex snapshot remain unavailable. This discrepancy is recorded in LIC-15 and must be resolved from the original CogNet build materials or author clarification.


## PanLex licence layering and historical snapshot caveat (2026-12-14)

PanLex's public materials describe more than one rights layer, so the database-level CC BY-NC-SA 4.0 page must not be applied indiscriminately to every individual fact without source mapping:

1. **Current database-level page:** PanLex's official Database License page says the contents and organization of the PanLex database are provided under CC BY-NC-SA 4.0 and says commercial use of those materials requires written permission from PanLex. The page's footer carries a 2017 copyright date.
2. **2014 snapshot statement:** the 2014 PanLex paper says Long Now Foundation offered monthly PanLex snapshots under CC0 1.0 Universal, but explicitly warns that source-level licence terms and ownership claims may limit both PanLex's uses and downstream uses of snapshots.
3. **Assimilated-fact statement:** PanLex's current assimilation principles say assimilated data are made freely available under CC0, while preserving source provenance and ownership/licensing information.
4. **Per-source metadata:** PanLex's source-registration documentation records a permission-kind for each source, including CC/CC0, permission-on-request, PanLex-specific permission, copyright notice, and cases where no licence statement is recorded.
5. **2017 project statement:** a Long Now Foundation article says PanLex data are free for noncommercial use and commercial use requires permission, consistent with the current database-level NC condition.

These statements are not necessarily mutually exclusive: the database's compilation/organization, assimilated factual assertions, and individual source materials can carry different rights and permissions. But the reviewed CogNet v2 paper does not identify the PanLex snapshot date or source IDs for the PanLex-derived input words. CogNet's output records do not preserve those PanLex source IDs. The 500,000 / 800,000 figures in the paper are not a source-level rights map.

**Corrected interpretation:** PanLex's current database-level licence page is a material NC-SA signal for the PanLex database and commercial distribution, but it is not sufficient to determine the rights in every individual PanLex-derived word or source record. The 2014 CC0 statement and PanLex's source-level permission model must be considered alongside the current database licence. The exact PanLex snapshot and source IDs used by CogNet v2 are needed before deciding which terms apply to the CogNet-derived evidence.

Sources:
- PanLex Database License: https://panlex.org/license/
- PanLex 2014 paper, access section: https://link.springer.com/article/10.1007/s10579-021-09544-6 (the PanLex 2014 paper is cited in the CogNet paper; the direct 2014 source is also available at https://jpdev.pro/jpdev/pub/pubs/etc/panlex-lrec2014.pdf)
- PanLex assimilation principles: https://dev.panlex.org/assimilation-principle/
- PanLex source registration and per-source permission metadata: https://dev.panlex.org/source-registration/
- Long Now Foundation's 2017 PanLex overview: https://longnow.org/ideas/panlex/


## CogNet v2 direct-evidence lineage and output-field limits (2026-12-14)

A closer reading of the published CogNet paper adds an important distinction to the source-chain review:

- The paper says Etymological WordNet (EWN) supplied 94,832 cross-lingual etymological relations. It describes EWN as automatically mined from the 2013 English Wiktionary version.
- CogNet also separately reused Wiktionary etymological entries and expanded the etymological evidence set from about 95,000 EWN relations to about 673,000 total relations, described as a six-fold increase. EWN and the additional Wiktionary evidence therefore share an underlying source family; they are not two independent confirmations.
- The paper's output tuple is (meaningID, word1, language1, word2, language2, evidence). Its evidence field classifies a pair as direct etymological, direct with transitivity, or indirect. The field does not identify whether the direct evidence came from EWN or the separately harvested Wiktionary material, nor does it preserve the underlying Wiktionary page/revision, UKC component, PanLex source ID or individual evidence record.
- The paper reports that 29.3% of CogNet v2 pairs use direct etymological evidence alone and 50.1% belong to the transitive closure of that strict subset. The remaining indirect-evidence pairs can include borrowings and other pairs that are not historically related. These are dataset-level proportions, not a way to identify which individual records are in each upstream source partition.

**Boku interpretation:** CogNet's evidence label is a method/evidence-class field, not a source-provenance field. It cannot support row-level rights partitioning or isolate EWN-derived records from Wiktionary-derived records. Because EWN itself is Wiktionary-derived and CogNet separately uses additional Wiktionary etymology, agreement between those evidence routes is not independent corroboration. Keep the full CogNet-influenced MorphyNet lineage rights-review pending until the original build materials or author clarification provide a reliable source map.

The archived Etymological Wordnet 2013 package is commonly identified by secondary catalogue/README records as CC BY-SA 3.0, but the exact archive's own licence/readme was not directly verified in this review. Treat that version-specific licence attribution as a provisional lead, not a confirmed licence conclusion. The paper's source description and Wiktionary lineage are established; the exact archive and licence notice remain to be recovered.

Primary research evidence: Batsuren et al., *A large and evolving cognate database*, especially Sections 6 and 10, https://link.springer.com/article/10.1007/s10579-021-09544-6. EWN's own paper describes its source as Wiktionary: de Melo, *Etymological Wordnet: Tracing the History of Words*, https://aclanthology.org/L14-1063/. The candidate 2013 archive is https://archive.org/download/etymwn-20130208/etymwn-20130208.zip.

No licence status changed. No source partition was cleared, and no production data changed.


## Version-specific Wikimedia licence history for CogNet's Wiktionary inputs (2026-12-14)

The current Wiktionary copyright page displays CC BY-SA 4.0, but this must not be projected backwards onto the historical inputs described by the 2021 CogNet paper or the 2013 Etymological Wordnet source. The official Wikimedia and Creative Commons transition announcements establish the relevant timeline:

- Wikimedia projects moved from CC BY-SA 3.0 to CC BY-SA 4.0 effective 29 June 2023 for newly submitted/edited material.
- The transition guidance says older revisions remain available under CC BY-SA 3.0; new edits after the transition use CC BY-SA 4.0. Wikimedia's legal note explains that the 3.0 licence permits adaptations to be distributed under a later version with the same licence elements.
- The CogNet v2 paper was published in 2021, and it describes EWN as mined from the 2013 English Wiktionary version. Those source dates predate the 2023 transition. The default Wikimedia text licence applicable at those times was CC BY-SA 3.0 Unported (with the historical GFDL dual-licensing framework), not today's blanket display of CC BY-SA 4.0.

**What this changes:** the version-specific source analysis should not label CogNet's 2013/2021 Wiktionary inputs as CC BY-SA 4.0 solely because the current Wiktionary policy page displays 4.0. For historical revisions, CC BY-SA 3.0 is the stronger baseline hypothesis. This is not a verified licence for every individual page or source item: external material, per-entry notices, exact dump dates, and exact revision histories still need checking. The 2013 EWN archive's own licence/readme also remains unverified directly.

The distinction matters because CC BY-SA 3.0's adaptation rule permits the same licence, a later version with the same licence elements, or a jurisdiction licence with the same elements. CC BY-NC-SA 4.0 adds a NonCommercial element and is not simply the later version of BY-SA with the same elements. Whether CogNet's use is an adaptation, a collection, protected database extraction, or only use of underlying facts remains a qualified legal question. Do not infer incompatibility or clearance from this timeline alone.

Sources:
- Creative Commons announcement of the Wikimedia transition, 29 June 2023: https://creativecommons.org/2023/06/29/wikipedia-moves-to-cc-4-0-licenses/
- Wikimedia Foundation announcement and transition explanation: https://diff.wikimedia.org/2023/06/29/stepping-into-the-future-wikimedia-projects-transition-to-creative-commons-4-0-license/
- Wikimedia FAQ explaining old revisions remain under 3.0 and new additions use 4.0: https://meta.wikimedia.org/wiki/Terms_of_use/Creative_Commons_4.0/FAQ/en
- Wikimedia legal note describing the 2009 move to CC BY-SA 3.0 and the 2023 proposed transition: https://meta.wikimedia.org/wiki/Terms_of_use/Creative_Commons_4.0/Legal_note/en
- CC BY-SA 3.0 legal code, section 4(b): https://creativecommons.org/licenses/by-sa/3.0/legalcode.en
- CogNet v2 paper: https://link.springer.com/article/10.1007/s10579-021-09544-6

No source licence has been upgraded or downgraded in Boku's manifest. The CogNet/PanLex NC-SA and source-chain questions remain open.



## Etymological Wordnet 2013 archive notice corroboration (2026-12-14)

The original Internet Archive download and metadata endpoints could not be inspected directly in this review. Two separate public repositories reproduce the archive's identifying README text and the CC BY-SA 3.0 declaration, including the direct archive URL:

1. xiyueal/Seed-resources, repository commit e5aec4b3103e492a5e377c772928cc4d445d3545, file LICENSES.md blob 55f4d86ed2a0dbef040f3a69eab88a7be07b1b41. Its Etymological Wordnet 2013-02-08 entry names Gerard de Melo and English Wiktionary contributors, identifies the Archive.org ZIP URL, describes the source as mostly mined from English Wiktionary with manual additions, and reproduces the credits and CC-BY-SA 3.0 notice plus the licence text.
2. nikita-moor/etymological-dictionary, repository commit f514f6e5a3b3fc4117d8d7b609ca68aa4e1b998f, file readme.md blob 15c7997f971db93dd3015f50ade931adcc73fcf6. Its README independently identifies the same Etymological Wordnet 2013-02-08 archive, attributes extraction to Gerard de Melo from English Wiktionary, labels it CC-BY-SA 3.0 and provides the download link. The commit signature is verified by GitHub.

This is stronger corroboration than a single catalogue entry, but both are third-party reproductions rather than the original archive or a statement from the original rights holder. They do not prove that the exact CogNet build used this archive, that every item is covered by the same licence, or that the licence grant covers all manually added material. Keep the EWN 2013 CC BY-SA 3.0 attribution as a well-supported provisional source notice, while retaining the exact archive/build identity and authority questions under LIC-15.

References:
- https://github.com/xiyueal/Seed-resources/blob/e5aec4b3103e492a5e377c772928cc4d445d3545/LICENSES.md
- https://github.com/nikita-moor/etymological-dictionary/blob/f514f6e5a3b3fc4117d8d7b609ca68aa4e1b998f/readme.md
- https://archive.org/download/etymwn-20130208/etymwn-20130208.zip

No rights status changed and no production data changed.


## CogNet v2 input-source granularity and provenance loss (2026-12-14)

The primary CogNet v2 paper gives a more precise account of the upstream chain and a material limitation in the distributed output:

- The paper says CogNet v2 uses both UKC and PanLex as input lexical databases. It describes UKC as built from human-curated wordnets and Wiktionaries converted into wordnets, and says approximately 500,000 additional PanLex words were aligned to UKC concepts for the input vocabulary. It does not state that all UKC or PanLex data share one blanket licence.
- PanLex's own source-registration documentation says each fact in its database can be traced to a particular source and that source records carry a permission category and rights text. The published 2015 PanLex system paper reports heterogeneous source permission categories, including copyright, CC, public domain, request, PanLex-specific permission, and unknown. Consequently, a database-level licence statement must not be assumed to clear every underlying PanLex source or every source record imported into CogNet.
- CogNet v2's published TSV tuple is only (meaningID, word1, language1, word2, language2, evidence). The paper explains that meaningID is a shared-meaning identifier and evidence is a coarse class (direct etymological, direct with transitivity, or indirect). The schema as described does not expose the original PanLex source ID, UKC component/synset source, Wiktionary page revision, or EWN record ID for each output pair. This is a provenance-compression boundary: it prevents Boku from reliably allocating rights at row level using the CogNet TSV alone.
- The paper distinguishes EWN's 94,832 relations, mined from 2013 Wiktionary, from the additional Wiktionary entries that expand etymological evidence to approximately 673,000 relations. These are related Wiktionary lineages, not independent corroborating sources.
- The current UKC website reports that fine-grained provenance for words, concepts, lexical gaps and relations was added in October 2023. This is useful evidence that richer provenance exists in the current UKC platform, but it does not prove that the 2021 CogNet v2 output preserves those provenance fields or that historical source mapping is recoverable from Boku's pinned CogNet snapshot.

Required follow-up under LIC-07 / LIC-15: obtain the exact CogNet v2 archive and version used by the MorphyNet build; request or recover row-level source provenance for the UKC and PanLex input records; identify PanLex source IDs and each source's permission/rights text; identify UKC component resources and their applicable notices; and obtain the precise Wiktionary/EWN revisions and any external-material exceptions. If the upstream authors cannot provide that mapping, document the unresolvable provenance loss and keep the affected MorphyNet-derived English derivation partition withheld from redistribution pending qualified rights review.

No licence state is upgraded. No source data, graph edges or production vocabulary are changed.

## PanLex's CC0 database statement and source-archive boundary (2026-12-14)

PanLex's own public development documentation adds an important distinction to the CogNet v2 review:

- PanLex says its assimilated database is made freely available under CC0 and describes its work as selecting, correcting, interpreting, assembling and standardizing lexical translation facts from source works, while retaining source provenance and recorded ownership/licence/use-rights metadata.
- PanLex separately says its acquisition and assimilation approach rests on its interpretation of fair use and acknowledges that ownership of information is controversial and that its position is not universally approved.
- PanLex's resource archive documentation states that the archive holds complete copies of procured source resources, many partly or wholly copyright-protected; it has not segregated protected from open/public-domain source files, so the archive is access-restricted and its copyright-protected copies may not be redistributed.
- Therefore, do not conflate (a) PanLex's CC0 release of its standardized database facts, (b) source-specific permission metadata attached to those facts, and (c) copyright-protected original resource copies held in the restricted archive. The CC0 statement is material evidence for PanLex's own output position, but it does not establish that every source work's full text, structure or copied material is CC0, nor does it resolve whether CogNet's extraction or Boku's downstream use reproduces source-protected material.
- PanLex's source-registration documentation states that each fact can be traced to a source record, including a permission category and rights text. The CogNet v2 TSV schema described in the paper does not retain those source IDs. The main practical question is whether the exact PanLex-to-CogNet mapping can be recovered from the authors' build inputs or archived UKC/PanLex provenance.

This does not establish that CogNet v2 is restricted by all underlying PanLex source licences, nor does it establish that CC0 clears every downstream rights issue. It means the chain must be assessed at the PanLex standardized-fact layer and at any copied source-material layer separately. Keep LIC-07/LIC-15 open pending exact build identity, source mapping and qualified review. No rights state changes.
## Direct CogNet repository licence and archive identity (2026-12-14)

The upstream author repository, kbatsuren/CogNet, was inspected directly rather than relying only on secondary catalogue records.

- The repository README expressly states that the CogNet resource is available under **CC BY-NC-SA 4.0**. The GitHub repository API currently reports no machine-detected repository licence object, but that metadata absence does not override the explicit README licence declaration.
- The repository contains CogNet-v2.0.zip (47,162,529 bytes in the current GitHub tree). GitHub history records the archive addition in commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a, dated 2021-03-21. The Git blob identifier is b09638b53749e78a643859e8aad63eb7970efe3d; this is a Git object ID, **not** a separately computed SHA-256 checksum of the ZIP bytes.
- This pins a strong public historical CogNet v2.0 archive candidate and its repository history. It does not prove that this exact archive was the byte-for-byte input fetched by the MorphyNet build, nor does the ZIP commit itself expose the upstream UKC/PanLex row-level source mapping.
- The repository README's table schema contains concept, language, word and transliteration fields; the 2021 paper describes evidence-labelled cognate pairs. Neither published schema provides PanLex source IDs, UKC component IDs, Wiktionary revision IDs or EWN record IDs per pair.

Primary references:
- CogNet repository and README: https://github.com/kbatsuren/CogNet
- CogNet v2.0 archive history: https://github.com/kbatsuren/CogNet/commit/819c3aeb373ec66621a7ea6b74ff082a91d8b03a
- CogNet v2.0 archive path: https://github.com/kbatsuren/CogNet/blob/master/CogNet-v2.0.zip

## Direct MorphyNet paper confirmation of CogNet-derived enrichment (2026-12-14)

The 2021 MorphyNet paper gives a direct methodological connection that materially changes the lineage assessment:

- MorphyNet first extracts derivational relations from Wiktionary, then performs **derivation enrichment** using cognate pairs from CogNet.
- The paper formalizes this as cross-lingual inference: where a derivation is explicitly present for a word in one language, cognate links between source words, target words and affixes can support inference of a corresponding derivation in another language.
- The paper reports that this enrichment increased the total number of derivations by 25.6%; the English increase was 3%.
- The paper identifies CogNet by author and year and links to the CogNet repository. The MorphyNet repository README itself describes Wiktionary as the source and declares CC BY-SA 3.0, but does not mention CogNet in its short source list. The paper's method is the stronger evidence that CogNet was an actual input to the released derivation dataset.
- The public MorphyNet English derivation file contains 225,131 data rows in Boku's inspected snapshot. The MorphyNet file schema has no per-row marker identifying direct Wiktionary extraction versus CogNet-inferred enrichment. Consequently, the 3% English increase cannot be isolated by filtering the released TSV, and the exact affected row set is not established.
- CogNet v2.0 is a strong historical version candidate: its archive was added to the author repository on 2021-03-21, before the MorphyNet 2021 paper/release. However, no MorphyNet build manifest, dependency pin or source archive hash has been found that proves which CogNet snapshot was actually used.

The MorphyNet repository README's CC BY-SA 3.0 declaration must be recorded alongside CogNet's CC BY-NC-SA 4.0 declaration. The relationship between those declarations requires qualified review. Do **not** assume that every MorphyNet row automatically inherits CC BY-NC-SA, and do **not** assume that CogNet's use as inferential evidence has no licensing consequences. The relevant questions include whether protected CogNet database material was extracted or adapted, whether the enrichment output is a protected database extraction or adaptation in the applicable jurisdiction, and whether the downstream share-alike terms can be reconciled with the non-commercial condition.

This has a direct Boku impact: the MorphyNet-derived English derivation partition, its near-identical UniMorph derivation reformat, and dependent Fixie segmentation must remain separately traceable and withheld from public/commercial distribution pending qualified review. The existing inability to identify enriched rows means a clean source-only subset cannot currently be produced from the released MorphyNet TSV.

Sources:
- MorphyNet paper: https://aclanthology.org/2021.sigmorphon-1.5/
- MorphyNet paper PDF: https://aclanthology.org/2021.sigmorphon-1.5.pdf
- MorphyNet repository and README: https://github.com/kbatsuren/MorphyNet
- CogNet repository and README: https://github.com/kbatsuren/CogNet

## Result and disposition update

CogNet's own explicit CC BY-NC-SA 4.0 declaration is now directly confirmed from the author's repository, and the MorphyNet paper directly confirms that CogNet was used to infer additional derivations. This is stronger than a merely possible upstream connection. The exact CogNet version used by the MorphyNet build and the row-level enriched subset remain unpinned. The effect of CogNet's non-commercial/share-alike terms on MorphyNet's CC BY-SA 3.0 release and Boku's downstream partitions remains a qualified-review question, not a legal conclusion. Keep LIC-07 and LIC-15 open. No rights state is upgraded and no production data is changed.

## MorphyNet source repository and release chronology cross-check (2026-12-14)

The public MorphyNet Git repository was inspected at its current main branch. Its tree contains the released language data files and README, but no extraction/enrichment scripts, CogNet dependency file, build manifest, or row-level derivation provenance. This is an important negative finding: the public repository is a data distribution repository, not a reproducible build repository for the enrichment pipeline.

The English derivation file history provides a more precise public release chronology:
- Initial English derivation file commit: `b4293fb68c540644e3963f03a9f122d00bd00012`, 2021-08-05 11:23:48 UTC, message “English derivations”.
- Coverage-upgrade commit: `f6cecb96a8bda785542f1c620462f0f4ca45ba86`, 2021-08-25 16:54:36 UTC, message “coverage upgrade on English derivations”.
- The current repository file is 8,169,109 bytes and the Boku-inspected private snapshot contains 225,131 data rows. The public repository currently does not preserve an enrichment-origin column.

The paper's derivation-enrichment rule is more specific than a general statement that CogNet was used. It describes inferring a target-language derivation when (a) source words in two languages are cognates, (b) the corresponding derived words are cognates, (c) the affixes are cognates, and (d) a derivational relation is attested in one language. The paper formalizes the relation using CogNet cognacy predicates and a derivation predicate. This means CogNet's role is inferential: its cognate pairs are used to transfer derivational evidence cross-linguistically. It does not mean every published MorphyNet row is a direct copy of a CogNet pair.

The public MorphyNet repository tree and its commit history do not identify the CogNet snapshot used by the August 2021 English release or its coverage upgrade. The chronology is compatible with the March 2021 CogNet v2.0 archive, but chronology alone is not a version pin. No reproducible script, build log, or per-row marker was located.

Disposition remains unchanged:
- Do not classify every MorphyNet English row as CogNet-derived.
- Do not infer that the CogNet dependency is irrelevant because the release README names Wiktionary as the source.
- Keep the English derivation partition and downstream UniMorph/Fixie lineage withheld pending qualified review.
- Ask the MorphyNet authors for the exact CogNet archive/version, enrichment script/build log, and either the enriched-row IDs or a reproducible way to regenerate that partition.


## Original MorphyNet extractor citation and availability check (2026-12-14)

A closer reading of the 2021 SIGMORPHON paper resolves the identity of the separately published extraction-code repository. Section 4 explicitly says the released resource is accompanied by the source code of the Wiktionary extractor and footnote 5 points to `https://github.com/kbatsuren/WiktConv`. The paper's generation diagram and Sections 3.1–3.3 distinguish four stages: Wiktionary filtering, extraction, enrichment, and resource generation. The cited WiktConv repository is therefore explicitly the Wiktionary extractor; the paper does not, by that citation alone, establish that WiktConv contains the separate CogNet-based derivation-enrichment implementation or the complete final build pipeline.

The cited WiktConv URL was checked against GitHub's public repository and contents endpoints on 2026-12-14. Both returned HTTP 404 / Not Found. This establishes only that the repository was not retrievable at that URL through the public GitHub endpoints at the time of checking. It does not establish whether it was deleted, renamed, made private, or temporarily unavailable. No source archive or historical commit was recovered in this check.

The paper itself provides reproducible methodological detail for the CogNet-based derivation rule: source-word cognacy, target-word cognacy, and affix cognacy, together with an attested derivation in a second language, imply the corresponding derivation in the target language. The paper separately describes inflection enrichment as composition of two attested inflection edges, combining their feature sets. These descriptions explain the algorithms, but do not supply a build manifest, exact CogNet snapshot, extraction-rule files, or row-level provenance for the released English TSV.

Consequences for Boku:
- Record WiktConv as the paper-cited extractor source, with source availability currently unresolved, rather than claiming that no extractor was ever published.
- Keep the CogNet enrichment implementation and full MorphyNet build pipeline as separately unresolved items.
- Do not treat the paper's methodological equations as a substitute for source code, version pins, or row-level provenance.
- Keep LIC-07 and LIC-15 open; no licence or production eligibility status changes.


## Paper citation cross-check: scope of the released code (2026-12-14)

The full SIGMORPHON 2021 paper has now been checked at the exact MorphyNet section and footnotes. It states that the resource was made available both as per-language text files and as source code of the Wiktionary extractor, with footnote 5 naming `https://github.com/kbatsuren/WiktConv`. Figure 1 and Section 3 explicitly separate Wiktionary filtering/extraction, enrichment (including the CogNet-based derivation method and chained-inflection method), and final resource generation. Footnote 4 separately points to `kbatsuren/CogNet` as the cognate database. The paper does not cite a separate code repository for the enrichment stage in these passages.

This refines the earlier negative repository finding: the MorphyNet data repository itself is not the complete reproducible build repository, but the paper did identify a companion extractor repository. That companion URL currently returns 404 in the public GitHub checks described above. The paper's claim that the extraction tool is freely accessible is historical evidence of publication intent, not proof that its current source contents are retrievable. It is not yet known whether the enrichment implementation was inside WiktConv, another repository, or only in an unpublished/local pipeline. The distinction must remain explicit.

The paper's own English derivational count in Table 3 is 200,365 entries for its 2021 paper snapshot, whereas the current Boku-inspected MorphyNet English file snapshot has 225,131 data rows. These are different snapshots/counting contexts and must not be treated as a contradiction or as a direct row-count reconciliation without release-version and schema analysis. The paper reports a 3% derivation increase for English due to enrichment, but does not provide a row-level marker or exact English enriched-row list in the published TSV inspected by Boku.

No licence conclusion follows from this source-availability clarification. LIC-07 and LIC-15 remain open; no production eligibility or rights state changes.


## MorphyNet English count cross-check against current upstream README (2026-12-14)

The current public MorphyNet README reports 225,131 English derivational forms/instances, matching the 225,131 data rows in the Boku-inspected English file snapshot. The 2021 SIGMORPHON paper's Table 3 reports 200,365 English derivational entries. The later README therefore corroborates that 225,131 is not merely a Boku-local counting anomaly; it reflects a later published MorphyNet dataset state. This does not identify the exact commit/release at which the count changed or explain which records were added, removed, or reclassified.

The paper's English 3% derivation-enrichment figure belongs to its 2021 paper snapshot and cannot be projected onto the later 225,131-row README/file snapshot without a versioned source/enriched partition. Keep the 200,365 and 225,131 counts explicitly version/context-labelled. Do not infer that the 24,766-row difference is all CogNet enrichment. LIC-07 remains open; no source rights or production status changes.


## WiktConv deletion confirmed by maintainer's 2024 issue response (2026-12-14)

A public issue in the MorphyNet repository resolves the uncertainty around the unavailable WiktConv URL. Issue #8, titled “WiktConv deleted”, was opened 2024-09-20 by a user explicitly reporting that the source-code repository had been deleted and asking whether it remained accessible. The issue was closed by repository owner Khuyagbaatar Batsuren on 2024-09-30. In the sole maintainer comment, the owner stated: “You can email me ... I can share some of the codes privately.” This confirms the repository was intentionally or otherwise no longer public by September 2024, and that at least some code could be shared privately by the maintainer at that time. It does not establish why it was deleted, whether the offer remains current, what exact files are available, or whether the private code includes the CogNet enrichment stage and complete build pipeline.

This is stronger than the prior 404-only observation. Do not describe the cause of deletion as known. Do not contact the maintainer or request private code without the user's explicit authorization. The appropriate next action is to prepare a precise, limited request for the exact WiktConv source snapshot/version and separate CogNet enrichment/build scripts, asking for licence and redistribution conditions, but leave sending it to the user.

The issue response does not change the upstream licence assessment or prove that private code can be redistributed. LIC-07 and LIC-15 remain open; no rights status changes.


## WiktConv recovery-path verification (2026-12-14)

Follow-up checks were made against the MorphyNet issue record and public GitHub discovery endpoints. The maintainer's response on issue #8 is dated 2024-09-30 and offers to share "some of the codes privately" by email. The issue itself was opened on 2024-09-20 and explicitly says the project source repository had been deleted. The public WiktConv repository endpoint currently returns 404; a GitHub repository search for WiktConv returned no current public repository result. No recovered fork, archive, or replacement repository was identified in this pass. The MorphyNet repository's public releases endpoint returned an empty list, so there is no GitHub release asset there to recover as an alternate build package.

These negative discovery results are bounded to the public GitHub search and endpoints checked on 2026-12-14. They do not rule out forks not indexed by search, Internet Archive snapshots, private copies, local author archives, or code shared privately. The maintainer's offer is historical and not proof that code is still available or that it may be redistributed. No contact was made.

Recovery request should remain separated into (a) WiktConv's exact source snapshot and version, (b) derivation/inflection enrichment implementation, (c) end-to-end build scripts and dependency pins, (d) exact CogNet input snapshot, and (e) row-level or reproducible source/enriched partition. Ask separately for licence and redistribution conditions for each component. LIC-07 and LIC-15 remain open; no rights state changes.


## Exact English derivation TSV revision comparison (2026-12-14)

The two historical Git blobs for eng/eng.derivational.v1.tsv were retrieved by their commit-tree blob IDs and compared as exact complete TSV lines, without publishing or reproducing lexical payloads. The initial English derivations commit (2021-08-05, b4293fb68c540644e3963f03a9f122d00bd00012) contains 186,279 rows, of which 190 are exact duplicate rows (186,089 unique complete lines). The coverage-upgrade commit (2021-08-25, f6cecb96a8bda785542f1c620462f0f4ca45ba86) contains 225,131 rows and 225,131 unique complete lines. Exact-line set comparison finds 50,286 rows present in the upgraded file but absent from the initial file, 11,244 rows present in the initial file but absent from the upgraded file, and 174,982 exact rows retained. Net row growth is 38,852, from 186,279 to 225,131.

This is an exact release-to-release TSV comparison, not a linguistic validation or a classification of why individual rows changed. It does not establish which additions are new Wiktionary extraction, CogNet derivation enrichment, correction, deduplication, or other processing. The paper's 2021 Table 3 count of 200,365 is not equal to either Git snapshot's row count, so the paper table and repository commit snapshots remain unreconciled. The later current README count of 225,131 matches the coverage-upgrade commit row count.

This result provides a concrete target for the missing build provenance: the authors' build process should explain the 50,286 additions, 11,244 removals, initial duplicate cleanup, and the paper-to-repository count difference. Do not attribute any of these deltas to CogNet enrichment without row-level provenance or a reproducible rebuild. LIC-07 remains open; no licence or production status changes.


## English TSV revision delta: prefix/suffix breakdown (2026-12-14)

The exact-line additions/removals were further grouped by the released TSV's own final type column, using unique complete rows only. Of 50,286 added rows, 35,893 are labelled suffix and 14,393 prefix. Of 11,244 removed rows, 7,099 are labelled suffix and 4,145 prefix. These are descriptive counts of the file's existing type field only. They do not explain why a row changed, validate its morphology, or identify CogNet-derived entries. No lexical payload was included in the report. LIC-07 remains open; do not attribute these changes to any upstream source or enrichment stage without reproducible provenance.
