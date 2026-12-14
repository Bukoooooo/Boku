# MorphyNet and CogNet noncommercial share-alike dependency review

Date: 2026-12-14  
Affected Boku lineage: MorphyNet English derivations; UniMorph English derivation reformat; dependent Fixie segmentation material; Boku's shared MorphyNet/UniMorph derivation graph lineage.

## Executive finding

MorphyNet's published paper explicitly says that CogNet was used as evidence for derivation enrichment. The paper reports that this increased the number of derivations by 25.6% overall and by 3% for English. The CogNet repository's 2021 README describes CogNet v2 as 8.1 million cognate pairs across 338 languages and declares CC BY-NC-SA 4.0. MorphyNet's English repository README declares CC BY-SA 3.0.

This creates a material potential noncommercial/share-alike dependency question. It is not a proven licence violation: the MorphyNet method uses CogNet as evidence to infer new derivational relations, and whether those outputs constitute an adaptation, database extraction, or independently inferred facts requires qualified legal analysis. However, the MorphyNet English TSV has no per-row provenance field identifying which derivations were added through CogNet enrichment. The paper says the English contribution is non-zero. Until the exact affected rows can be identified or a legal basis for the declared MorphyNet licence is confirmed, the affected derivation lineage should not be treated as cleared for unrestricted commercial distribution.

## 1. MorphyNet's disclosed use of CogNet

The MorphyNet paper (Batsuren, Bella and Giunchiglia, SIGMORPHON 2021) describes a derivation-enrichment stage using CogNet as evidence for cognacy. It defines cognacy evidence by whether a word pair appears in CogNet and reports that enrichment increased derivations by 25.6% overall. English had the lowest increase, but it was still 3%.

Sources:
- MorphyNet paper: https://aclanthology.org/2021.sigmorphon-1.5/
- Paper PDF: https://aclanthology.org/2021.sigmorphon-1.5.pdf
- The paper's figure shows the cognate database as an input to the enrichment stage.

This is direct evidence that CogNet influenced the derivation output. It is not evidence that the MorphyNet English TSV is a verbatim copy of CogNet.

## 2. CogNet version and licence evidence

CogNet's public repository is https://github.com/kbatsuren/CogNet.

At README commit `3e6054fab8efd5fef9c73d6f316a390a6d7f350b` (2021-08-12), the repository states:
- CogNet v2 contains 8.1 million cognates.
- It covers 338 languages and 38 writing systems.
- It identifies 91,285 concepts.
- Its licence is Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).

The repository history shows that `CogNet-v2.0.zip` was added in commit `819c3aeb373ec66621a7ea6b74ff082a91d8b03a` on 2021-03-21. At the 2021-08-12 tree, that archive has Git blob SHA `b09638b53749e78a643859e8aad63eb7970efe3d` and size 47,162,529 bytes. This is a pinned public archive identity, not a SHA-256 digest.

The MorphyNet paper also describes its CogNet input as 8.1 million pairs across 338 languages, consistent with CogNet v2.0. The paper's writing-system count differs from the later README, so the exact CogNet snapshot used by MorphyNet is not proven by this match. MorphyNet does not pin a CogNet commit or archive checksum in its README.

CogNet source:
- Repository: https://github.com/kbatsuren/CogNet
- README at reviewed revision: https://github.com/kbatsuren/CogNet/blob/3e6054fab8efd5fef9c73d6f316a390a6d7f350b/README.md
- CogNet v2.0 archive addition: https://github.com/kbatsuren/CogNet/commit/819c3aeb373ec66621a7ea6b74ff082a91d8b03a
- Licence: https://creativecommons.org/licenses/by-nc-sa/4.0/

## 3. MorphyNet's separate licence declaration

At MorphyNet commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` (2021-08-25), the English derivation file contains 225,131 data rows. The repository README lists Wiktionary language editions as sources and declares CC BY-SA 3.0:
- Repository: https://github.com/kbatsuren/MorphyNet
- README at reviewed revision: https://github.com/kbatsuren/MorphyNet/blob/f6cecb96a8bda785542f1c620462f0f4ca45ba86/README.md
- English TSV at reviewed revision: https://github.com/kbatsuren/MorphyNet/blob/f6cecb96a8bda785542f1c620462f0f4ca45ba86/eng/eng.derivational.v1.tsv
- Licence: https://creativecommons.org/licenses/by-sa/3.0/

The six TSV fields are base word, derived word, base POS, derived POS, affix and affix type. There is no source/provenance field indicating whether a row was extracted directly from Wiktionary or added through CogNet-based enrichment. The file therefore does not permit a direct row-level separation of the enriched subset.

## 4. Potential licence interaction

The relevant declarations differ:

| Resource | Declared licence | Relevant condition |
|---|---|---|
| CogNet v2 | CC BY-NC-SA 4.0 | NonCommercial and ShareAlike |
| MorphyNet English | CC BY-SA 3.0 | Attribution and ShareAlike; no NonCommercial condition in this version |

The fact that MorphyNet labels its final dataset CC BY-SA 3.0 does not, by itself, establish that it can remove or supersede conditions attached to third-party material used to generate part of that dataset. Conversely, the use of CogNet as evidence does not automatically prove that every resulting derivational fact is an adaptation or database extraction under CC BY-NC-SA 4.0.

The legal question depends on the precise nature of the extraction and inference, whether protected database rights or copyright are implicated, the amount and substantiality of CogNet material used, and the applicable jurisdiction. The CC BY-NC-SA 4.0 licence expressly addresses sui generis database rights where applicable, which makes the database-right analysis material.

## 5. Downstream Boku lineage impact

- The UniMorph English `eng.derivations.tsv` file was previously found to be a near-copy/reformat of MorphyNet's English derivation export. It is not independent corroboration and may carry the same dependency.
- Fixie explicitly derives its segmentation lineage from MorphyNet and requests attribution to both Fixie and MorphyNet. Whether and to what extent CogNet-derived information flows into Fixie's segmentations must be reviewed; do not assume all Fixie annotations are affected equally.
- Boku's integrated graph contains a shared MorphyNet/UniMorph derivation lineage. The 184,213 derivation edges in that lineage remain candidate/review-only. No edge has been linguistically accepted. Do not publish or use this lineage as unrestricted commercial content until the rights question is resolved.

## 6. Required disposition and evidence

1. Keep the exact CogNet v2.0 archive as a historical candidate, not a verified MorphyNet input revision.
2. Obtain the MorphyNet authors' build manifest, source code or permission record identifying the exact CogNet snapshot and explaining the licensing basis for the enriched derivations.
3. Reconstruct the Wiktionary-only derivation baseline, if the required source revision and extraction rules can be pinned, and compare it with the published MorphyNet English TSV to identify the enrichment-added rows.
4. If row-level separation cannot be proven, treat the entire affected MorphyNet English derivation partition as rights-review pending rather than assuming only a known 3% subset can be isolated.
5. Carry the same caution to the UniMorph derivation reformat and any Fixie material that depends on enriched derivation records.
6. Obtain qualified legal review of CC BY-NC-SA 4.0 scope and compatibility before commercial redistribution, model/data release or production import.

## Result

A previously unresolved CogNet dependency is now supported by direct source evidence: MorphyNet reports using CogNet and reports a non-zero English derivation enrichment; CogNet v2.0 declares CC BY-NC-SA 4.0; MorphyNet declares CC BY-SA 3.0; and the published TSV does not expose row-level provenance. This is a significant rights gate, not a final legal conclusion. The exact CogNet snapshot, legal effect and affected rows remain unresolved. No source rights status is upgraded and no production data is changed.


## Extractor-code availability and baseline reconstruction gap (2026-12-14)

The MorphyNet paper's footnote 5 points to `http://github.com/kbatsuren/WiktConv` as the Wiktionary extractor source code. The MorphyNet README at the reviewed 2021 commit also says the source code of the Wiktionary extractor is available. However, the referenced `kbatsuren/WiktConv` repository currently returns not found through GitHub's public repository API, and a public repository search for `WiktConv` returns no result. The MorphyNet repository tree at the reviewed English data commit contains the README and language data files, but no extractor source code.

This is an access/provenance gap, not proof that the source code never existed or was not made available at the time. An archived copy, renamed repository, or author-supplied source may exist. Until recovered, the original Wiktionary extraction rules and exact Wiktionary dump revision cannot be independently reconstructed from the cited public repository.

This also blocks the strongest route to isolate CogNet-enriched English derivations: a reliable Wiktionary-only baseline must be generated from the same source dump and extraction rules, then compared against the published MorphyNet English TSV. A current or later Wiktionary dump would not be a valid substitute for that historical baseline. Add the WiktConv source code and exact Wiktionary dump/revision to the evidence required under LIC-14.


## CogNet licence wording clarification in later upstream history (2026-12-14)

The CogNet v2 README at the 2021-08-12 commit uses the sentence "This tool is available under" CC BY-NC-SA 4.0. A later 2023-06-15 README commit `1601560b85a27bd42f1b463ccb9a2e4d2cab41d1` changes only the word "tool" to "resource" in that licence sentence. The CogNet-v2.0.zip file is byte-identical at the Git blob level across the 2021 and 2023 trees: blob SHA `b09638b53749e78a643859e8aad63eb7970efe3d`, size 47,162,529 bytes. The repository tree at those revisions has no separate root LICENSE file; the README is the licence declaration.

This later author edit strengthens the reading that CC BY-NC-SA 4.0 is intended to cover the CogNet resource/data, not merely its software tool. It does not prove which CogNet archive MorphyNet used, and it does not decide whether MorphyNet's inferential derivation output is an adaptation or protected database extraction. The potential NonCommercial/ShareAlike dependency remains a qualified-review question under LIC-14.


## Conditional compatibility analysis under the official CC BY-NC-SA 4.0 code (2026-12-14)

The official CC BY-NC-SA 4.0 legal code makes the potential interaction more specific:

- Section 1 defines Adapted Material and includes sui generis database rights within Copyright and Similar Rights.
- Section 2 grants rights to reproduce/share the licensed material, in whole or part, for NonCommercial purposes only, and to produce/share Adapted Material for NonCommercial purposes only.
- Section 3(b) requires shared Adapted Material to be licensed under CC BY-NC-SA 4.0 or later, a ported version, or a Creative Commons-designated BY-NC-SA-compatible licence.
- Section 4 addresses sui generis database rights: extraction/reuse of all or a substantial portion of database contents is limited to NonCommercial purposes; inclusion of all or a substantial portion in another database can make that database Adapted Material for ShareAlike purposes.

Creative Commons' official compatibility page lists the permitted licences for adaptations of BY-NC-SA 4.0 material. CC BY-SA 3.0 is not listed as a BY-NC-SA 4.0 compatible licence.

Official references:
- CC BY-NC-SA 4.0 legal code: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en
- CC ShareAlike compatibility list: https://creativecommons.org/compatible-licenses/

**Conditional result:** if the CogNet-based derivation enrichment in MorphyNet constitutes Adapted Material or protected extraction of all/substantial database contents, a CC BY-SA 3.0 declaration for that adapted output would not meet the BY-NC-SA 4.0 ShareAlike licence options, and the NonCommercial restriction would remain material. That could affect commercial redistribution of the affected output.

**Important limit:** the paper's reported 3% increase in English derivations is a measure of output enrichment, not a measure of the amount or substantiality of CogNet database contents extracted. It cannot be used to conclude that only 3% of CogNet was used, nor to decide whether the database-right threshold is met. The method may also be characterized as inference from evidence rather than an adaptation or extraction of protected database contents. That legal characterization is unresolved.

The legal-code review therefore strengthens the need for qualified review but does not resolve the factual/legal threshold. Do not state that MorphyNet is definitely incompatible or that a violation occurred. LIC-14 remains open.


## MorphyNet English version-count reconciliation (2026-12-14)

The 3% English enrichment statistic must not be applied directly to Boku's 225,131-row candidate file. The MorphyNet paper's Table 3 reports 200,365 English derivational entries for the paper's evaluated version. The public GitHub file history shows:

| Snapshot | Date | English derivation data rows |
|---|---|---:|
| MorphyNet paper Table 3 version | Published 2021-08-05 | 200,365 |
| GitHub commit `b4293fb68c540644e3963f03a9f122d00bd00012` | 2021-08-05 | 186,279 |
| GitHub commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` ("coverage upgrade on English derivations") | 2021-08-25 | 225,131 |
| Boku private snapshot inventory | Pinned HF snapshot `7251b0194967b607fb8126efce2d09b7c068e7ca` | 225,131 |

The three public counts are not identical. The later August 25 file matches Boku's row count and remains the strongest upstream candidate, but the paper's 3% figure describes the paper's evaluated version, not necessarily the later coverage-upgraded file. The 38,852-row increase between the August 5 and August 25 GitHub files cannot be attributed to CogNet; the commit message says "coverage upgrade" but does not provide row-level source provenance. The paper's 200,365 count also differs from the August 5 GitHub file's 186,279 rows, so the paper's exact data snapshot is not pinned by that GitHub commit.

Accordingly, the evidence supports only this statement: the paper documents non-zero CogNet-based enrichment for its English MorphyNet version; the later 225,131-row Boku candidate file has no per-row provenance, and its exact CogNet-derived share is unknown. Do not calculate a CogNet-enriched row count from the 3% statistic, and do not assume that only 3% of the later Boku file is affected.
