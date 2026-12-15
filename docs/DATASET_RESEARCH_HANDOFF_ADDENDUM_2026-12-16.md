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
