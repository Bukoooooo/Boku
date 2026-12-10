# BAWF and CatVar source assessment

## Purpose

Evaluate two additional English morphology resources as possible sources of vocabulary coverage and family evidence for Boku. This document is a source and licensing assessment only. It does not approve any lexical entry, family, or relationship, and it does not authorize changes to the application.

## 1. British and American Word Families (BAWF), V1

### Source identity and pinned snapshot

- Project: https://cgg-projects.github.io/BAWF_V1/
- Repository: https://github.com/CGG-PROJECTS/BAWF_V1
- Repository snapshot inspected: commit `be24901b2083e7662bef5a1e53588f5d5a12e24f` on `main`.
- Repository README states: Creative Commons Attribution 4.0 International (CC BY 4.0).
- The newer BAWF_V2 GitHub repository currently contains only its website shell; the inspected data files are in BAWF_V1.

### Available datasets

The pinned V1 repository contains:

| File | Repository size | Intended content |
|---|---:|---|
| `BAWF_FINAL.csv.gz` | 15,156,179 bytes | Main word-family database |
| `BAWF_Compound_Words_FINAL__Main_Compound.csv.gz` | 1,798,814 bytes | Compound-word records |
| `BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz` | 3,155,882 bytes | Compound family-size statistics |
| `BAWF__freq_and_familair_families.csv.gz` | 3,024,345 bytes | Curated familiar word-family list |
| `BAWF_alt_basewords_Wiktionary_etymology.csv` | 11,569,757 bytes | Alternative bases and Wiktionary etymology evidence |

The published paper reports approximately 319,999 non-compound wordforms and 57,945 compounds. It describes fields for surface word, suggested baseword, root, Greek/Latin root, prefixes, suffixes, frequency, family size, familiarity, reading age of acquisition, and expected grade level. The repository README documents additional fields including alternative basewords from Nation, Brysbaert et al., and MorphyNet.

### Evidence quality and limitations

- BAWF uses GPT-4.1 fine-tuned on approximately 6,000 morphologically coded MorphoLex words to generate morphology parses for a much larger word list.
- The paper reports 73% exact overall coding agreement with MorphoLex for the 65,900 overlapping words, with 79% root agreement and 81% baseword agreement. These are cross-dataset comparison figures, not a guarantee that individual BAWF entries are correct.
- The authors explicitly acknowledge that some parses are incorrect, incomplete, or suboptimal.
- BAWF includes multiple conceptual groupings: baseword families, roots, Greek/Latin etymological roots, and compounds. These must remain separate evidence dimensions. A shared root or a suggested baseword is not automatically a direct derivational edge.
- The paper states that the main morphology parses exclude inflectional morphemes; separate frequency/familiarity and compound information must not be mistaken for derivational validation.

### Licensing and upstream provenance

- The BAWF V1 repository README explicitly declares CC BY 4.0. Preserve attribution and the pinned source revision for any permitted reuse.
- The paper says the BAWF coding was trained on approximately 6,000 words from MorphoLex. MorphoLex has separate non-commercial licensing concerns already noted in this project. The relationship between that training material, generated BAWF outputs, and the repository's CC BY 4.0 declaration has not been legally resolved here.
- The dataset also draws on Wiktionary and corpus-derived frequency information from BNC2014 and COCA. The paper notes that raw COCA counts are not listed in accordance with COCA terms. Review field-level upstream provenance and terms before redistributing BAWF-derived data.
- Therefore, CC BY 4.0 is the repository's declared license, not a substitute for a field-by-field upstream rights review. Keep the dataset as a separately attributed research source until that review is complete. Do not copy MorphoLex itself into Boku.

### Recommended use in Boku research

BAWF is a high-value supplemental candidate source for broad vocabulary coverage, morphology hypotheses, compounds, frequency, and educational metadata. If audited, preserve each original BAWF row and field; retain source revision, file hash, and exact source row; keep baseword, root, classical-root, affix, and compound evidence in separate fields; compare against MorphyNet, Open English WordNet, Linguabase, SCOWL, and Boku vocabulary; and route disagreements to review. Do not convert BAWF baseword or root groupings into approved directed derivational edges automatically.

## 2. CatVar 2.1

### Source identity and semantics

- Official download page: https://clipdemos.umiacs.umd.edu/catvar/download.html
- Resource: CatVar 2.1, University of Maryland, 2003.
- The official page describes clusters of uninflected lexemes and their part-of-speech variants. Example members can include verb, noun, adjective, and adverb forms.
- CatVar clusters are useful for identifying possible categorial variants, but a cluster does not itself provide a fully directed derivational path for every member pair.

### License findings

The official download page states that CatVar 2.1 is licensed under the Open Software License version 1.1 (OSL-1.1). The displayed license includes material conditions relevant to Boku:

- Copies of the original work and derivative works distributed publicly must be licensed under OSL-1.1.
- External deployment of a derivative work, including making it available as a network application to other people, is deemed distribution.
- Derivative-work source code must retain the original notices and include a prominent attribution notice that it has been modified.
- The license requires reasonable efforts to obtain recipients' express assent when distributing copies.

This is a materially different obligation from CC BY 4.0. Because Boku has a public repository and public web app, importing CatVar-derived material into those outputs could trigger OSL-1.1 conditions. Do not include CatVar data or derivative family records in the public Boku repository or app unless a separate legal compatibility review explicitly clears that use.

### Recommended use in Boku research

Keep CatVar outside the Boku data pipeline for now. Its POS-variant clusters may be useful as a separate comparison source, but licensing compatibility must be resolved before downloading, transforming, or distributing its contents. Do not treat CatVar cluster membership as proof of direct derivation.

## Current decision

- BAWF V1: admit as a **separate, attributed, review-only candidate source**, subject to upstream provenance review before redistribution.
- CatVar 2.1: **hold** from Boku ingestion and public deployment pending OSL-1.1 compatibility review.
- No source-derived relationships are approved.
- No learner-facing data, application files, or `main` branch files are changed by this assessment.

## References

- BAWF V1 repository and README: https://github.com/CGG-PROJECTS/BAWF_V1
- Green, Hiebert, and Coxhead (2026), *Patterns of morphology in children's print*: https://doi.org/10.3389/fpsyg.2026.1985734
- CatVar 2.1 official download page and OSL-1.1 text: https://clipdemos.umiacs.umd.edu/catvar/download.html
