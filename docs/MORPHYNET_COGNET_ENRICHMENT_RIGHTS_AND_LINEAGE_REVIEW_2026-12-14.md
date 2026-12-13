# MorphyNet CogNet enrichment: rights and lineage review

Date: 2026-12-14  
Branch: research/dataset-integration-2026-12-12  
Status: source-lineage and licence-scope research for qualified review; not a legal opinion or clearance.

## Executive finding

MorphyNet is not accurately represented as a Wiktionary-only derivation dataset. Its original 2021 generation paper documents a Wiktionary extraction stage followed by derivation enrichment using CogNet cognate pairs. The paper formalizes the enrichment as an inference from cognate correspondences and a derivation pattern in another language. It reports that derivation enrichment increased the number of derivations by 3% for English, the lowest increase among the 15 covered languages.

The current MorphyNet repository README declares CC BY-SA 3.0. The current CogNet repository README declares CC BY-NC-SA 4.0. The exact CogNet release/snapshot used to generate the published MorphyNet release is not pinned in the paper or Boku's source manifest. The published MorphyNet derivation output schema does not document a per-row flag distinguishing direct Wiktionary extraction from CogNet-supported enrichment.

This creates a material rights-chain question, particularly for commercial distribution. It does not establish that CogNet's NC-SA conditions necessarily attach to every MorphyNet row: the paper describes CogNet as evidence used to infer new derivations, not as cognate records copied into MorphyNet's output. It also does not establish that the NC-SA condition is irrelevant. Qualified review is required.

## Primary evidence

### MorphyNet paper

Batsuren, Bella and Giunchiglia, MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology, Proceedings of the 18th SIGMORPHON Workshop (2021), DOI 10.18653/v1/2021.sigmorphon-1.5.

The paper documents Wiktionary filtering and extraction; a separate enrichment stage; Figure 1 showing a Cognate Database feeding Derivation Enrichment; Section 3.2's formal rule using cognate pairs in languages A and B plus an existing derivation in B to infer a corresponding derivation in A; CogNet as the cognate database with 8.1 million pairs; and a 25.6% total increase in derivations across languages, with English at 3% and Spanish at 57%.

Section 4 describes two output text files per language, one for inflections and one for derivations. The derivation schema lists source word, target word, source POS, target POS and morpheme; it does not document a per-row field marking direct extraction versus CogNet-informed enrichment.

### MorphyNet repository declaration

The current kbatsuren/MorphyNet README lists English Wiktionary and other language Wiktionaries as source resources and declares CC BY-SA 3.0 for the MorphyNet resource. It does not list CogNet in its short README source inventory or explain the licence relationship between the enriched output and CogNet. This repository-level declaration must be considered alongside, not instead of, the generation method described in the paper.

### CogNet repository declaration

The current kbatsuren/CogNet README describes CogNet v2 as 8.1 million cognate pairs across 338 languages and 91,285 concepts; says it was automatically constructed from wordnets and dictionaries in the UKC resource, with Wiktionary-derived transliteration (WikTra); and declares CC BY-NC-SA 4.0 for the CogNet resource.

The paper cites CogNet publications from 2019 and 2021 and reports the 8.1-million-pair scale. The exact CogNet archive/revision consumed by the MorphyNet generation pipeline is not identified in the MorphyNet paper, current README, or Boku's pinned source manifest. Do not assume the current master README proves the exact historic release licence without verifying the archive used.

## Source lineage implications for Boku

| Boku source partition | Existing direct lineage | Additional dependency finding | Consequence |
|---|---|---|---|
| MorphyNet English derivations | Wiktionary extraction | CogNet cognate pairs are used in derivation enrichment; English enrichment reported as 3%. | Treat as mixed extraction/enrichment provenance. Exact enriched rows are not identified in the published schema. |
| UniMorph English derivation reformat | Near-copy/reformat of MorphyNet derivations in the pinned Boku snapshot | Inherits MorphyNet's mixed Wiktionary/CogNet provenance question. | Not independent corroboration and not a way to avoid the upstream rights question. |
| Fixie English segmentation | Derived from MorphyNet | Inherits the MorphyNet source dependency for its derived segmentation material; Fixie also declares CC BY-SA 3.0. | Preserve dependency and attribution. Do not assume Fixie's repository licence statement resolves all upstream rights. |
| UniMorph English inflection | Separate UniMorph feature lineage | No CogNet dependency is established by this MorphyNet derivation-enrichment evidence. | Do not propagate the CogNet concern to unrelated UniMorph feature files without evidence. |
| UniMorph English segmentation | Separate UniMorph feature lineage | No CogNet dependency is established by this MorphyNet derivation-enrichment evidence. | Keep its own source/rights analysis separate. |

## Licence questions for qualified review

1. Which exact CogNet release/archive and licence version were used by the MorphyNet authors during the 2021 generation process?
2. Does the relevant CogNet licence apply to inferentially generated MorphyNet derivation records, given that CogNet cognate pairs are used as evidence but are not described as copied output records?
3. Does the MorphyNet CC BY-SA 3.0 declaration validly cover the enriched output, including any material derived from a CC BY-NC-SA 4.0 input?
4. If the NC-SA condition applies to any enriched output, can those rows be reliably identified and separated from direct Wiktionary-extracted rows?
5. Does the absence of per-row enrichment provenance mean the whole English derivation file must remain gated until generation code, exact source snapshots and output can be reconciled?
6. What is the rights impact on UniMorph's near-copy/reformat of MorphyNet derivations and Fixie's MorphyNet-derived segmentation data?
7. Are there alternative MorphyNet versions or source builds that omit CogNet-enriched derivations and can be reconstructed from a pinned Wiktionary dump and extraction rules?
8. Which distribution models, especially commercial learner use and offline bundled data, are permitted if any output is subject to CC BY-NC-SA 4.0?

## Technical follow-up needed

- Identify the exact CogNet version/archive used by the MorphyNet generation process, including commit/tag/archive checksum if recoverable.
- Identify the exact Wiktionary dump and generation code/version used by MorphyNet.
- Determine whether the authors retained a pre-enrichment intermediate or a provenance file marking inferred rows.
- If no intermediate exists, evaluate whether the enrichment set can be reconstructed reproducibly from exact source snapshots and the published rule.
- Do not label any individual MorphyNet row as CogNet-derived without source evidence.
- Do not count CogNet as a second independent Boku derivation confirmation; it is an upstream evidence source used to generate MorphyNet output.

## Current Boku disposition

- The manifest records CogNet as a secondary MorphyNet derivation-enrichment dependency.
- MorphyNet's declared source licence field remains CC BY-SA 3.0 because that is the current upstream README declaration; no licence substitution is made.
- The manifest caution records the unresolved CC BY-NC-SA 4.0 dependency and absent row-level provenance.
- MorphyNet, UniMorph derivation reformat and Fixie-derived segmentation remain separately identifiable and gated from public/commercial distribution pending qualified review.
- UniMorph inflection and segmentation remain separate feature lineages; no CogNet dependency is inferred for those features.
- No relation is accepted or imported into production.
- No source licence is upgraded or downgraded by this report.
- No main-branch, deployment or production changes are authorized.

## Sources

- MorphyNet 2021 paper: https://aclanthology.org/2021.sigmorphon-1.5/
- MorphyNet repository README: https://github.com/kbatsuren/MorphyNet
- CogNet repository README: https://github.com/kbatsuren/CogNet
- CC BY-NC-SA 4.0 legal code: https://creativecommons.org/licenses/by-nc-sa/4.0/

## Disposition

The CogNet dependency is confirmed as part of MorphyNet's published derivation-enrichment method. The exact CogNet release, affected English rows and legal effect on the MorphyNet output remain unresolved. Keep the rights question open and do not treat the MorphyNet CC BY-SA 3.0 README as sufficient by itself to resolve the upstream enrichment dependency.

## Historical CogNet v2.0 candidate identified (2026-12-14)

A source-history check identified a concrete candidate for the CogNet version used by MorphyNet:

- The CogNet v2.0 archive entry was committed to kbatsuren/CogNet on 2021-03-21 at commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a.
- The README at that exact commit describes CogNet v2 as 8.1 million cognate pairs and declares CC BY-NC-SA 4.0.
- The MorphyNet paper published 2021-08-05 also describes CogNet as an 8.1-million-pair database.
- MorphyNet's English derivational TSV was added to its repository on 2021-08-05 (commit b4293fb68c540644e3963f03a9f122d00bd00012); a later English coverage upgrade was committed 2021-08-25 (commit f6cecb96a8bda785542f1c620462f0f4ca45ba86).
- The MorphyNet README at both the initial English-file commit and the later coverage-upgrade commit links CC BY-SA 3.0.

The dates and matching 8.1-million-pair description make CogNet v2.0 a strong historical candidate, not a confirmed input identity. No explicit MorphyNet build manifest, dependency lock, exact CogNet archive checksum, or author statement was found tying commit 819c3aeb... to the actual enrichment run. Do not promote the candidate to a confirmed version. The CogNet v2.0 archive is 45 MB. The GitHub connector retrieved the archive content as base64 from the pinned repository commit for this review, but it was not decoded, unpacked or independently hashed. GitHub's commit metadata identifies the archive's Git blob SHA-1 as b09638b53749e78a643859e8aad63eb7970efe3d; this is a repository blob identifier, not an independently computed SHA-256 checksum.

This evidence sharpens the issue: the CC BY-NC-SA 4.0 declaration is present in the CogNet README at the exact candidate archive commit, not merely in today's README. It still does not answer whether the NC-SA terms attach to MorphyNet's inferred output. Qualified review remains necessary.


## Archive identity clarification (2026-12-14)

The repository history identifies the CogNet-v2.0.zip archive at commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a with Git blob SHA-1 b09638b53749e78a643859e8aad63eb7970efe3d. The archive content was retrieved through the GitHub connector in base64 form during this review, but no decompression, internal file inventory or independent SHA-256 calculation was performed. The README at the same commit declares CC BY-NC-SA 4.0 and describes the v2 8.1-million-pair resource. This is a better pinned historical candidate than a current-README-only comparison, but it still does not prove the MorphyNet authors consumed this exact archive. Keep the candidate status explicitly unconfirmed.


## MorphyNet English file revision and schema audit (2026-12-14)

The GitHub file history for eng/eng.derivational.v1.tsv identifies two relevant public revisions:

| Revision | Commit | Date | Non-empty records | Git blob SHA-1 |
|---|---|---:|---:|---|
| Initial English derivations | b4293fb68c540644e3963f03a9f122d00bd00012 | 2021-08-05 | 186,279 | dfb469020f420bc1b13aefd3691605a58f4e4626 |
| English coverage upgrade | f6cecb96a8bda785542f1c620462f0f4ca45ba86 | 2021-08-25 | 225,131 | fb0955d1a7b02f03e3e289555137d692ad972127 |

Both inspected files contain exactly six tab-separated fields per record: source word, target word, source POS, target POS, morpheme and prefix/suffix type. No per-row enrichment/source field appears in either revision. The MorphyNet README at both commit refs links CC BY-SA 3.0. The initial file commit coincides with the paper's 2021-08-05 publication date; the later file commit explicitly says "coverage upgrade on English derivations". Boku's private Hugging Face snapshot revision is pinned, but its MorphyNet upstream commit is not recorded in the current manifest. Therefore we cannot yet say whether Boku ingested the initial or upgraded public MorphyNet file, or map its rows to a specific release snapshot.

This confirms the lack of a row-level marker in these two public file versions and adds a specific source-version gap to the rights review. It does not reveal which records were CogNet-enriched or prove that every row is subject to CogNet's licence.


## CogNet v2 upstream-source rights chain (2026-12-14)

The 2021 CogNet paper identifies two multilingual lexical databases as inputs to its second version: UKC and PanLex. It states that UKC contained lexicons and lexico-semantic relations for over 1,100 languages, with over two million words and over three million language-specific word meanings, and that UKC was built from human-curated wordnets and Wiktionaries converted into wordnets. CogNet added about 500,000 words from PanLex. The paper also identifies Etymological WordNet, built from the 2013 version of Wiktionary, as a source of 94,832 cross-lingual etymological relations; additional Wiktionary etymology increased this to 673,000 relations. Wiktionary phonetic transcriptions and the authors' WikTra transliteration tool are also used as evidence.

PanLex's current official Database License page declares CC BY-NC-SA 4.0 and says commercial use requires written permission. An earlier 2014 PanLex research paper stated that monthly snapshots were offered under CC0 1.0, while expressly warning that the licence terms and ownership claims of the thousands of underlying sources could limit some uses of PanLex snapshots. These statements are not treated as a proven contradiction: they concern different dates and potentially different database snapshots. The exact PanLex snapshot used by CogNet v2, the applicable terms at that date, and the source-level records contributing the 500,000 additional words are not identified in the CogNet paper or README.

The UKC's public about page describes a large human-curated resource and acknowledges many source resources, but the reviewed page does not provide a single blanket data licence or a component-level rights schedule for the 2021 UKC snapshot used by CogNet. The exact UKC revision, its source-by-source licences, and the records used in CogNet v2 are not pinned in the CogNet archive metadata.

This is a transitive rights-chain question for CogNet, not proof that each listed upstream licence attaches to every CogNet cognate or to every MorphyNet derivation inferred using CogNet. The CogNet v2 licence declaration and its upstream-source chain must be assessed separately. Keep the exact PanLex/UKC snapshot and permissions questions open for qualified review.

## Superseding CogNet licence finding (2026-12-14)

The CogNet licence question is now narrowed by direct repository history. CogNet v2's README at commit `3e6054fab8efd5fef9c73d6f316a390a6d7f350b` declares CC BY-NC-SA 4.0 and describes 8.1M pairs across 338 languages. MorphyNet's paper reports CogNet-based derivation enrichment and a 3% increase for English; its README declares CC BY-SA 3.0. The exact CogNet snapshot used remains unpinned, and the MorphyNet TSV has no per-row source field. This creates a material possible NonCommercial/ShareAlike dependency, not a final conclusion of incompatibility. See `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`; LIC-14 remains open.


## Contemporaneous CogNet v2.0 licence and archive check (2026-12-14)

A follow-up Git history check located the CogNet README update commit `3e6054fab8efd5fef9c73d6f316a390a6d7f350b` dated 2021-08-12. The README at that commit describes CogNet as 8.1 million cognate pairs and expressly declares CC BY-NC-SA 4.0. The same commit tree contains `CogNet-v2.0.zip` (47,162,529 bytes; Git blob SHA-1 `b09638b53749e78a643859e8aad63eb7970efe3d`), unchanged from the March 2021 archive entry. This is temporally close to the MorphyNet paper's August 2021 publication and its English TSV's August 2021 updates. It strengthens CogNet v2.0 as the historical candidate but still does not prove that the MorphyNet authors used this exact archive or that the NC-SA conditions attach to inferentially generated derivation rows. The Git blob SHA-1 is a repository object identifier, not an independently computed SHA-256 checksum; the archive was not downloaded/unpacked for independent hashing.
