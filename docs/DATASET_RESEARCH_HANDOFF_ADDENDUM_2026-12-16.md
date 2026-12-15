# Dataset research handoff addendum: WordNet licensing clarification

Date: 2026-12-16  
Branch: `research/dataset-integration-2026-12-12`  
Scope: clarification to the 2026-12-15 dataset research handoff. This addendum does not approve a source, assertion, package or production release.

## Simple English Dictionary / Princeton WordNet

The earlier handoff described Simple English Dictionary records as rights-review-required because the downstream MIT repository notices do not settle the WordNet-derived data chain. That remains the correct disposition, but the reason now needs a more precise statement.

Princeton's official WordNet 3.0 licence permits use, copying, modification and distribution for any purpose, including commercial applications, subject to preserving the complete copyright notice and disclaimer on all copies, including modified copies. Princeton separately requests citation for applications, tools and interfaces based on WordNet.

Therefore, do not describe Princeton WordNet 3.0 as inherently non-commercial or treat the existence of a WordNet dependency as an automatic commercial-use prohibition. The unresolved questions for the Simple English Dictionary export are narrower and evidence-specific:

- Which exact WordNet corpus version and files were used by the historical generator?
- What exact output bytes were generated, and in which environment/version?
- Were the required WordNet copyright notice and disclaimer preserved with the exported data?
- Does the downstream MIT repository notice accurately describe the complete data provenance and applicable notices?

The generator imports NLTK WordNet but does not pin the corpus version. NLTK distributes separate WordNet 3.0 and 3.1 corpus packages. The maintainer's public issue asking about data source and MIT compatibility remains unanswered, with no comments observed on 2026-12-16.

Disposition: keep the Simple English Dictionary-derived records out of any release candidate until exact corpus/output lineage and notice preservation are verified, then obtain qualified rights review. Do not characterize the hold as a blanket Princeton WordNet non-commercial restriction.

Detailed source evidence and the official Princeton references are recorded in:
- `docs/SIMPLE_ENGLISH_DICTIONARY_WORDNET_LINEAGE_AUDIT_2026-12-16.md`

## Research completion boundary

The full private-source reconciliation completed successfully in run `49650778759`. It produced aggregate-only results; no candidate edges were accepted or rejected, and no independent cross-source corroboration was established. The separate run `49651403215` remains redundant and is not required to establish the successful reconciliation result.

The automated research and synthetic release-control engineering are complete. Remaining work requires new source evidence, qualified rights review, linguistic/editorial and audience decisions, product-owner approvals, independent privacy review of an actual draft, and explicit production authorization. No source or record is cleared by this addendum.

No raw private dataset payloads were added to the public repository. No merge, production import, deployment, or change to `main` or the live website was performed.


## MorphoSeg upstream discussion check (2026-12-16)

A fresh check of the Hugging Face Community tabs for both `browndw/morphoseg-en` and `browndw/morphoseg-en-source-assets` found only the automated Parquet-conversion discussion on each dataset. No public maintainer discussion or reply was visible that identifies the generator or upstream rights basis for `morph_candidates.json`.

This is a negative search result, not proof that no private correspondence exists. It does not change the prior disposition: the source-assets repository's MIT metadata is not sufficient evidence of the raw candidate asset's origin or rights. Keep LIC-09 open and do not import the candidate asset as a cleared source.

Public discussion pages checked:
- https://huggingface.co/datasets/browndw/morphoseg-en/discussions
- https://huggingface.co/datasets/browndw/morphoseg-en-source-assets/discussions


## MorphyNet extractor-source availability check (2026-12-16)

A fresh review of the official `kbatsuren/MorphyNet` issue tracker found issue #8, “WiktConv deleted” (opened 2024-09-20 and closed 2024-09-30). The issue reports that the source-code repository for the Wiktionary conversion/extraction project had been deleted. In the only maintainer reply, Khuyagbaatar Batsuren says that the code can be shared privately by email. No public replacement repository was found in a GitHub repository search for “WiktConv”.

This is a concrete route to potentially recover the historical extractor, but it does not itself establish which code version, input snapshot, or row-level enrichment decisions generated the English MorphyNet file. No email or other contact was sent as part of this research. If the project owner later authorizes outreach, the useful questions are: (1) can the exact WiktConv source/version used for the published MorphyNet release be shared; (2) can the corresponding Wiktionary dump date and extraction/enrichment configuration be identified; and (3) is there any row-level marker or reproducible method distinguishing direct Wiktionary extractions from CogNet-assisted inferred derivations?

Evidence:
- Public issue: https://github.com/kbatsuren/MorphyNet/issues/8
- Maintainer reply: https://github.com/kbatsuren/MorphyNet/issues/8#issuecomment-2382559296
- Search for a public WiktConv repository returned no matching repository on 2026-12-16.

Disposition: retain MorphyNet as research-only. The maintainer's offer makes private source recovery a possible next step, not a provenance clearance or licence determination. No source records or relations are approved or imported.


## CatVar source-signature and external-deployment review (2026-12-16)

A source-level re-check of the official CatVar 2.1 README and released data format adds useful precision to the existing hold.

CatVar 2.1 is explicitly copyright University of Maryland (2003) and licensed under the Open Software License 1.1 (OSL-1.1). The release README documents per-word source signatures in each cluster record (for example, `avoid_V%31`, `avoidance_N%11`, and `avoidable_AJ%1`) and decodes the source identifiers. The documented inputs include WordNet 1.6, the Brown Corpus, ENGLEX, NOMLEX-derived pairs, the LCS lexicon, LDOCE-derived pairs, and author extensions. This means the published format preserves more source attribution than a flat cluster list: individual word entries can carry distinct source signatures. The README also says the Porter stem is included in search output, but does not list it as a separate source signature in the table.

This may support a future technical audit that separates candidate entries by recorded source signature rather than treating every entry as having identical provenance. It does not establish that an individual signature completely captures all upstream contributions to a cluster, that the source data may be relicensed, or that the OSL obligations disappear for a filtered or transformed CatVar extract. The source records and the cluster construction method still require source-specific review.

The OSL-1.1 text is especially important for Boku's web delivery model. Sections 1(c) and 5 require copies of the Original Work and Derivative Works that are distributed to the public to be licensed under OSL-1.1, and define External Deployment to include network applications through which others may use a derivative work. Section 6 also requires preservation of relevant notices and a prominent notice that the derivative work was modified. This is a material compatibility question for a publicly accessible dictionary, not merely a question of adding a dataset attribution line. No legal conclusion is made here about whether any proposed Boku use would constitute a derivative work or whether the relevant rights-holder could offer alternative terms.

The source paper confirms that CatVar combines curated lexical resources and automated methods; its main database source signatures are therefore valuable provenance metadata, but should not be confused with an independently verified derivational-family annotation for every pair in a cluster.

Disposition: retain CatVar outside Boku's release candidate. A future review could test whether any narrowly selected source-signature subset is useful, but only after checking the precise source contribution, upstream licence/permission, the OSL-1.1 external-deployment implications, and qualified rights review. Do not import or publish CatVar clusters or derived relations at this stage.

Evidence:
- CatVar 2.1 release README and signature schema: https://github.com/nizarhabash1/catvar
- Official CatVar description and source list: https://clipdemos.umiacs.umd.edu/catvar/
- CatVar research paper: https://aclanthology.org/2003.mtsummit-systems.9/
- OSL-1.1 full text and External Deployment clause: https://spdx.org/licenses/OSL-1.1.html
