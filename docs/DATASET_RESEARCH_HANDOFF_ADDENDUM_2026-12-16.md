# Dataset research handoff addendum: WordNet licensing clarification

Date: 2026-12-16  
Branch: `research/dataset-integration-2026-12-12`  
Scope: clarification to the 2026-12-15 dataset research handoff. This addendum does not approve a source, assertion, package or production release.


> **Current status (supersedes earlier interim checkpoints below):** BAWF V1's five pinned CSV assets have all been byte/hash verified, decoded, schema-inspected and counted in successful audit run [49746612277](https://github.com/Bukoooooo/Boku/actions/runs/49746612277). The private eight-source audit passed in run [49748896661](https://github.com/Bukoooooo/Boku/actions/runs/49748896661). The consolidated integration control suite now includes BAWF decoder/remaining-asset tests, Lira candidate tests, and the external-candidate register tests; all **381 tests passed** in run [49760870269](https://github.com/Bukoooooo/Boku/actions/runs/49760870269). Earlier statements in this chronological log that these assets were uninspected, audits were queued, or these candidate tests were outside the consolidated suite are historical interim checkpoints and are superseded by the final sections below. Human rights and linguistic approvals remain open; no source rows have been approved or imported.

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

## Completed redundant relation-pair reconciliation (2026-12-16)

The queued run [49651403215](https://github.com/Bukoooooo/Boku/actions/runs/49651403215) completed successfully. All 31 job steps passed, including local candidate-graph aggregation, private repeated-payload row sampling, endpoint-form comparison, relation-pair comparison, removal of private staging/review queues, and aggregate-only artifact upload. Aggregate artifact [16938923042](https://github.com/Bukoooooo/Boku/actions/runs/49651403215/artifacts/16938923042) is available until 2026-12-22 22:54:35 UTC.

The aggregate relation-pair report records:
- 204,796 Etymology-DB candidate typed pairs and 8,279 review typed pairs in the English-to-English comparison scope.
- For UniMorph, 30,152 general typed pairs compared with 204,796 Etymology-DB candidate typed pairs; exact typed-pair overlap is **zero**.
- Ordered endpoint-pair overlap is **61**; unordered endpoint-pair overlap is **1,390**. The report explicitly treats these as manual-review leads only because endpoint matches do not establish relation-label equivalence, POS/sense equivalence, or semantic direction.
- Review-only overlap is separately retained: one ordered endpoint pair and 34 unordered endpoint pairs. No review-only pair is promoted into the candidate overlap.
- No candidate was approved, merged or imported.

The repeated-payload review packet contains 86 checksum-verified private source rows: 44 Etymology-DB rows sampled from 20 groups and 42 UniMorph rows sampled from 20 groups. All groups remain pending human review; automatic decisions: **zero**. The public artifact exposes aggregate counts only, without words, hashes or row locators.

The run completed private cleanup before artifact upload. This is a redundant reconciliation refresh, not independent corroboration or rights clearance; it does not supersede the earlier successful full reconciliation's release-gate conclusions. No raw private payloads were published. No merge, production import, deployment, or change to `main` or the live website was performed.



## Alternative morphology-source screening (2026-12-16)

A targeted search for additional English derivational resources identified several possible leads, but none currently qualifies as a new cleared source for Boku:

- **BAWF (British and American Word Families)** is a substantial new research lead, not merely an informal wordlist. Its 2026 peer-reviewed paper describes approximately 378,000 English wordforms, including a curated set of roughly 15,991 familiar baseword families (about 50,237 wordforms). The full database is based on Wiktionary entries attested in large British/American corpora. Its morphological parses were generated by fine-tuning GPT-4.1 on about 6,000 MorphoLex examples, then coding the larger target list; reported agreement against MorphoLex was 73% for complete coding, 79% for roots and 81% for basewords. The authors explicitly discuss parse disagreements and errors, and the model was instructed not to code inflections. Classical-root assignments follow a separate pipeline combining Wikipedia root lists with Wiktionary “Derived Words” and “Related Words” sections. This makes BAWF valuable for learner-vocabulary coverage, prioritization, and evaluation, but it is not independent confirmation of MorphoLex-derived analyses and its AI-generated family edges must not be treated as verified facts. The project page says “Creative Commons” without naming the exact licence; the paper points to an OSF repository for data/code, but the exact licence and per-component upstream rights still need verification. Keep it as a high-priority review/evaluation lead, not an importable source pending exact OSF file/version, licence, source lineage, and row-level quality checks.
- **CommonMorph English (UK)** advertises 5,091 verified forms under CC BY 4.0 and provides UniMorph-compatible inflection exports plus extended analyses and lexicon/stem exports. This is an inflectional resource, not an independent derivational-family source. It may be useful as a future inflection quality-control comparison, but its verification protocol, source lineage, and export-level provenance should be checked before use. It does not resolve the current derivation/family coverage gap.
- **DErivBase** is not an English resource: the University of Stuttgart describes it as a German derivational lexicon extracted from the SDeWAC corpus using HOFM. Its CC BY-SA 3.0 terms do not make it relevant English-family evidence. The same official page distinguishes DErivCELEX as based on German CELEX, so it is not a clean new English source either.
- **UDer 1.1** is a harmonized collection rather than an independent source. Its official inventory identifies CatVar as the English resource and lists the English Morph-Semantic Database under CC BY-NC-SA 3.0, which is not suitable for Boku's commercial-use clearance path without additional permission. UDer therefore does not provide a newly cleared English derivational dataset.

These findings are screening results, not legal opinions or approvals. No new source was imported, no candidate was promoted, and no production or live-site change was made.

Evidence:
- BAWF database and its data/AI caveats: https://cgg-projects.github.io/BAWF_V1/
- CommonMorph English (UK) dataset page: https://www.common-morph.com/dataset/22
- University of Stuttgart DErivBase/DErivCELEX description: https://www.ims.uni-stuttgart.de/forschung/ressourcen/lexika/derivbase/
- Official UDer 1.1 resource inventory and per-resource licences: https://ufal.mff.cuni.cz/universal-derivations


## BAWF technical-method and provenance clarification (2026-12-16)

The 2026 BAWF paper was examined directly, beyond the project landing page. It reports approximately 378,000 wordforms, about 15,991 curated familiar baseword families, and 50,237 wordforms in that curated subset. The main morphological coding pipeline fine-tuned GPT-4.1 on approximately 6,000 MorphoLex examples (1,000 compounds, 2,000 prefixed, 2,000 suffixed, and 1,000 simplex words), then applied the model to the larger Wiktionary-derived target list. The authors report 73% exact overall coding agreement with MorphoLex across 65,900 shared words, 79% root agreement, and 81% baseword agreement; they also state that agreement is not accuracy for each individual word and discuss ambiguous parses and model errors. The model was instructed to follow MorphoLex conventions and exclude inflectional morphology.

This changes the screening priority: BAWF is a high-value learner-vocabulary coverage and evaluation resource, particularly its curated familiar-family subset and frequency/familiarity variables. It does not establish 378,000 independently human-verified family relations. Its training dependency on MorphoLex means agreement between the two is not independent corroboration. Classical Greek/Latin root assignments are a distinct pipeline using Wikipedia-derived root lists and Wiktionary “Derived Words” and “Related Words” entries; they should not be conflated with the GPT-coded baseword/root parses.

The paper says the data and code are available through an OSF repository and the website says “Creative Commons”, but the exact data-file licence was not identified in the accessible project materials reviewed. The landing page does not supply a per-component rights register. The dataset's Wiktionary/corpus inputs and the additional Wikipedia-derived root pipeline require source-specific rights/provenance assessment rather than assuming that a general Creative Commons statement clears every component.

Disposition: prioritize BAWF for schema inspection, coverage benchmarking against Boku's vocabulary, and a small manually reviewed quality sample if the exact versioned files and licence can be obtained. Do not import its family edges or use its output as independent corroboration until file-level provenance, licence, and quality controls are established.

Evidence:
- BAWF research paper and methods/results: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1985734/full
- BAWF project data/download page: https://cgg-projects.github.io/BAWF_V1/
- MorphoLex paper and source repository: https://pubmed.ncbi.nlm.nih.gov/29124719/ and https://github.com/hugomailhot/MorphoLex-en
- OSF data/code link supplied by the paper: https://tinyurl.com/43e3te39



## MorphoLex training-source licence and BAWF V2 follow-up (2026-12-16)

The official MorphoLex-en repository's current `LICENSE.md` was fetched directly from its `master` branch. It identifies the dataset/repository material as **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. The README identifies the repository as the lexical database for approximately 70,000 English words and cites Sánchez-Gutiérrez et al. (2017/2018). The licence is therefore a material restriction for BAWF's stated training pipeline, which fine-tuned GPT-4.1 on approximately 6,000 MorphoLex examples.

This does not by itself settle whether, or to what extent, BAWF model outputs are legally adapted material, nor does it determine whether the MorphoLex repository licence covers every underlying component in the same way. Those are questions for qualified rights review. It does mean the MorphoLex training dependency cannot be treated as a routine permissive or commercial-use-cleared input. The BAWF output's own licence statement does not answer the upstream question.

A further version check found a live **BAWF V2** project page in addition to the V1 page discussed in the paper. V2 describes downloadable compressed CSVs for a curated word-family list, full word-family database, compound database, and compound statistics. It continues to describe the project only as “Creative Commons” without naming a specific licence on the page inspected. V2 may represent an evolving/newer dataset release, so the 2026 paper's V1 methodology and counts should not automatically be assigned to V2 without a versioned release note or file manifest. No downloadable file was ingested in this check, and no V2 data schema, checksum, exact licence, or upstream source manifest was verified.

Updated disposition:
- Keep BAWF V1 and V2 out of the import/release path pending exact file/version identification, file-level licence, source/component provenance, and qualified review of the MorphoLex CC BY-NC-SA 4.0 training dependency.
- BAWF remains useful for research-only coverage benchmarking and candidate prioritization, provided any analysis does not redistribute restricted dataset material and is separately reviewed.
- Do not assume that a V2 page or “Creative Commons” label changes the upstream MorphoLex issue or grants commercial redistribution rights.
- Continue to treat BAWF-generated parses as fallible predictions, not verified family edges or independent corroboration.

Evidence:
- MorphoLex official licence file: https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md
- MorphoLex official repository README: https://github.com/hugomailhot/MorphoLex-en/blob/master/README.md
- BAWF V2 project/download page: https://cgg-projects.github.io/BAWF_V2/
- BAWF V1 project page: https://cgg-projects.github.io/BAWF_V1/
- 2026 BAWF paper and stated MorphoLex fine-tuning method: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1985734/full



### BAWF V2 URL/repository correction (2026-12-16)

The GitHub repository linked to the BAWF_V2 Pages URL was inspected directly through the GitHub connector. Its `main/index.html` is a redirect stub whose meta-refresh, canonical URL, and JavaScript all point to `https://cgg-projects.github.io/BAWF_V1/`. The visible fallback link contains a malformed extra leading “h”, but the actual redirect target is BAWF_V1. The V1 repository contains the substantive `README.md` and `index.html` files.

Accordingly, the previously observed search-indexed BAWF_V2 page content should not be treated as evidence of a separate V2 dataset release. The V2 URL currently resolves/redirects to V1; no distinct V2 repository data files were found in the repository inspected. The current research target is therefore the V1 project and its underlying files. Exact data-file licence and component provenance remain unresolved.

Evidence:
- BAWF_V2 redirect source: https://github.com/CGG-PROJECTS/BAWF_V2/blob/main/index.html
- BAWF_V1 repository README: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/README.md
- BAWF_V1 project page: https://cgg-projects.github.io/BAWF_V1/



### BAWF V1 repository licence and downloadable-file inventory (2026-12-16)

The official BAWF_V1 repository README was fetched from its `main` branch. Unlike the generic wording on the project landing page, the README explicitly states: **“This work is licensed under a Creative Commons Attribution 4.0 International License.”** The repository root does not contain a file named `LICENSE` or `LICENSE.md` (the direct `LICENSE` fetch returned 404). The README's wording is positive evidence of a CC BY 4.0 declaration for “this work”, but the exact scope over each separately hosted data file and third-party component is not fully itemized.

The official `index.html` identifies four downloadable compressed CSV assets:
- `BAWF__freq_and_familair_families.csv.gz` (curated familiar-family list; filename spelling preserved exactly);
- `BAWF_FINAL.csv.gz` (full word-family database);
- `BAWF_Compound_Words_FINAL__Main_Compound.csv.gz` (main compound database);
- `BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz` (compound family-size statistics).

The same page's column documentation labels basewords as LLM-suggested, GPT-coded word parts/roots and prefixes/suffixes as AI-assisted estimates, and the classical Greek/Latin-root and Wiktionary-etymology fields as separate processing paths. This confirms that a data-level review must preserve those distinct origins and confidence classes.

The V1 page also documents alternative baseword fields from Nation's BNC/COCA list, Brysbaert et al., and MorphyNet. The paper says the GPT model was fine-tuned on MorphoLex. These dependencies reinforce that a single CC BY 4.0 README statement does not independently resolve the rights or redistribution terms of all upstream components. In particular, the official MorphoLex repository's CC BY-NC-SA 4.0 notice is now verified. The exact legal effect of that training use on BAWF model outputs remains a qualified-review question, not a conclusion in this audit.

Disposition: record the BAWF V1 README's CC BY 4.0 statement as a declared project licence, not a blanket clearance of every upstream component. The four CSV filenames are now identified, but no CSV payload was downloaded, hashed, schema-checked, or compared against Boku in this step. Before any use, pin the exact file bytes/version, inspect data-level metadata and source fields, and obtain qualified review of the MorphoLex and other upstream dependencies.

Evidence:
- BAWF_V1 README and licence declaration: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/README.md
- BAWF_V1 index and download links: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/index.html
- MorphoLex CC BY-NC-SA 4.0 licence: https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md



### BAWF V1 field-level documentation and binary inspection limitation (2026-12-16)

A direct source inspection of the official BAWF_V1 `index.html` confirms four data endpoints and the website's CSV parsing contract. The browser code loads each `.csv.gz` file, decompresses it, and parses it with Papa Parse using a header row, greedy empty-line skipping, and string-valued fields (`dynamicTyping: false`). It cleans BOM/zero-width characters and whitespace from headers. The website's field guide documents these groups:

- **Wordform/lemma:** `Word`, `FLemma`, wordform Zipf frequency and recomputed frequency, and `GPT_Coded_Word_Parts`.
- **Family/baseword:** `Baseword`, family Zipf frequency, `Baseword_Family_Size`, and alternative baseword fields attributed to Nation (2017), Brysbaert et al. (2016), and Batsuren et al. (2021).
- **Morphology:** `GPT_Root`, `Prefix_1` through `Prefix_3`, and `Suffix_1` through `Suffix_6`, explicitly described as GPT/LLM-assisted or estimated.
- **Classical etymological roots:** `Greek_Latin_Root_1` and Greek/Latin Wiktionary meaning/etymology fields, described as a separate extraction/LLM-reading path.
- **Educational/frequency measures:** morpheme-count estimates with and without inflections, reading age of acquisition, vocabulary grade level, and GPT-estimated familiarity.

The source page distinguishes the curated familiar-family dataset from the full corpus-attested word-family database. It describes the curated list as frequent/familiar families, and the full database as broader. The README says the focused view is trimmed to families with familiarity ratings above approximately 3.5. This is a useful selection distinction for a learner dictionary, but familiarity and educational estimates remain estimates, not lexical correctness labels.

A direct attempt to retrieve the four `.csv.gz` payloads through the connected GitHub fetch interface was rejected because it only accepts UTF-8 text and does not support binary downloads. Therefore this pass has **not** verified actual CSV headers, row counts, compressed sizes, checksums, duplicate keys, or record-level Boku overlap. The field list above is the website's published data dictionary, not a substitute for inspecting the files themselves.

Research consequence: the most promising next comparison, if the compressed files can be acquired through an authorized binary-capable route, is the curated familiar-family CSV first, then the full database. Keep the four files separate; do not flatten compound statistics into word-family edges. Retain all alternative baseword columns as competing proposals rather than selecting one automatically. Keep GPT/LLM parses, classical-root extraction, and corpus frequency/familiarity measures in distinct evidence namespaces. No BAWF record is approved or imported by this documentation step.

Evidence:
- BAWF_V1 website implementation and field guide: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/index.html
- BAWF_V1 README and declared CC BY 4.0 project licence: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/README.md



## BAWF alternative-baseword sources: family-definition and licence distinctions (2026-12-16)

A primary-source review of the two published word-family references exposed in BAWF's `ALTBASE` columns adds important constraints to any later evaluation.

### Nation BNC/COCA Level 6

The official Wellington information sheet states that Nation's BNC/COCA lists use Bauer–Nation Level 6 family criteria. This is deliberately broad and includes regular inflections (Level 2) plus selected restricted derivational affixes across Levels 3–6. The official sheet explicitly describes the family members as useful for receptive vocabulary/text analysis and distinguishes a more restricted Level 3 partial list. Thus a BAWF alternative baseword sourced from this field is a pedagogical family-membership/baseword proposal, not a pure derivation relation. Do not turn its membership into derivation edges without separately identifying whether the connection is inflection, derivation, or a broader pedagogical grouping.

The official Wellington information sheet provides citation/version guidance and methodology but does not state a dataset licence in the inspected document. A third-party R package currently documents a CC BY-SA 4.0 snapshot of the Nation list, but this is not the rights-holder's official licence statement and does not independently clear BAWF's embedded copy. Record the licence as **not confirmed from the primary source** until the original distribution terms or rights-holder confirmation are obtained.

### Brysbaert et al. (2016) word-family list

The 2016 paper states that its supplementary data contains 61,800 lemmas grouped into 18,269 word families. Its stated family construction was intentionally maximal: all words reasonably derivable from a base were grouped, and compounds were split into constituent families unless their meaning was not derivable from the parts. The authors explicitly describe this as a broad estimate of family size, not a conservative derivational lexicon. A later discussion of the resource notes that the grouping is based on orthographic form and does not itself account for part of speech; manual corrections may be needed for homographs. This is particularly relevant to Boku because one spelling can represent unrelated POS/senses.

The article itself is explicitly CC BY, and the paper identifies supplementary material as available online. The exact supplementary file and its own metadata have not yet been fetched, so record the list as **promising for broad learner-family coverage, but not yet file-level rights-cleared**. The supplementary list should not be used as a source of POS-specific derivation edges without homograph and sense review.

### Implications for BAWF and Boku

BAWF's Nation and Brysbaert alternative-baseword fields are not independent validations of a single strict morphological ontology:
- Nation Level 6 mixes inflections with selected derivational affixes and is designed for receptive vocabulary coverage.
- Brysbaert et al. deliberately used a maximally inclusive family definition and grouped compounds by constituent families when transparent.
- MorphyNet alternative bases have their own Wiktionary/CogNet lineage and unresolved source-specific rights/provenance issues.
- BAWF's own GPT-assisted baseword/morphology output is separately model-generated and was fine-tuned using MorphoLex examples.

Preserve each ALTBASE field as a separate named proposal with its own source, version, family definition, and licence status. Never use majority vote across these columns as automatic proof of a derivational relation. They may be valuable for prioritizing likely learner-facing family groupings for later human review, but the source definitions must remain visible.

Evidence:
- Nation official BNC/COCA list methodology and family levels: https://www.wgtn.ac.nz/__data/assets/pdf_file/0004/1689349/Information-on-the-BNC_COCA-word-family-lists-20180705.pdf
- Wellington official vocabulary lists page: https://www.wgtn.ac.nz/lals/resources/paul-nations-resources/vocabulary-lists
- Third-party CC BY-SA 4.0 snapshot declaration (not primary rights evidence): https://ryuya-dot-com.r-universe.dev/ldfreq/doc/reference-data.html
- Brysbaert et al. (2016), especially stimulus list/family construction and supplementary-material statement: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01116/full
- BAWF V1 README/ALTBASE field definitions: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/README.md



### Brysbaert supplementary file identity and family-definition refinement (2026-12-16)

A follow-up located a concrete supplementary-file identity for Brysbaert et al. (2016): `Data_Sheet_1.XLSX`, reported as a 2.03 MB Office document on the article's ResearchGate supplementary-material record, which labels the supplement CC BY 4.0. The primary Frontiers article itself explicitly carries CC BY and states that the 61,800-lemma list and the resulting 18,269 word families are in its supplementary materials. This materially strengthens the provenance and licence lead, but the actual workbook bytes, checksum, worksheets, row structure, and embedded notice have not yet been inspected. The ResearchGate record is a secondary hosting page, not a substitute for retrieving and verifying the publisher/author-hosted original file.

The 2016 paper's own description confirms the family grouping is intentionally maximal: it includes all forms the authors considered reasonably derivable from a base and splits compounds into their constituent families unless the compound meaning is not derivable. It is therefore best treated as a broad receptive-vocabulary/word-family reference, not a conservative, POS-disambiguated derivational lexicon. The paper also warns that the boundary between base and derived words is unclear in a few thousand borderline cases and gives examples where historically or semantically related words may not be morphologically related under present-day rules.

Updated disposition: prioritize retrieval of the publisher/author-hosted `Data_Sheet_1.XLSX` and verify its exact contents and licence metadata. If verified, it could be a strong learner-vocabulary coverage and broad-family benchmark for Boku, but its memberships must remain a separate family-definition layer. Do not treat the grouping as strict derivation or collapse it into Boku's derivation graph without POS/sense review.

Evidence:
- Primary article's list size, broad family construction, supplementary-material reference, and CC BY article notice: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01116/full
- Supplementary record naming `Data_Sheet_1.XLSX`, file size and CC BY 4.0 metadata (secondary host): https://www.researchgate.net/publication/306425629_Supplementary_Material



### BAWF paper table-level coverage figures (2026-12-16)

A further extraction from the 2026 paper's full text confirms the headline database size and adds the published table-level counts:
- 319,999 wordforms excluding compounds;
- 57,945 compounds;
- 163,781 unique GPT-suggested base words;
- 157,739 unique GPT-suggested roots;
- 1,437 unique Greek/Latin roots;
- 76,749 non-compound wordforms with Greek/Latin roots;
- 1,016 unique prefixes and 69,286 prefixed wordforms;
- 1,125 unique suffixes and 94,448 suffixed wordforms.

The curated familiar-family list is approximately 16,000 families (the paper reports about 15,991). Its familiar-word filter uses GPT-estimated familiarity above 3.5, which the authors associate with approximately 90% of speakers knowing the words. The paper's school-text coverage analysis estimates that approximately 2,100–3,100 familiar families reach 90% token coverage and 4,100–7,900 reach 95%, depending on corpus. These are coverage estimates for the examined school-text corpora, with compounds, words absent from Wiktionary, proper nouns and abbreviations excluded; they should not be generalized to all English texts or to Boku's full user population.

These figures strengthen BAWF's potential as a learner-facing coverage and prioritization benchmark, but do not upgrade its model-generated morphology to verified lexical facts. The paper itself labels the baseword/root outputs GPT-suggested and the prefix/suffix inventory GPT-generated. The very high count of unique base words/roots relative to the curated familiar subset also reinforces that the broad full database is a discovery resource, not a pre-curated learner dictionary.

Evidence:
- 2026 BAWF paper, database scope, Table 1/2, and school-text coverage analysis: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1985734/full
- Full-text PMC mirror: https://pmc.ncbi.nlm.nih.gov/articles/PMC13724558/



### Nation BNC/COCA primary institutional reuse statement (2026-12-16)

A further primary institutional check found the University of Wellington's Paul Nation resources landing page states that the resources may be used under **CC BY-SA 4.0 or GPL v2/v3, as appropriate to the resource**. The official vocabulary-analysis-programs page confirms that Range includes the BNC/COCA word-family lists and provides a Range package specifically containing the 25,000 BNC/COCA Level 6 lists (version 1.0.0). This materially improves the rights evidence compared with the earlier third-party-only licence lead.

However, the institutional landing page does not map the licence choice to each individual resource on that page, and the downloaded Range archive/list payload and its own notice were not inspected in this pass. Therefore record the BNC/COCA list as **institutional CC BY-SA 4.0/GPL family-level terms, exact list-specific instrument still to verify**. The list is not simply unrestricted public-domain material. If BAWF reproduces the list's family/baseword memberships in its `ALTBASE Nation_2017` field, the CC BY-SA component may create a downstream attribution/share-alike compatibility question against BAWF's CC BY 4.0 project declaration. Do not conclude incompatibility without qualified review, but do not ignore the possible licence interaction.

This reinforces the product-data separation rule: Nation Level 6 membership is a broad pedagogical family assignment that includes regular inflections and selected derivational affixes. Preserve it as a named family-definition layer, not as strict derivational edges.

Evidence:
- University of Wellington Paul Nation resources reuse statement: https://www.wgtn.ac.nz/lals/resources/paul-nations-resources
- University of Wellington Range download page, including BNC/COCA 25,000 list package: https://www.wgtn.ac.nz/lals/resources/paul-nations-resources/vocabulary-analysis-programs
- Official BNC/COCA family-level methodology: https://www.wgtn.ac.nz/__data/assets/pdf_file/0004/1689349/Information-on-the-BNC_COCA-word-family-lists-20180705.pdf


### Nation BNC/COCA Level 6 exact archive and reproducible snapshot lead (2026-12-16)

A source-level follow-up located a reproducible third-party snapshot of the official Wellington Range archive in the public `Ryuya-dot-com/ldfreq` repository. Its resource notice identifies the original file as `BNC_COCA_25000.zip`, retrieved from the official Wellington download endpoint on 2026-10-06, and records archive SHA-256:

`ac81c7a60e5c76cd2bbf0c59b0501808f0d4fa026b2936919dd54329a9bb6a69`

The repository includes a rebuild script that checks this archive hash before extraction, checks expected source structure, and reproduces the following inventory:
- `basewrd1.txt` through `basewrd25.txt`: 75,679 wordform/member rows across 25,000 headword families;
- `basewrd31.txt` through `basewrd34.txt`: 29,798 separate supplementary rows for proper names, marginal words, transparent compounds and acronyms;
- `basewrd26.txt` through `basewrd30.txt`: placeholder slots, excluded from the dictionary and supplementary tables.

The conversion preserves source spellings, capitalization, order and indentation-defined family membership. It does not infer POS, senses, affix analyses, missing members or spelling corrections. The terminal Range field `0` is retained as a flag, not treated as a frequency. The repository's documentation describes the core list as Bauer–Nation Level 6 membership and distinguishes that inclusion level from frequency/range bands 1–25.

The third-party resource notice maps this particular list data to **CC BY-SA 4.0**, citing the official Wellington statement that resources use CC BY-SA 4.0 or GPL v2/v3 as appropriate. This is a substantially more specific, reproducible licence claim than the earlier institutional umbrella statement alone. It is still a third-party mapping of the official terms to this particular resource, not a licence file fetched from the original archive or a direct rights-holder confirmation. The archive itself has not yet been downloaded and independently hashed in this Boku research environment. Treat the archive hash, file inventory and licence mapping as a strong reproducibility lead, not as an independently verified Boku mirror or legal clearance.

Research consequence: Nation's list can now be specified much more precisely for future evaluation. It is a broad pedagogical family inventory, not a POS/sense-disambiguated derivational lexicon. Keep the 25 frequency/range bands separate from the supplementary lists, retain original family IDs/source line mapping if the archive is later obtained, and never convert family membership wholesale into derivation edges. The ShareAlike implications for any redistributed adaptation still require qualified rights review.

Evidence:
- Third-party source notice and archive hash: https://github.com/Ryuya-dot-com/ldfreq/blob/cc802e08103ba6dcfef9e878984ed8951ba95d0d/inst/licenses/resources/bnccoca/NOTICE.md
- Reproducible extraction script and expected row-count checks: https://github.com/Ryuya-dot-com/ldfreq/blob/cc802e08103ba6dcfef9e878984ed8951ba95d0d/experiments/build-bnccoca.R
- Resource schema, counts, licence and family-membership limitations: https://ryuya-dot-com.r-universe.dev/ldfreq/doc/manual.html
- Official Wellington resources and reuse statement: https://www.wgtn.ac.nz/lals/resources/paul-nations-resources
- Official Range archive endpoint: https://www.wgtn.ac.nz/lals/resources/paul-nations-resources/vocabulary-analysis-programs/range/BNC_COCA_25000.zip

Disposition: keep Nation BNC/COCA Level 6 as a research-only, separately versioned learner-family benchmark. The exact archive and a reproducible third-party conversion are now identified, but Boku has not independently downloaded, hashed or compared the archive, and no records are approved or imported.


### BAWF V1 binary asset retrieval: exact Git object identities and compressed sizes (2026-12-16)

The GitHub file interface was retried using its Base64 encoding mode. Unlike the earlier UTF-8-only attempt, this successfully returned all four official BAWF V1 compressed CSV payloads as Base64. The payloads were decoded in-memory only far enough to count their exact compressed byte lengths. No dataset content was written to the Boku repository or to a public artifact.

| Official asset | Compressed bytes | GitHub blob SHA |
|---|---:|---|
| `BAWF__freq_and_familair_families.csv.gz` | 3,024,345 | `90524e1e15b90e109c7660db300d0878fbb0a678` |
| `BAWF_FINAL.csv.gz` | 15,156,179 | `6e7e14916a908f6a338166a5bc257309b6acddd4` |
| `BAWF_Compound_Words_FINAL__Main_Compound.csv.gz` | 1,798,814 | `54d14fb7739c339b4bc8903b6f9dfd73603295d1` |
| `BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz` | 3,155,882 | `239858affbf116e1519fa0be0d61ad70d20ca70b` |

The Base64 payload for the first file has the expected gzip magic bytes. The current execution environment does not expose `Blob`, `Response`, `atob`, or a usable gzip decompression primitive, so the compressed payload could not yet be decompressed and parsed in this pass. Accordingly, no SHA-256 of the compressed bytes, uncompressed size, CSV headers, record counts, duplicate counts, or Boku overlap is claimed. GitHub blob SHAs are object identifiers, not substitutes for SHA-256 checksums.

This resolves the earlier claim that the connector categorically could not retrieve the binary assets: it can return the binary data encoded as Base64. The remaining blocker is a compatible decompression/inspection runtime or another authorized binary-capable execution path. The four exact Git object identities and compressed sizes now provide stable retrieval targets for that next step.

Evidence:
- Curated familiar-family asset: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/BAWF__freq_and_familair_families.csv.gz
- Full database asset: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/BAWF_FINAL.csv.gz
- Main compound asset: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/BAWF_Compound_Words_FINAL__Main_Compound.csv.gz
- Compound family-size statistics asset: https://github.com/CGG-PROJECTS/BAWF_V1/blob/main/BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz

Disposition: BAWF remains research-only. Retrieval is now demonstrated, but no file has passed content inspection, provenance/rights review, or Boku overlap analysis. No records are approved or imported.



### Brysbaert supplementary material: primary full-text confirmation (2026-12-16)

A direct review of the PubMed Central full text for Brysbaert et al. (2016), PMC4965448, independently confirms the key facts previously identified through the article and secondary supplementary-file listing:

- The authors state that their supplementary material contains the 61,800-entry American-English lemma stimulus list.
- They explicitly describe the family assignment as **maximal**: words reasonably derivable from a base were grouped into its family, and compounds were split into constituent families unless the compound meaning was not derivable from those constituents.
- This produces 18,269 families; the paper says less strict choices could yield 20,000–25,000 families, while further pruning might reduce the count to around 18,000.
- The authors explicitly identify several thousand borderline base/derivative cases and discuss examples where historical or orthographic/semantic relatedness does not necessarily equal present-day morphological relatedness.
- The paper distinguishes receptive word knowledge from productive knowledge and notes that its yes/no recognition measure is a relatively shallow, width-oriented estimate, not evidence that a learner can define or use a word.

The PubMed Central record identifies the supplementary object as `Data_Sheet_1.XLSX`. This is now confirmed by a primary full-text repository record rather than only the secondary ResearchGate listing. However, the actual XLSX bytes have **not** yet been retrieved or inspected: workbook checksum, worksheets, headers, row structure, embedded notices, and exact row-level representation of the family groupings remain unknown. The article's open-access status is useful evidence, but do not assume the separate supplementary file's exact redistribution terms without checking the publisher/author-hosted object and its licence metadata.

Boku relevance: this remains a valuable broad learner-family benchmark, but it must be represented as a separate maximal-family membership layer. It must not be converted wholesale into strict derivation edges, nor used to infer POS/sense identity. Preserve ambiguous and compound memberships as source assertions with source/version provenance and review status.

Disposition unchanged: research-only; no data imported, no relation accepted, and no production change.

Evidence:
- Primary full text and explicit 61,800-lemma / 18,269-family method: https://pmc.ncbi.nlm.nih.gov/articles/PMC4965448/
- Primary publisher article and open-access publication record: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01116/full
- PubMed Central supplementary-material record identifies `Data_Sheet_1.XLSX`: https://pmc.ncbi.nlm.nih.gov/articles/PMC4965448/

### Brysbaert supplementary retrieval route and PMC distribution change (2026-12-16)

A follow-up retrieval-path audit found that the old PMC OA package workflow is no longer the correct forward path as of this research date. NCBI's 2026 distribution migration completed in August 2026: legacy FTP packages, the OA Web Service API and legacy Cloud prefixes were retired. PMC now exposes individual article dataset files through its AWS-backed Cloud Service. The PMC documentation also describes a separate BioC supplementary-material endpoint that can list or return supplementary-material text representations by PMCID.

For the Brysbaert article, the documented BioC list endpoint is:

`https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_xml/PMC4965448/list`

The documented API pattern supports a filename list, all available textual supplementary materials, or a numbered supplementary item. This is a concrete next retrieval route for confirming the supplementary filename and checking whether the XLSX contents have a text-extractable representation. It is **not** proof that the endpoint currently returns this article's workbook or the original XLSX bytes. The exact endpoint response was not retrievable in this environment, and no workbook bytes, metadata or content were obtained.

The current PMC AWS documentation states that article files are now individually accessible from the public `pmc-oa-opendata` bucket without login, with current inventory and path structure documented in the bucket README. This provides a second, current official retrieval route if the article is included in the applicable PMC dataset. Its exact article object path and supplementary object name still need to be resolved from the current inventory; do not reuse legacy FTP directory paths or assume the retired OA package API works.

Research consequence: update the next retrieval attempt to use the current BioC supplementary endpoint first for filename/content discovery, then the current PMC AWS inventory for original file retrieval if available. Keep the existing evidence boundary unchanged: the supplementary filename is primary-source confirmed, but the XLSX itself remains uninspected and its exact file-specific redistribution terms remain unverified. The secondary ResearchGate CC BY 4.0 label remains a lead, not a substitute for publisher/author-hosted licence evidence.

Evidence:
- PMC BioC supplementary-material API documentation and URL patterns: https://www.ncbi.nlm.nih.gov/research/bionlp/APIs/FAIR-SMART/
- PMC AWS article-dataset access documentation, including the August 2026 migration completion and current bucket: https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/
- NCBI's 2026 distribution transition announcement: https://ncbiinsights.ncbi.nlm.nih.gov/2026/02/12/pmc-article-dataset-distribution-services/
- PMC policy on supplementary materials and source file packaging: https://pmc.ncbi.nlm.nih.gov/pub/filespec

Disposition: retrieval route identified and documented; no supplementary file retrieved, inspected, hashed, licensed or imported. No linguistic relation approved and no production change.

### Brysbaert supplement: publisher storage policy and institutional repository rights metadata (2026-12-16)

A further source-chain check located two relevant publisher/institutional records:

1. Frontiers' author guidelines state that supplementary files are deposited in Figshare for permanent storage and receive a DOI. The same policy states that Frontiers articles published from July 2012 onward are CC BY 4.0. This gives a more targeted publisher-native route: resolve the Figshare deposit associated with DOI 10.3389/fpsyg.2016.01116, then inspect the item-level file metadata, licence and original download URL. The article page itself does not expose the Figshare item identifier in the accessible page text, and no exact Figshare record for this supplement has yet been resolved. The publisher's general CC BY 4.0 policy is strong context, but the supplementary item's own metadata and any third-party component notices still need to be captured before Boku treats the workbook as cleared.

2. Ghent University's institutional bibliography record for the article displays a CC0 1.0 copyright statement, but its download area lists only the full-text PDF (874.86 KB), not the Excel supplement. The CC0 notice is therefore recorded as an institutional rights lead for the article record/full-text deposit; it is **not** being extended to the missing XLSX by assumption. The page confirms that the institutional repository currently exposes no separate supplementary workbook in its own download list.

This narrows the next best action: search the Frontiers/figshare deposit by the article DOI or title and retrieve the item-level metadata, rather than relying on the generic PMC BioC endpoint for the original Excel file. The PMC BioC supplementary API is documented for BioC text representations and is limited to the PMC Open Access Subset; it remains a possible text-extraction route, not evidence of original XLSX availability. The current PMC AWS service remains the appropriate fallback for individual article files if the workbook is included in the article's available dataset package.

Evidence:
- Frontiers supplementary-material policy: supplementary files are deposited in Figshare and receive a DOI; post-July-2012 Frontiers articles are CC BY 4.0: https://www.frontiersin.org/journals/psychology/sections/quantitative-psychology-and-measurement/for-authors/author-guidelines
- Frontiers article page and supplementary-material statement: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01116/full
- Ghent University institutional record: CC0 1.0 statement, but only the article PDF is listed as a download: https://biblio.ugent.be/publication/8502468
- Figshare public API documentation for resolving public item metadata and file URLs: https://docs.figshare.com/v2/
- PMC BioC supplementary API scope and format: https://www.ncbi.nlm.nih.gov/research/bionlp/APIs/FAIR-SMART/

Disposition: a publisher-native storage route and an institutional rights lead are now documented, but the supplementary XLSX has still not been retrieved or inspected. Do not assign CC0 to the workbook based on the institutional article record. No dataset rows or family memberships have been imported or approved.

### Related Brysbaert 2019 prevalence dataset: useful enrichment, separate rights blocker (2026-12-16)

A related but distinct resource was identified: Brysbaert, Mandera, McCormick and Keuleers (2019), “Word prevalence norms for 62,000 English lemmas” (DOI 10.3758/s13428-018-1077-9). The paper reports prevalence measurements for **61,858 English words**, collected through an online crowdsourcing study with more than 220,000 participants. Prevalence is a learner-relevant measure of how many people know a word and can help prioritize vocabulary difficulty, but it is not a word-family or derivational dataset.

The Ghent University institutional bibliography record is particularly important for rights: it explicitly displays **“No license (in copyright)”** for this 2019 publication. Its institutional download list exposes only the paper PDF, not the underlying prevalence table. Therefore, the 2019 raw prevalence values must not be copied into Boku or redistributed without a separately verified permission/licence. The fact that a third-party CLDF conversion of the data is labelled CC BY 4.0 does not itself establish that the converter had authority to relicense the underlying source data; treat that conversion as a discovery/research lead only until its rights chain is checked.

The 2019 norms must also be kept distinct from the 2016 Brysbaert 61,800-lemma stimulus list and its 18,269 maximal family memberships. Similar authorship and similar scale do not mean the two resources are identical. The 2019 dataset contains prevalence scores and is best viewed as a potential ranking/learner-prioritization enrichment; the 2016 supplement is the broad family-membership benchmark. Neither should be used to manufacture strict derivational edges.

Evidence:
- PubMed record: 61,858 English words and study scale: https://pubmed.ncbi.nlm.nih.gov/29967979/
- Publisher paper and methods describing the 61,858-word stimulus list: https://link.springer.com/content/pdf/10.3758/s13428-018-1077-9.pdf
- Ghent University institutional record explicitly states “No license (in copyright)” and lists only the PDF: https://biblio.ugent.be/publication/8647817
- Third-party CLDF adaptation and its CC BY 4.0 statement (not source-owner clearance): https://norare.clld.org/contributions/Brysbaert-2019-Prevalence

Disposition: valuable potential learner-priority signal, but not cleared for reuse. No prevalence data imported, no word relations approved, and no production change.

### NoRaRe v2.0 row-level prevalence representation verified (2026-12-16)

The current NoRaRe CLDF release was inspected at the repository metadata/schema level, rather than relying only on its web-app landing page. The v2.0 CLDF metadata declares CC BY 4.0 for the **derived NoRaRe CLDF distribution** and records its provenance from concepticon/norare-data v2.0, Concepticon v3.5.0 and Glottolog v5.4. Its metadata describes 205,507 word-form rows and 935,014 norm/rating/relation observations across the complete multi-dataset release.

The v2.0 variable table explicitly includes two entries for Brysbaert-2019-Prevalence:
- ENGLISH_KNOWN_PERCENTAGE: percentage/proportion of words known across 220,000 participants (the variable metadata describes a decimal bounded 0–1);
- ENGLISH_PREVALENCE: normalized prevalence measure, described as the number of people who know the word across 220,000 participants.

This confirms that the NoRaRe release contains both an unnormalized known-percentage field and a normalized prevalence field, and that the dataset has been mapped into a shared language/variable/word schema. The metadata and variable definitions are directly verified from the v2.0 repository files. The full measurement table was not retrieved in this pass, so no row count specific to this source, word coverage, values, or Boku overlap is claimed.

Rights interpretation remains cautious: NoRaRe's v2.0 CLDF package explicitly declares CC BY 4.0, while the Ghent University record for the original 2019 publication says “No license (in copyright).” The CC BY 4.0 declaration applies to the NoRaRe-derived distribution and its curated packaging, but does not by itself conclusively settle whether every third-party source observation was authorized for onward redistribution. Before using the Brysbaert values in Boku, retain both records and obtain a source-specific rights determination or permission. Do not silently flatten the NoRaRe licence into a blanket clearance for all underlying source datasets.

This improves the retrieval picture: if rights are resolved, the NoRaRe v2.0 CLDF release is a versioned and schema-described route to the two prevalence variables, potentially easier to process than the original article supplement. It is not a derivational dataset and should only support learner-priority/familiarity features, never word-family edges.

Evidence:
- NoRaRe v2.0 CLDF metadata file (license, upstream versions and table extents): https://github.com/concepticon/norare-cldf/blob/v2.0/cldf/Wordlist-metadata.json
- NoRaRe v2.0 variable definitions: https://github.com/concepticon/norare-cldf/blob/v2.0/cldf/variables.csv
- NoRaRe v2.0 Zenodo release: https://zenodo.org/records/24714030
- Original Brysbaert 2019 institutional record with no source licence: https://biblio.ugent.be/publication/8647817

Disposition: schema-level availability confirmed, full values not yet inspected, source-specific redistribution rights unresolved. No prevalence values imported or approved.


### NoRaRe source file inspected: mapped subset is only 2,835 words (2026-12-16)

The upstream NoRaRe curation repository was inspected directly, including the dataset's tab-separated table, CSVW metadata and mapping script. This resolves the earlier uncertainty about the actual size and structure of the Brysbaert 2019 representation.

The NoRaRe source folder is `datasets/Brysbaert-2019-Prevalence/`. Its checked-in mapped table contains **2,835 rows and 2,835 unique English strings**, not the full 61,858-word source list. The six columns are:

- `CONCEPTICON_ID` and `CONCEPTICON_GLOSS`: Concepticon mapping;
- `ENGLISH`: mapped English word;
- `ENGLISH_KNOWN_PERCENTAGE`: proportion known, bounded 0–1;
- `ENGLISH_PREVALENCE`: normalized prevalence score;
- `LINE_IN_SOURCE`: row locator in the original workbook.

The checked-in table has no blank English strings and no duplicate English strings under case-insensitive comparison. In this mapped subset, the normalized prevalence values range from approximately -1.9032 to 2.5758. These are descriptive checks on the NoRaRe table only, not a reconstruction or audit of the complete original workbook.

The mapping script identifies the original download endpoint as `https://osf.io/nbu9e/download`, saves it as `English_Word_Prevalences.xlsx`, and then uses the Concepticon mapping process to extract mapped records. This explains why the NoRaRe TSV is a much smaller concept-mapped subset rather than the complete prevalence norm list. The line locator is useful for traceability but is not a substitute for the original workbook and its item-level rights metadata.

Boku implications:
- Do not describe NoRaRe's Brysbaert table as 61,858 rows. Its verified checked-in mapped subset is 2,835 unique English entries.
- Do not assume the 2,835 rows represent all words useful for Boku; Concepticon mapping coverage is a selection filter.
- The two numeric columns could support learner-priority enrichment only if the source rights are resolved. They do not establish derivation, morphology, syllables, definitions, or spelling correctness.
- The NoRaRe table is technically inspectable and traceable at the row level, but its upstream source rights remain unresolved; no values are cleared for production reuse.

Reproducibility pointers:
- NoRaRe source table: https://github.com/concepticon/norare-data/blob/master/datasets/Brysbaert-2019-Prevalence/Brysbaert-2019-Prevalence.tsv
- CSVW schema and column definitions: https://github.com/concepticon/norare-data/blob/master/datasets/Brysbaert-2019-Prevalence/Brysbaert-2019-Prevalence.tsv-metadata.json
- Mapping script and original OSF download endpoint: https://github.com/concepticon/norare-data/blob/master/datasets/Brysbaert-2019-Prevalence/norare.py
- NoRaRe repository describes its dataset-specific mapping/download workflow: https://github.com/concepticon/norare-data

Disposition: row-level subset size, uniqueness, columns, value range and upstream download endpoint verified. The original 61,858-row workbook was not retrieved or audited; source-specific redistribution permission remains unresolved. No values imported into Boku and no production changes.


### Related Brysbaert 2025 GPT familiarity representation inspected (2026-12-16)

The NoRaRe upstream curation repository contains a second, distinct Brysbaert resource: `datasets/Brysbaert-2025-Familiarity/`. Its metadata identifies the source as an OSF workbook titled “Full list GPT4 estimates familiarity and Multilex frequencies.xlsx” and describes the familiarity estimates as **GPT-4o-generated**, not ratings collected from human participants.

The checked-in Concepticon-mapped table contains **3,158 rows and 3,158 unique English strings**. Its fields are:
- `ENGLISH_FAMILIARITY_GPT_SCORE`: dominant GPT familiarity score, integer scale 1–7;
- `ENGLISH_FAMILIARITY_GPT_MEAN`: mean/probability-derived GPT familiarity estimate;
- `ENGLISH_FREQUENCY_MULTILEX`: a separate MultiLex frequency measure;
- Concepticon ID/gloss and source-row locator.

The mapped subset's dominant familiarity scores span 1–7. The mean estimate spans approximately 1.011–7.000, and the MultiLex field spans 0–7.505 in this table. These ranges are simple structural checks on the 3,158 mapped rows, not a validation of the underlying model estimates.

The mapping script points to the OSF file page `https://osf.io/c2yef/files/qazjk` and download endpoint `https://osf.io/download/qazjk/`. The NoRaRe metadata and script establish the file's identity and extraction path, but the original OSF item-level licence and full workbook were not independently inspected in this pass. The general NoRaRe CC BY 4.0 package declaration must not be treated as conclusive source-owner clearance for the underlying OSF workbook without checking that item's terms.

Research context confirms that this is an LLM-derived psycholinguistic feature, not a human survey or objective lexical frequency measure. Related work reports that GPT-generated familiarity estimates can correlate with human familiarity norms and predict lexical decision/naming outcomes, but estimates remain model outputs with possible systematic biases. They should be labelled as AI-estimated familiarity, not presented to learners as an objective measure of word difficulty or as a human consensus score.

Boku disposition:
- Potential future optional ranking/metadata signal only, after OSF rights review and an explicit validation decision.
- Keep GPT familiarity and MultiLex frequency as separate features; do not merge them into a single score.
- Never use either feature to create word-family links, affix boundaries, syllables, definitions or spelling variants.
- Because the NoRaRe table is concept-mapped, its 3,158 rows are not the complete OSF workbook and do not imply full vocabulary coverage.

Evidence:
- NoRaRe dataset metadata: https://github.com/concepticon/norare-data/blob/master/datasets/Brysbaert-2025-Familiarity/Brysbaert-2025-Familiarity.tsv-metadata.json
- NoRaRe mapping script and OSF source endpoint: https://github.com/concepticon/norare-data/blob/master/datasets/Brysbaert-2025-Familiarity/norare.py
- NoRaRe mapped table: https://github.com/concepticon/norare-data/blob/master/datasets/Brysbaert-2025-Familiarity/Brysbaert-2025-Familiarity.tsv
- Related validation paper on AI familiarity estimates: https://pubmed.ncbi.nlm.nih.gov/39733132/
- Later research using GPT familiarity estimates and comparing them with human norms: https://link.springer.com/article/10.3758/s13428-026-03051-8

Disposition: NoRaRe mapped subset inspected (3,158 unique strings); source is GPT-4o familiarity plus separate MultiLex frequency, not human prevalence. OSF item-level licence and full workbook remain unverified. No values imported and no production change.


### New 2026 English expected-utility norms identified for Boku vocabulary prioritisation (2026-12-16)

A newly published and highly relevant resource was identified: Wang, Brysbaert and Günther (2026), “Adding volition to word processing: Expected utility norms for 80,000 English words and multiword expressions,” *Behavior Research Methods*, published 27 May 2026, DOI 10.3758/s13428-026-03051-8.

The paper reports a human best–worst scaling study of **82,880 English entries**, comprising **34,893 individual words** and **47,987 multiword expressions**. A final sample of 5,526 usable adult participants from the USA and UK rated usefulness; each item was evaluated 18 times across the design. The authors provide an overall data file and raw data through OSF project `https://osf.io/4nwgx/`, alongside their analysis code. The paper explicitly describes the expected-utility scores as freely available for research and education. This is a much more directly human-derived usefulness signal than the GPT-4o familiarity estimates audited above.

The measure is not a simple spelling/frequency list. Participants judged how useful it is to know each word or expression, using a best–worst comparison design. The authors report that expected utility predicts word knowledge for both first- and second-language English speakers, and that usefulness varies with familiarity, prevalence, frequency, age of acquisition, semantic centrality and other factors. In their analysis, GPT familiarity was the strongest predictor of utility, while the utility scores also provide a human judgement of perceived usefulness. The paper reports that utility was more informative about whether words are known than about recognition speed.

Important scope limits for Boku:
- The dataset contains nearly 48,000 multiword expressions as well as individual words. Do not load phrases into the single-word WordCard dictionary without a separate expression model and product decision.
- The study population was adult monolingual native English speakers recruited in the USA and UK. Scores should not be treated as universal usefulness rankings for every English learner or region.
- The source authors filtered stimuli using GPT-generated familiarity before collecting human utility ratings; this is not an exhaustive lexicon and may omit unfamiliar/rare items.
- Utility is a prioritisation signal, not a definition, POS label, spelling authority, frequency count, derivation relation, affix boundary, syllable count or objective difficulty score.
- The paper says research and education use is free. That wording does not automatically grant unrestricted commercial redistribution or cover every underlying OSF file. Inspect the OSF project-level and file-level licence/terms before copying scores into a public Boku dataset. Do not infer a licence from open-access article status alone.

This candidate is especially promising for a future “core/useful vocabulary” or learning-priority feature, potentially informing Grammar & Fundamentals and vocabulary topic sequencing after careful POS/word-form mapping. It should be kept as an optional provenance-tagged feature, separate from lexical identity and morphology. No source values have been downloaded or imported in this pass.

Evidence:
- Publisher article, methods, participant/sample details, analysis and data availability: https://link.springer.com/article/10.3758/s13428-026-03051-8
- PubMed bibliographic record: https://pubmed.ncbi.nlm.nih.gov/42204047/
- OSF repository identified by the authors: https://osf.io/4nwgx/

Disposition: strong new candidate for learning-priority enrichment; dataset totals, method, sample and stated research/education-use scope verified from the paper. OSF file inventory and item-level licence still require inspection. No values imported, no relations approved, and no production changes.


### Expected-utility norms: rights boundary and OSF access follow-up (2026-12-16)

A second review of the publisher article confirms that the **article itself** is licensed CC BY 4.0. The rights statement is explicitly attached to the article and its included material; it does not state that the separate OSF data files are covered by that same licence. The article describes the expected-utility scores as freely available for research and education, and identifies an overall file for all 82,880 entries plus raw data and R analysis code. These statements support research/education access, but they do not establish an unrestricted licence for copying and redistributing the data inside a public Boku release, especially if Boku is or may become commercial.

The OSF project and API endpoints could not be inspected through the available public retrieval path during this pass. Consequently, the file inventory, exact filenames/formats, OSF project licence, individual file metadata/licences, checksums, and any file-specific conditions remain unverified. There is also a small source-link inconsistency in the accessible article text: the main data-availability statement links to `https://osf.io/4nwgx/`, while one extracted PDF search result renders a different final character (`4nwqx`). The main publisher HTML link is recorded as 4nwgx; verify the destination with the authors or an accessible OSF record before relying on it.

The dataset remains scientifically promising but should be kept in a **research-only / rights-review** state:
- If the authors' file-level terms permit Boku's intended use, the overall score file may support an optional human-judged usefulness/learning-priority feature for single-word entries.
- Keep the 47,987 multiword expressions separate from the 34,893 individual words. Phrase support requires a separate product/data model.
- Preserve the exact score, scale/version, source citation, population, and limitations. Do not convert usefulness into objective difficulty, frequency, POS, spelling authority, or morphology.
- Do not copy the paper's CC BY 4.0 article licence onto the OSF data by inference.
- If terms remain ambiguous, request written permission from the corresponding author for public redistribution in Boku, including possible commercial use, and retain that permission with the source record.

Related PsychLing-101 repository screening was also completed. Its README describes a community database of trial-level psycholinguistic observations and states that the repository is CC BY-NC-SA 4.0 with an additional restriction against publishing analyses/presentations until the official project paper is released. The repository reports 65 studies, 458,453 participants and 68,230,260 data points. Its contribution rules also require contributors to ensure legal permission for all source materials and stimuli. These restrictions make PsychLing-101 unsuitable as a general-purpose Boku vocabulary-data source at present; it is not a substitute for the expected-utility score file and should not be mined for redistribution pending its own terms and release conditions.

Evidence:
- Publisher article, including the main OSF data link, score description and dataset scope: https://link.springer.com/article/10.3758/s13428-026-03051-8
- Article-specific CC BY 4.0 rights statement: https://link.springer.com/article/10.3758/s13428-026-03051-8
- PsychLing-101 repository README, data scope, contribution conditions and repository licence: https://github.com/Data-X01/PsychLing-101

Disposition: expected-utility data file rights and schema remain unverified; no score values downloaded, imported or approved. PsychLing-101 screened out of the current Boku source path due to non-commercial/share-alike and pre-publication restrictions. No production or live-site changes.


### New 2026 English MWE age-of-acquisition resource: downloadable files and rights audit (2026-12-16)

A second new 2026 psycholinguistic resource was examined: Green, Brysbaert, Wu and Kong, “Age of acquisition for English multi-word expressions (MWEs): Estimates from a large language model fine-tuned by crowdsourced human ratings,” *Behavior Research Methods*, published 30 November 2026, DOI 10.3758/s13428-026-03257-w.

The paper reports **80,586 English multiword expressions**. The released AoA estimates are generated by GPT-4.1-mini fine-tuned on newly collected crowdsourced ratings: 96 US-based native English participants supplied 47,163 ratings covering approximately 3,999 MWEs; after reliability screening, 3,667 BLUP-adjusted means were used for fine-tuning and validation. The standard GPT-4.1-mini output correlated with held-out human estimates at r = .67; the model fine-tuned on 3,000 items reached r = .85. The final model was trained on all reliable crowdsourced estimates and used to predict the full MWE list. These 80,586 released values are therefore **model-predicted AoA estimates grounded in a smaller human-rated sample**, not 80,586 direct human means.

The official project dashboard is https://cgg-projects.github.io/MWEs/. Its page exposes two downloadable Excel files:
- sheet1.xlsx: full GPT-predicted MWE AoA norms (GitHub object SHA e4fa109c11de5c348b20464a9f276c018493aa6e, 7,032,526 bytes).
- sheet2.xlsx: crowdsourced MWE AoA norms (GitHub object SHA 82b59d7ba4a07fe5fac3cb3c05087f653ed92fde, 502,772 bytes).

The dashboard's JavaScript confirms that each workbook's first worksheet is loaded into a searchable table. The dashboard documents these additional fields/sources: Utility_Value (Wang et al. 2026), GPT_Fam_probs (Brysbaert et al. 2025), Mean_Concr_Muraki_et_al (Muraki et al. 2023), Valence_GPT_probs and Arousal_GPT_probs (Martínez et al. 2025), COCA_Zipf (Davies/COCA), Grade Level_LWV_Dale_ORourke (Dale & O'Rourke 1981), and AoAtestbased_B_and_B (Brysbaert & Biemiller 2017). The dashboard says both sheets can be searched/sorted and that the data can be loaded locally using its provided Python/R snippets. Actual workbook bytes and column-level row contents were not independently downloaded or inspected in this pass; the GitHub object identifiers and file sizes are metadata-level verification only.

Rights are promising but not fully resolved. The paper says the norms are “freely available and under creative commons for reuse and adaptation,” but it does not name the Creative Commons version in the accessible article text. The publisher's CC BY 4.0 statement at the end of the paper applies to the article; it must not automatically be assigned to the separate dataset files. The dashboard's GitHub repository metadata declares no recognised licence and its root listing contains no LICENSE file. Therefore the dataset's exact licence, attribution wording, and rights for the additional third-party variables bundled in the spreadsheets remain to be confirmed from OSF or the authors. In particular, the presence of utility, familiarity, concreteness, valence, arousal and corpus-derived frequency columns does not itself establish that all upstream datasets have identical reuse permissions.

Research and product disposition:
- High-priority candidate for a future **separate MWE/expression layer**, not the single-word WordCard lexicon.
- Keep the GPT-predicted AoA field separate from the direct crowdsourced AoA sheet. Preserve model/version, human-training sample size, validation result, population and source metadata.
- Do not present predicted AoA as a directly human-rated value or as a universal learner age/grade.
- The sample is US-based and the authors explicitly note possible differences across dialects and global English varieties.
- The source paper notes that its subtype analysis is limited and not exhaustive of idioms, fixed expressions, particle verbs and other constructions.
- Do not ingest the combined auxiliary fields until their source-specific licences and attribution obligations are checked individually.
- Before any public Boku reuse, verify the OSF file-level licence and the exact terms for the dashboard workbooks, or request written permission covering redistribution and any commercial use.

Evidence:
- Publisher paper, methods, validation, limitations and reuse statement: https://link.springer.com/article/10.3758/s13428-026-03257-w
- Official data dashboard and download descriptions: https://cgg-projects.github.io/MWEs/
- Dashboard source code and workbook loading behaviour: https://github.com/CGG-PROJECTS/MWEs/blob/main/app.js
- Workbook 1 metadata: https://github.com/CGG-PROJECTS/MWEs/blob/main/sheet1.xlsx
- Workbook 2 metadata: https://github.com/CGG-PROJECTS/MWEs/blob/main/sheet2.xlsx
- OSF project linked by the paper/dashboard: https://tinyurl.com/3e828fj8

Disposition: dataset existence, scale, method, human validation sample, dashboard and two workbook objects verified. Workbook rows/columns and exact dataset licence remain unverified. No workbook data imported or approved. No production or live-site changes.


### 2025 English single-word print age-of-acquisition norms: high-priority Boku enrichment candidate (2026-12-16)

A substantial single-word companion resource was identified: Green, Kong, Brysbaert and Keogh (2025), “Crowdsourced and AI-generated age-of-acquisition (AoA) norms for vocabulary in print: Extending the Kuperman et al. (2012) norms,” *Behavior Research Methods*, DOI 10.3758/s13428-025-02843-8.

The paper reports three distinct data components that must not be collapsed:
1. **Direct human print AoA:** 11,074 early-acquired Kuperman lemmas, with separate reading and writing age estimates. The study collected 790,024 estimates (388,568 reading and 401,860 writing) from 1,351 unique workers; the average number of valid unique ratings per word was 35.61. The study focused on words with receptive AoA below age 10, so it is not a complete adult/advanced vocabulary list.
2. **Zero-shot GPT-4o estimates:** estimates generated for the Study 1 word set, used to compare AI predictions with the new human print norms. The authors report correlations around .65–.75 with human/Kuperman norms, but individual-word differences can be several years.
3. **Extended AI estimates:** the English Crowdsourcing Project contains approximately 62,000 words; the authors release AI estimates for **25,079 words known by at least 95% of ECP participants**. They also add reading/writing estimates for 28,054 Kuperman words. The fine-tuned model was trained on 2,000 Kuperman estimates. The three estimate types (receptive understanding, reading, writing) and the distinction between zero-shot GPT-4o and fine-tuned GPT-4.1 outputs must remain explicit.

The paper describes multiple versions of the human data: raw records; a cleaned version removing values at age 3 and below; and an analysis version replacing per-word outliers defined as 2.5 standard deviations from the mean. Boku should not choose a processed version without documenting its cleaning rule and retaining the raw-source identity. The authors specifically warn that AI-generated estimates can differ by several years for individual words and are **not suitable for high-stakes educational testing or clinical decisions**. Their suggested educational use is teacher guidance when selecting vocabulary, not assessment of a child's age-appropriate knowledge.

The article says all resources are available through OSF and can be used freely for research and education. A third-party source register (Braincove) identifies the Green et al. 2025 AI AoA source as CC BY 4.0 and points to OSF item ch48r; this is a useful corroborating rights lead, but it is not the source owner's own file-level licence record. The publisher's CC BY 4.0 statement applies to the article and is not, by itself, the data licence. The OSF project and file-level metadata still need direct inspection before production redistribution. The study also relies on Kuperman norms and English Crowdsourcing Project source material; the provenance and terms of each component should be preserved rather than assuming all inputs have identical terms.

Boku relevance:
- This is the strongest candidate found in this pass for a **single-word learning-priority / acquisition metadata layer**, because it distinguishes receptive understanding from reading and correct spelling.
- The human reading and writing estimates could be especially useful for spelling-practice sequencing, but only for the 11,074 covered early-acquired words and with their adult retrospective-estimate caveats.
- The 25,079 ECP extension is AI-estimated and filtered to high-prevalence words; it may broaden coverage but must be marked as predicted, not human-observed.
- AoA is not objective spelling difficulty, a curriculum grade, a definition, POS, frequency, or morphology. It must never create word-family or syllable data.
- Keep receptive, reading, and writing values in separate fields. Do not average them into a single “difficulty” score.

Evidence:
- Publisher paper and study design, sample, methods, warnings and OSF availability: https://link.springer.com/article/10.3758/s13428-025-02843-8
- PubMed bibliographic record: https://pubmed.ncbi.nlm.nih.gov/41053302/
- OSF project linked by the paper: https://tinyurl.com/3ck778nr
- Third-party Item Response Warehouse record for the human reading/writing table (871,712 response records, 11,074 respondents): https://itemresponsewarehouse.org/tables/green_2025_aoa/
- Third-party source register reporting CC BY 4.0 and OSF item ch48r (rights lead only, not source-owner clearance): https://www.braincove.io/data-sources/

Disposition: high-priority candidate for a single-word acquisition/learning-priority enrichment layer. Study scope, direct-human sample, AI extension sizes, and methodological cautions verified from the paper. OSF file inventory and exact data-file licence still require direct confirmation. No source data imported or approved; no production or live-site changes.


### Green et al. 2025 AoA: source-node licence and raw-data reconciliation (2026-12-16)

A further provenance check found a stronger source-level rights record for the direct human print ratings. The Item Response Warehouse (IRW) table page for green_2025_aoa explicitly records **CC BY 4.0** and identifies the original source data as OSF node https://osf.io/ch48r/. Its publicly available conversion script states that the OSF node is CC BY 4.0 and identifies the exact raw file as Crowdsourced Data/Complete Raw Data.csv. This is materially stronger than relying on the article's “free for research and education” wording or on the publisher's separate article licence. For the human-response table, CC BY 4.0 is therefore a credible, source-linked reuse basis, subject to preserving attribution and verifying the source node's live licence record before release. It does not automatically license the separate AI-generated estimate files or every upstream Kuperman/ECP component.

The IRW script also resolves important count differences:
- The source raw file has **3,938 HIT rows from 1,405 workers**, while the paper's analyzed Study 1 reports **3,826 participant submissions from 1,351 unique workers**.
- The script reconstructs 11,074 distinct word stimuli with two response types (reading and writing), long-formatted as word × measure × rater observations.
- The IRW table page reports 871,712 retained response rows and 11,074 “respondents”. In this table's special stimulus-norms shape, id is the **word**, not a human respondent; the actual human worker identifier is in rater. Therefore, 11,074 is the word count, not the number of human participants. The table page's summary label should not be repeated as a participant count.
- The IRW script's raw conversion comments identify 873,918 potential ratings in the source export, with repeated words across HITs separated by trial_hit. The paper reports 790,024 valid estimates after the authors' cleaning. These are different processing stages and must not be treated as contradictory counts without comparing cleaning rules and row-level inclusion.
- The IRW notes document a source-form issue: the spelling “Not Applicable” checkbox shared a name with its slider and was not exported separately; for word slot 30 the reading NA box is missing. The IRW keeps unknown responses as missing and carries a dontknow indicator. This is relevant if Boku ever uses the raw response data to recompute means.

The IRW table's CC BY 4.0 licence and source pointer make it a credible alternative route for the **raw human reading/writing responses**, but Boku should still prefer the authors' official aggregate spreadsheet for the final word-level estimates if its exact file-level terms are verified. If recomputing values from raw responses, use the authors' published cleaning/analysis procedure, preserve the NA handling, and do not mistake the IRW long-formatted response table for the final norms spreadsheet.

Evidence:
- IRW table page with CC BY 4.0, source OSF node, row structure and codebook: https://itemresponsewarehouse.org/tables/green_2025_aoa/
- IRW transformation script with exact source file, raw HIT/worker counts, CC BY 4.0 node statement and response handling: https://github.com/ben-domingue/irw/blob/main/data/green_2025_aoa.py
- IRW data standard and source-licence policy: https://itemresponsewarehouse.org/standard.html
- Original publisher article and its analyzed sample/cleaning details: https://link.springer.com/article/10.3758/s13428-025-02843-8

Disposition: source-linked CC BY 4.0 evidence established for the IRW-hosted raw human-response table; exact OSF node licence should be checked again before production. AI-generated norms and other supplementary files remain separate rights questions. Raw counts and IRW respondent-label ambiguity documented. No data imported or approved, no production or live-site changes.


### Linguabase v1.1 (November 2026): high-value CC0 lexical and relation source audit (2026-12-16)

Linguabase is a major new candidate from IDEA.org. The v1.1 release is mirrored on Hugging Face, Zenodo and Kaggle and declares CC0 1.0 Universal. The publisher states that the data are dedicated to the public domain, with commercial use permitted. The release describes 13 linked tables, 22 core/full subsets, 29,212,759 rows and approximately 5.9 GB. The vocabulary tables contain approximately 2 million ranked entries, including multiword expressions, with a curated ~400,000-word core. The dataset exposes word-family relations, senses, sense-level associations, general associations, antonyms, definitions, clues, categories and topics.

**Important direct relevance to Boku:**
- The vocabulary table has fields word, familiarity_score, familiarity_rank, in_core, core_rank, is_mwe, n_chars and n_words. The score is a 0–1 familiarity estimate/ranking signal, not corpus frequency, learner proficiency, spelling difficulty or a CEFR level.
- The word-family table has word and a list of relatives; the dataset guide describes these as morphological and etymological kin. It reports 1,458,814 rows in full and 358,708 in core. It is a candidate-relation list, not a typed edge list: the documented schema does not expose relation type, POS, derivation/inflection distinction, source evidence per edge or confidence per edge.
- The release says v1.1 removed 288,000 false cognates from word families. Its build notes describe LLM generation/validation, human curation, reference-source integration and ongoing false-cognate review. This is meaningful quality work, but the source's own methodology also acknowledges that LLMs can wrongly confirm false relations and that false cognate auditing is ongoing.
- The word-family data combine morphological and etymological kin. Boku must not display every relatives item as a strict derivational family link without further evidence. In particular, runway may be grouped with run in the source's illustrative family example; such cases need manual/lexicographic adjudication rather than assuming every item is transparently derived from the headword.
- The vocabulary includes capitalization variants, proper nouns, sensitive vocabulary and MWEs. The source explicitly warns audience-facing users to apply content filters. It also acknowledges that the long tail contains OCR artifacts, sentence fragments, gibberish and obscure proper nouns. Core membership is curated, not merely a familiarity-rank cutoff.
- The core word-family table is described as additionally cleaned compared with full, including false-etymological-cognate and string-similarity filtering. This makes core the safer first evaluation slice, but not a substitute for Boku's own POS/sense/source review.

**Recommended evaluation plan (not yet performed):**
1. Retrieve the versioned v1.1 archive and record DOI/version, file hashes, schema and row counts before processing.
2. Start with vocabulary.core and word_families.core; retain is_mwe=false for single-word WordCards and hold all multiword expressions separately.
3. Normalize lookup keys conservatively while preserving source spelling and capitalization variants. Do not merge homographs or capitalization variants without POS/sense evidence.
4. Compare candidate headwords and relatives against Boku's vocabulary and existing word-families.json. Produce separate counts for exact coverage, new candidate words, duplicates, MWE contamination, proper nouns/sensitive content and relation conflicts.
5. Do not auto-approve source relatives. For every candidate edge, seek corroboration from MorphyNet, Wiktionary etymology/inflection evidence, OEWN/WordNet or another licensed lexical source; classify as derivational, inflectional, compound, etymological-only, semantic-only or rejected.
6. Preserve Linguabase as one source claim with its CC0 notice and version metadata. The CC0 status permits reuse of its release, but does not magically relicense Boku's own data or other upstream sources if copied separately.
7. Evaluate definitions, associations, antonyms and clues as independent feature candidates. Do not use associations as synonyms or family edges; do not treat a general antonym as a universal binary opposite without its axis/sense.

**Current disposition:** highest-priority broad lexical/semantic candidate discovered in this audit because of its CC0 terms and broad table coverage. It is not yet approved as a Boku word-family authority. Dataset archive bytes, individual row content, checksums and comparison against Boku have not yet been inspected in this pass. No data imported, no family edges approved and no production/live-site changes.

Evidence:
- Dataset card, release version, schemas, size, tables and CC0 declaration: https://huggingface.co/datasets/linguabase/linguabase
- Official data-table guide and word-family schema/count: https://www.linguabase.org/sample-data.html
- Official downloads, row counts, CC0 statement and DOI: https://www.linguabase.org/download.html
- Official build methodology, reference sources, LLM validation and false-cognate removal: https://www.linguabase.org/how-it-was-built.html
- IDEA.org description of public-domain release and methodology: https://www.idea.org/linguabase/
- Versioned Zenodo record: https://doi.org/10.5281/zenodo.20788427


### Linguabase version/DOI reconciliation warning (2026-12-16)

A cross-check found inconsistent publication identifiers and live mirror statistics:
- The official Linguabase download page and current Hugging Face dataset card cite Zenodo DOI **10.5281/zenodo.20788427**, and describe 29,212,759 rows / 5.9 GB.
- IDEA.org's separate Reports & Publications page cites DOI **10.5281/zenodo.20788428** for the Linguabase public dataset.
- A Hugging Face mirror/search snapshot associated with the latter DOI reports 29,772,826 rows / 6.22 GB, while another current dataset-card snapshot reports 29,212,759 rows / 5.9 GB.
- The dataset card labels the current release v1.1 (November 2026), but the Zenodo DOI described as “always resolves to the latest version” may not freeze a reproducible artifact.

This must be resolved before any actual integration. Treat the live Hugging Face main branch as mutable and do not download an unspecified “latest” snapshot for a reproducible Boku import. Ask IDEA.org which DOI is the canonical dataset record, which archive/version corresponds to each DOI, and whether the row-count difference reflects a later revision, changed subsets, or a mirror snapshot. For any evaluation, pin a Hugging Face commit hash or Zenodo version-specific record, capture every file's checksum, schema and row count, and record the download date. The discrepancy does not undermine the stated CC0 declaration, but it prevents an unambiguous version citation at this stage.

Evidence:
- Official downloads page, DOI 20788427 and 29,212,759 rows: https://www.linguabase.org/download.html
- IDEA.org reports page, DOI 20788428: https://www.idea.org/reports/
- Hugging Face dataset card, DOI 20788427 and 29,212,759 rows: https://huggingface.co/datasets/linguabase/linguabase
- Hugging Face mirror snapshot reporting DOI 20788428 and 29,772,826 rows: https://rapidjerry.cc.cd/datasets/linguabase/linguabase?duplicate=true

Disposition: do not cite an unqualified DOI/version or import a mutable latest snapshot. Canonical archive/version identity is an open blocker for reproducible integration. No dataset files downloaded or imported.

## Boku baseline lexical/family inventory snapshot (2026-12-16)

A direct read-only inventory of the active research branch's existing production-shaped lexical files establishes the baseline for any future dataset comparison. The files were read from `research/dataset-integration-2026-12-12`; no content was changed.

- `vocabulary.json`: 10,927 rows and 10,927 unique case-folded word keys.
- `word-families.json`: 40 family groups, 254 member occurrences, 254 unique case-folded family-member strings, and 40 unique case-folded group bases.
- 188 of the 254 family members also occur in the vocabulary; 66 do not.
- 3 family bases are absent from the vocabulary list.
- No repeated member within a group and no member shared across groups was found in this snapshot.

These are structural counts only. They do not validate the linguistic correctness, POS, derivational status, or licensing of any family edge. The current family file is small relative to the vocabulary inventory, so a dataset comparison should measure both (a) new lexical coverage and (b) independently supportable relation coverage, without treating every external relative as a WordCard-eligible word or a derivational relation. This is a Boku baseline, not a claim that Linguabase has been row-level reconciled: its pinned core tables have not yet been downloaded and compared.

## BAWF V2 release and schema follow-up (2026-12-16)

A further inspection found a V2 BAWF site alongside the V1 site. V2 exposes a fuller column guide and retains downloadable curated-family, full-family, and compound datasets. The V1 page reports 50,326 rows in its curated table; the peer-reviewed paper reports approximately 50,237 curated wordforms/family entries in its study description, so the live export and paper counts should be treated as version/snapshot-specific rather than assumed identical.

The paper describes the full resource as approximately 319,999 non-compound wordforms plus 57,945 compounds, 163,781 basewords, 157,739 roots, 1,437 Greek-Latin roots, 1,016 prefixes, and 1,125 suffixes. Its main database has 64+ variables, including surface wordform, Zipf frequency, FLemma, GPT-coded parts, baseword, root, Greek-Latin root, prefix/suffix fields, morpheme counts, reading AoA, grade-level and GPT-familiarity measures. These fields make BAWF especially valuable as a candidate coverage and prioritization source, not just a family list.

Important limitations for Boku remain:

- The authors state that the morphology was generated using a fine-tuned GPT model trained on MorphoLex, with no exhaustive post-hoc human correction; they explicitly expect incorrect, incomplete, and suboptimal parses. The paper reports agreement with MorphoLex but that comparison is not independent corroboration because MorphoLex is part of the model-training basis.
- The project pages and paper say “Creative Commons” but do not identify a specific licence version or provide an unambiguous per-file rights statement in the inspected material. Do not infer CC BY 4.0, CC0, or unrestricted commercial reuse from the generic wording.
- The resource incorporates Wiktionary-derived entries filtered against BNC 2014 and COCA. The project needs exact file-level terms and provenance details for the released derived tables, including how source corpus/database terms apply to the processed exports.
- BAWF's “Baseword” and “Root” fields should not be collapsed into one relation type. Greek/Latin etymological roots are also distinct from synchronically productive affixes and learner-facing derivational families. Compound records should remain a separate class; inflectional wordforms must not be mistaken for derivational family expansion.
- Its frequency, familiarity, reading-AoA and grade-level fields have distinct meanings and source histories; retain source-specific metadata and do not relabel GPT estimates as human ratings.

Disposition: elevate BAWF to a high-priority external evaluation candidate, particularly the curated familiar-family list and the full wordform/compound tables. Keep it research-only until the exact OSF files/version, explicit licence, source lineage, and file hashes are captured. If rights are cleared, evaluate a small stratified sample against Boku vocabulary, MorphyNet, and independently sourced dictionary/etymology evidence before considering any relation. No BAWF records were downloaded, imported, approved, or published in this step.

Evidence checked 2026-12-16:
- BAWF V1 live database and curated table: https://cgg-projects.github.io/BAWF_V1/
- BAWF V2 live database and column definitions: https://cgg-projects.github.io/BAWF_V2/
- Green, Hiebert & Coxhead (2026), methods, scope, limitations and data availability: https://pmc.ncbi.nlm.nih.gov/articles/PMC13724558/
- OSF project link cited by the paper: https://osf.io/53ya4sks/


## BAWF licence and release pin correction (2026-12-16)

The exact BAWF repository has now been located and its own README inspected. This corrects the earlier statements that the specific licence was unidentified.

**Licence declaration:** the upstream repository README explicitly states: “This work is licensed under a Creative Commons Attribution 4.0 International License.” This is a source-owner-published CC BY 4.0 declaration, not merely the generic “Creative Commons” wording on the website. The GitHub repository metadata still reports no SPDX licence object and has no separate LICENSE file in its root listing; for attribution and audit purposes, retain the README itself as the evidence of the declared terms. The public V1 repository is `CGG-PROJECTS/BAWF_V1`.

**Version pin:** repository commit `be24901b2083e7662bef5a1e53588f5d5a12e24f` (2026-10-26, “Update README.md”) is the inspected release snapshot. At that revision, the downloadable files listed by the repository include:

| File | Compressed bytes | Git blob SHA |
|---|---:|---|
| `BAWF_FINAL.csv.gz` (full word-family database) | 15,156,179 | `6e7e14916a908f6a338166a5bc257309b6acddd4` |
| `BAWF__freq_and_familair_families.csv.gz` (curated familiar-family list) | 3,024,345 | `90524e1e15b90e109c7660db300d0878fbb0a678` |
| `BAWF_Compound_Words_FINAL__Main_Compound.csv.gz` | 1,798,814 | `54d14fb7739c339b4bc8903b6f9dfd73603295d1` |
| `BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz` | 3,155,882 | `239858affbf116e1519fa0be0d61ad70d20ca70b` |
| `BAWF_alt_basewords_Wiktionary_etymology.csv` | 11,569,757 | `a7b41255e84b84892461ca24f32c7c9d01ab0710` |

These are Git blob object identifiers, not SHA-256 checksums. The archive bytes have not yet been downloaded or hashed locally, and no row-level comparison with Boku has been run. The V1 repository has no GitHub release/tag identified in this check; use the full commit SHA above rather than a mutable branch name for reproducible retrieval.

**V2 correction:** the public `CGG-PROJECTS/BAWF_V2` GitHub Pages URL currently redirects to the V1 site. Its GitHub repository is a redirect-only stub. Therefore, do not describe V2 as a separately verified dataset release or assign V2-specific schemas/counts to a distinct export. The V1 live page currently reports 50,326 curated rows, while the paper reports 50,237 wordforms in its curated subset; preserve this discrepancy as a live-export versus paper-snapshot difference until the actual file is inspected.

**Rights and upstream dependency caveats:** CC BY 4.0 is the BAWF repository's declared licence and materially improves its reuse status. It does not erase third-party rights or settle the legal treatment of every upstream contribution. In particular, the BAWF paper describes a GPT-4.1 fine-tuning set based on MorphoLex, whose repository declares CC BY-NC-SA 4.0. Whether and how that training dependency affects particular BAWF outputs is a qualified rights-review question; do not assume either that every output is automatically restricted or that the BAWF README alone resolves all upstream rights. Preserve BAWF attribution and its CC BY 4.0 notice if any permitted material is used.

**Updated disposition:** BAWF is now cleared at the level of an explicit source-owner CC BY 4.0 declaration for the repository work, subject to the upstream-component review above. It can advance from “licence unknown” to a **pinned research/evaluation input**. It is not approved as an automatic source of Boku family links or as a production import. Next technical step is to download the pinned compressed files, compute SHA-256 checksums, inspect schemas and row counts, compare curated single-word entries against Boku's 10,927-word baseline, and perform a stratified linguistic review against independent sources. Keep compounds, basewords, roots, Greek/Latin etymological roots, and predicted affixes as separate feature classes.

Evidence:
- Upstream repository and README at the pinned revision: https://github.com/CGG-PROJECTS/BAWF_V1/tree/be24901b2083e7662bef5a1e53588f5d5a12e24f
- Pinned full database file: https://github.com/CGG-PROJECTS/BAWF_V1/blob/be24901b2083e7662bef5a1e53588f5d5a12e24f/BAWF_FINAL.csv.gz
- Pinned curated-family file: https://github.com/CGG-PROJECTS/BAWF_V1/blob/be24901b2083e7662bef5a1e53588f5d5a12e24f/BAWF__freq_and_familair_families.csv.gz
- V2 redirect repository: https://github.com/CGG-PROJECTS/BAWF_V2
- Research paper and upstream methodology caveats: https://pmc.ncbi.nlm.nih.gov/articles/PMC13724558/

No BAWF data bytes have been added to Boku. No family edges have been approved, no production files changed, and no changes were made to `main` or the live site.


## Dataset audit continuation: BAWF decoder and Linguabase release identity (2026-12-16)

### BAWF pinned metadata-only audit implementation

The pinned BAWF audit now verifies the downloaded compressed-file byte length and Git blob object ID before decompression.
Scope note: the principal word-family comparison covers `BAWF_FINAL.csv.gz` and the curated familiar-family CSV. The other three assets are now covered by a separate schema-only audit described below. Its CSV decoder tries strict UTF-8 with BOM handling, then strict Windows-1252, then Windows-1252 with Python's lossless `surrogateescape` fallback for undefined code points. The final fallback preserves undecodable source bytes rather than replacing or dropping them. The audit emits only aggregate counts, headers, encoding labels, and checksums; it does not export raw source rows.

Three decoder tests now cover UTF-8 BOM handling, Windows-1252 punctuation, and undefined Windows-1252 byte preservation. The dataset integration control suite passed on commit `bb043fb3783a4d2883b6a6380a4dedcb9dd532ce` (run 49742820590). The pinned BAWF metadata-only audit is queued as run 49742820605. An earlier audit run failed at BAWF decoding after the private-dataset inspection and Boku coverage comparison had both succeeded (run 49741599826). Do not mark BAWF comparison complete until the latest audit run passes and its aggregate report is inspected.

### Linguabase DOI and release-size discrepancy: independent public-source confirmation

The official Linguabase download page and the current official Hugging Face dataset card both identify DOI `10.5281/zenodo.20788427`, v1.1 (November 2026), 29,212,759 rows, and 5.9 GB. The official IDEA.org reports page separately lists DOI `10.5281/zenodo.20788428` for the Linguabase release. The Hugging Face history pins the v1.1 upload to commit `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e` (2026-11-29). A third-party mirror indexed by search exposes the alternate DOI and a different total (29,772,826 rows / 6.22 GB), but it is not authoritative evidence of the official release.

Current disposition remains unchanged: use the publisher's current Hugging Face commit and official download page as the v1.1 identity references, but do not resolve the alternate DOI by guesswork. Before calling the private mirror reproducible, compare its full file inventory, sizes and checksums against the pinned v1.1 revision and the corresponding Zenodo record; the existing audit says 40 of 60 compared files are neither byte-identical to v1.0 nor v1.1. Keep those files classified as modified/mixed until source-specific lineage is established. CC0 is the publisher's declaration, not a blanket clearance of third-party inputs named in the provenance history.

Evidence:
- Official Hugging Face dataset card and v1.1 commit history: https://huggingface.co/datasets/linguabase/linguabase
- Pinned v1.1 commit: https://huggingface.co/datasets/linguabase/linguabase/commit/5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e
- Official download page: https://www.linguabase.org/download.html
- IDEA.org reports page: https://www.idea.org/reports/
- DOI 20788427: https://doi.org/10.5281/zenodo.20788427
- DOI 20788428: https://doi.org/10.5281/zenodo.20788428

No licence status was upgraded, no data was approved or imported, and no production or `main` changes were made.


### BAWF remaining-assets schema audit added (2026-12-16)

A separate aggregate-only audit now covers the three assets previously outside the principal family comparison:
- `BAWF_Compound_Words_FINAL__Main_Compound.csv.gz`
- `BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz`
- `BAWF_alt_basewords_Wiktionary_etymology.csv`

All three are pinned to upstream commit `be24901b2083e7662bef5a1e53588f5d5a12e24f`; their expected byte lengths and Git blob SHA-1 identities were read from that commit's Git tree. The new script verifies both before parsing. It reports headers, row counts, blank-row counts, nonempty-cell counts per column, encoding, byte sizes, and SHA-256. It does not export source rows, infer semantic relationships, or approve records.

Added unit tests for compressed and uncompressed CSV handling and connected the audit and tests to `.github/workflows/dataset-inventory.yml`. The schema audit has been added to the research branch, but it is not considered complete until the dataset workflow passes and its aggregate artifact is inspected. The principal BAWF audit passed in run 49742820605; the remaining-assets schema audit is running as run 49743968801.

No data approvals or imports were made. No changes were made to `main` or the live website.


### Principal BAWF audit results

The successful aggregate report from run 49742820605 is stored as the GitHub Actions artifact `boku-dataset-integration-audit` (30-day retention). It confirms both principal files against pinned upstream commit `be24901b2083e7662bef5a1e53588f5d5a12e24f`:
- Curated familiar-family export: 50,326 rows; 50,280 unique nonblank wordforms; 9,542 wordforms overlap Boku's 10,927-word vocabulary (87.32%); 40,738 are outside that vocabulary.
- Full word-family export: 319,999 rows; 319,936 unique nonblank wordforms; 10,456 overlap Boku (95.69%); 309,480 are outside Boku's vocabulary.
- The decoder reports `cp1252-surrogateescape` for both files, preserving undefined source bytes. Pinned Git blob SHA-1 and byte-length checks passed.
- Both exports include AI-assisted word-part/root/affix fields and baseword assignments. These aggregate counts do not validate those analyses. No candidate was approved, and the raw source rows were not exported.

The Boku-wide coverage report also reconfirms that Linguabase's family vocabulary and full vocabulary sets contain all 10,927 Boku vocabulary words, while the cleaned core vocabulary set covers 10,829 (99.10%). This is lexical coverage only, not evidence that every word-family edge is morphologically valid. MorphyNet and UniMorph English derivation sets are effectively the same relation inventory: 222,638 shared directed pairs, one additional MorphyNet pair, and no UniMorph-only pairs. They must be treated as non-independent sources and their counts must not be added together.


### BAWF schema interpretation gate

The verified headers of both principal BAWF files include `Word`, `FLemma`, `Baseword`, `GPT_Coded_Word_Parts`, `GPT_Root`, Greek/Latin root fields, and GPT-estimated prefix/suffix fields. They do not expose explicit part-of-speech, word-sense, or typed relation fields in the audited schema. The upstream README describes `Baseword` as LLM-suggested and root/affix analyses as GPT-assisted. Therefore:
- Treat BAWF family/baseword membership as a candidate grouping, not a typed derivational relation.
- Do not use it as the sole evidence for same-POS or same-sense family links.
- Keep compound-word assets separate from morphological derivation.
- Treat roots and affix columns as hypotheses requiring independent morphological verification, not as authoritative labels.
- The high wordform overlap and large out-of-vocabulary totals indicate useful coverage, not correctness or permission to import.


### Additional syllabification-source discovery (research-only; 2026-12-16)

A targeted search for explicit English syllable data found one promising supplemental candidate and two weaker comparison sources. None has been imported.

**Lira Phonics (promising supplemental candidate).** The publisher's Hugging Face card declares CC BY 4.0 for annotations and identifies CMU Pronouncing Dictionary 0.7b (BSD 2-clause) as the pronunciation source. The repository's current initial-release commit is pinned at `0e89a5cabe76d9bb63770f283bd90c4d3f2b79e3` (2026-11-03), with three Parquet datasets: `words`, `letter_sound_pairs`, and `rules`. It reports 36,002 pronunciation rows for 34,809 words, with multiple pronunciation variants for 1,166 words. Its schema includes pronunciation, syllable count, stress, syllable types, syllable division patterns, grapheme-to-phoneme alignment, and letter-sound rows with syllable indices. The source card states that only 36,002 of 68,669 post-pruning candidates aligned completely (52.4%); syllable division is heuristic, pronunciation is General American, and 570 words have at least one `unknown` syllable type. Its `word_family` field means a phonological rime family (e.g. `-ack`), not a morphological family. Prefix/suffix fields are also heuristic and must not become Boku derivation edges. This may help with phonics and syllable-type reference, but it is too limited and explicitly heuristic to be treated as a universal authoritative syllabification dictionary.

Evidence:
- Dataset card, schema, build method, limitations and licence: https://huggingface.co/datasets/tysonchernen/lira-phonics
- CMUdict's own BSD-style licence: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- CMUdict README's accuracy caveat: https://github.com/cmusphinx/cmudict/blob/master/README

**Moby Hyphenation List (public-domain comparison source, not a syllable authority).** Project Gutenberg's Moby Hyphenation List states that the database was placed in the public domain by Grady Ward in January 2001. The downloadable `mhyph.txt` file is 2.5 MB and uses ASCII 165 as its hyphenation marker; the documentation explicitly says some words that ought not be hyphenated are included for completeness. These are typesetting/hyphenation breakpoints, not guaranteed linguistic syllable boundaries. It could be used as a broad comparison signal after normalization and exception handling, but not imported as unquestioned syllabification truth.

Evidence:
- Project Gutenberg record and public-domain statement: https://www.gutenberg.org/ebooks/3204
- Original Moby Hyphenation List text and format notes: https://www.gutenberg.org/cache/epub/3204/pg3204.html
- Original downloadable data file: https://www.gutenberg.org/files/3204/files/mhyph.txt

**25,000 syllabified-word mirror (do not rely on its Unlicense alone).** Its repository says it combines the Moby hyphenation list with a common-word list derived from Peter Norvig's Google Web Trillion Word Corpus data. The repository declares Unlicense, but that repository-level notice does not itself clear all upstream inputs; Norvig explicitly says the frequency data is derived from the Google Web Trillion Word Corpus distributed by the Linguistic Data Consortium. Its 25,000-word size is also smaller than the underlying Moby source. Keep it out of the import path until upstream data rights and the exact syllable-versus-hyphenation treatment are established.

Evidence:
- Repository README and Unlicense: https://github.com/gautesolheim/25000-syllabified-words-list
- Norvig's source description: https://www.norvig.com/ngrams/

**RhymeNet (manual comparison only).** Its README reports 134,303 phonetic divisions from CMUdict and 91,057 written divisions from Webster's Unabridged Dictionary, but the author explicitly says phonetic divisions reflect their own listening/rhythmic preference and may differ from conventional written syllabification. The repository page exposes no clear dataset licence. Do not import without a direct licence clarification and a sample accuracy review.

Evidence: https://github.com/stevenwinnick/RhymeNet

**Current decision:** keep the existing authentic-syllable requirement separate from morphology and visual word-chunking. If the Lira Phonics dataset is considered for integration, compare the pinned revision's words against Boku's 10,927-word vocabulary, inspect the 570 unknown-type cases and variant handling, determine whether `letter_sound_pairs` can reconstruct written syllable boundaries without duplicated or missing graphemes, and manually review a stratified sample of syllable boundaries. No source approval or import is implied by this discovery.


### Lira Phonics candidate audit: first pinned coverage result

The research-only audit completed successfully in workflow run 49744676472, using pinned revision `0e89a5cabe76d9bb63770f283bd90c4d3f2b79e3`. It verified and SHA-256 recorded all three Parquet files (words, letter-sound pairs, rules), without exporting raw rows.

Against Boku's 10,927-word vocabulary:
- 5,895 words are present (53.95% coverage); 5,032 are not covered.
- The 36,002 pronunciation rows represent 34,809 unique words.
- 326 Boku words have multiple pronunciation variants in this source; the maximum number of variants for a word is four.
- The matched Boku words account for 6,238 pronunciation rows but 6,164 distinct word/pronunciation groups. The letter-sound table has exactly the same 6,164 matched groups, so the apparent 74-row discrepancy is explained by multiple variant rows sharing an identical pronunciation string; group-level coverage is consistent.
- The publisher's 570 unknown-syllable-type figure is 570 pronunciation rows, representing 569 word/pronunciation groups and 557 unique spellings.
- Of the 7,282 unique words with a null `syllable_division` pattern, 7,376 pronunciation rows are monosyllables (expected nulls) and only 13 multisyllabic pronunciation rows lack a pattern.
- The dataset has 184 rule rows (177 enabled, 7 disabled) and 221,840 letter-sound pair rows.

**Decision:** Lira Phonics is a useful supplemental candidate, not a universal syllabification authority. It covers only about half of Boku's vocabulary, is General American, and uses heuristic syllable divisions. Before any integration, determine the exact cause of the 74-group discrepancy, verify the syllable-index-to-grapheme reconstruction including silent letters and multi-phoneme graphemes, separate pronunciation variants, and manually review a stratified sample. Its `word_family` field is a rime family; prefixes/suffixes remain heuristic and are not morphological evidence. Automatic approval and production import remain false.


### BAWF all-five-asset audit and composite-source rights review

The remaining-assets schema audit passed in run 49743968801. All three additional files were verified against pinned commit `be24901b2083e7662bef5a1e53588f5d5a12e24f`, including expected byte lengths and Git blob SHA-1 values:
- Main compound export: 57,945 rows, 44 columns.
- Compound/family-size statistics: 57,945 rows, 92 columns.
- Alternative-baseword and Wiktionary-etymology export: 320,011 rows, 10 columns.

The alternative-baseword file's nonempty source columns are:
- Nation 2017: 67,856 rows.
- Brysbaert et al. 2016: 38,046 rows.
- Batsuren et al. 2021/MorphyNet: 105,369 rows.
- Wiktionary Greek/Latin etymology root 1: 100,612 rows; root 2: 69,433 rows. Meaning columns have 100,596 and 69,329 nonempty rows respectively.

This is a composite source-rights issue, not just a generic CC BY notice:
- The official Nation BNC/COCA description gives citation and methodology but the official PDF reviewed does not state a reuse licence. A secondary package reports CC BY-SA 4.0, but that is not sufficient authoritative evidence; keep this column unresolved.
- Brysbaert et al. 2016 is an open-access CC BY article and identifies its lemma/family data as supplementary material. Preserve attribution and verify the supplementary file's licence scope in any redistribution review.
- MorphyNet is CC BY-SA 3.0.
- Wiktionary is CC BY-SA 4.0.

The separate `research/datasets/external_candidate_source_register.json` now contains a dedicated BAWF entry with the pinned audit, per-file row counts, source-specific conditions and a research-only integration status. Do not treat the BAWF publisher's CC BY 4.0 declaration as clearing all third-party inputs, and do not republish the composite alternative-baseword file as CC BY-only without qualified review. No BAWF rows have been approved or imported.


**Additional BAWF training-data dependency:** the BAWF V1 paper states that the database was generated using a fine-tuned GPT-4 model trained on MorphoLex and augmented with Wiktionary-derived data. MorphoLex-en's own repository declares CC BY-NC-SA 4.0. The BAWF release does not provide row-level provenance or a way to isolate the contribution of MorphoLex training from generated analyses. This does not prove every output is a derivative, but it is a material unresolved rights dependency; the publisher's CC BY 4.0 notice alone does not settle it. Keep BAWF research-only until this is reviewed. Evidence: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1985734/full and https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md.


### Lira Phonics written-syllable alignment test

A conservative alignment check was added and passed in workflow run 49745581648. It matches each grapheme/phoneme path against the syllable-indexed letter-sound pairs. It does **not** guess where silent letters belong; those groups are held for review.

Across 35,831 distinct word/pronunciation groups:
- 30,903 reconstructed exactly with no silent graphemes.
- 4,222 contain silent graphemes and need explicit rule-based review.
- 170 have a path-to-pair mismatch.
- 536 have a syllable-count mismatch.

Within the 6,164 Boku word/pronunciation groups:
- 5,088 reconstructed exactly without silent graphemes.
- 915 require silent-grapheme review.
- 73 have a path-to-pair mismatch.
- 88 have a syllable-count mismatch.

This yields 4,872 unique Boku words with an exact conservative reconstruction (44.59% of the 10,927-word vocabulary). The larger 53.95% lexical coverage figure should therefore not be presented as equivalent to reliable written-syllable coverage. Even the 44.59% subset is only structurally aligned, not manually validated as linguistically correct; the source itself describes its syllable division as heuristic. No raw source rows were exported and no records were approved.


### BAWF component-provenance schema and regression checks

The external-candidate register stores each BAWF dependency separately, including unresolved licence status for Nation (2017), the Brysbaert article's CC BY statement (version and supplement scope to confirm), MorphyNet CC BY-SA 3.0, Wiktionary CC BY-SA 4.0, and MorphoLex CC BY-NC-SA 4.0 training lineage. The shared register schema was extended to distinguish confirmed licence records from unresolved upstream-source records without inventing a licence for Nation's list. Dedicated regression checks verify the component sources and zero-approval state.

The complete dataset integration control suite passed in run 49745900144, source-partition notice validation passed in run 49745900146, and source-license register validation passed in run 49745790313 and again in run 49745827473. Earlier failures were schema incompatibilities caused by adding nested dependency records; the schema now accepts both the established pinned dependency form and the new unresolved-source form. No production package or export allowlist was expanded.


The final combined Lira audit (run 49747664469; the earlier duplicate-variant run was 49745967323) also checked duplicate pronunciation variants and added the missing-count reconstruction analysis. There are 170 duplicated word/pronunciation groups in the full dataset (73 among Boku matches), but none has conflicting paths or syllable counts. The 170 path-to-pair mismatches remain genuine alignment failures rather than conflicting duplicate variants. All 536 syllable-count mismatches have fewer contiguous syllable-index segments than the declared count: 533 are short by one and 3 by two. Among Boku matches, 86 are short by one and 2 by two. This reinforces that the syllable-index table is not sufficient as a universal written-syllabification authority without further rule review.


The BAWF paper also quantifies the limits of its model output: GPT-4.1 was fine-tuned on approximately 6,000 MorphoLex-coded words; on 65,900 overlapping words, exact agreement with MorphoLex was 73% overall, 81% for basewords and 79% for roots. The paper reports 72% overall agreement after excluding training words and explicitly says the output contains errors/noise and was not exhaustively human-corrected. These are agreement figures against another database, not accuracy guarantees. This supports keeping BAWF's AI-generated analyses in a candidate/review queue rather than importing them as confirmed family edges. Source: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1985734/full.


Lira Phonics has now been added to the separate external-candidate register with its pinned revision, CC BY 4.0 annotation notice, CMUdict BSD 2-clause dependency, coverage figures, and explicit manual-validation gate. It remains `review_required`; this does not add it to the eight-source private dataset manifest or any production export.


### BAWF duplicate-key payload classification

The follow-up duplicate audit passed in run 49746612277. It computes row-payload fingerprints internally and exports only counts:
- The compound export and family-size statistics file each have 57,945 rows, 57,943 unique word keys and two duplicate word keys. In each file, both duplicate keys have conflicting row payloads (not byte-identical repeated rows). The two files' unique word-key sets still match exactly.
- The alternative-baseword/etymology file has 320,011 rows and 319,948 unique word keys. Its 63 duplicate word keys are all exact repeated payloads; there are no conflicting duplicate payloads.
- No source word values or row-payload hashes are exported.

The compound duplicates remain review items; do not silently deduplicate conflicting rows. The 63 exact alternative-baseword repeats can be recognized as technical duplicates, but they remain subject to the source-rights and linguistic gates already recorded.


### Lira versus Boku's existing syllable-count metadata

A separate comparison against `word-metadata.json` was completed in run 49746715388. Boku's metadata file contains 11,473 entries, including 546 words outside the current vocabulary. Within the current 10,927-word vocabulary, 9,774 words have an existing syllable count and 1,153 do not. Lira has pronunciation data for 5,392 of the vocabulary words that already have a count:
- 5,368 have an unambiguous Lira count matching Boku.
- 16 have an unambiguous count mismatch (7 Lira counts lower by one; 9 higher by one).
- 8 have Lira pronunciation variants that disagree with each other on syllable count.
- Of the 52 Boku entries marked `syllablesEstimated` that overlap Lira, all 52 counts match; none mismatch or has variant disagreement.
- Among non-estimated Boku counts, 5,316 match, 16 mismatch and 8 have Lira variant disagreement.

This is a useful consistency check, but not independent proof: Boku's non-estimated counts are derived from CMUdict vowel-phoneme counts, and Lira also uses CMUdict 0.7b as its pronunciation source. The 16 mismatches and 8 variant-disagreement words should be reviewed rather than automatically overwritten. The 52 matching manually estimated entries are encouraging but too small to establish broad validation. No lexical forms were exported in the report and no metadata values were changed.


Lira also supplies a candidate syllable count for 503 of the 1,153 Boku vocabulary words that currently lack one (43.63% of that gap). All 503 have a single Lira syllable-count value across their pronunciation variants. Of those 503, 29 have at least one unknown syllable type, 100 include silent graphemes in their alignment path, and 438 have a syllable-division pattern. These conditions overlap and do not establish correctness. They are candidate metadata only; do not automatically fill the 503 missing Boku counts.


### Separation of external candidates from the private eight-source inventory

BAWF and Lira Phonics are external candidate sources, not collections in the private Hugging Face mirror. They therefore live in `research/datasets/external_candidate_source_register.json`, with dedicated tests in `test_external_candidate_source_register.py`. The original `source_license_register.json` has been restored to exactly the eight mirrored collections so that the private inventory audit remains scoped correctly. The external-candidate register does not feed the source manifest, package builder, or production export allowlist.


For the 503 missing-count words covered by Lira, the conservative written-alignment audit found:
- 370 words with at least one exact written reconstruction without silent-letter guessing.
- 369 words where every pronunciation group has an exact reconstruction.
- Across their pronunciation groups: 376 exact, 5 path/pair mismatches, 103 silent-grapheme cases and 29 syllable-count mismatches.

Thus Lira could provide a *candidate* count and structurally reconstructed spelling segments for up to 369 of Boku's currently missing-count words (about 32.0% of the 1,153-word gap), subject to manual linguistic review. The remaining 134 Lira-covered words have at least one unresolved alignment issue. These counts are structural checks only; Lira's boundaries remain heuristic and no Boku metadata was changed.


The separated external-candidate register passed its JSON Schema and content checks in run 49748105023, and the complete dataset integration control suite passed in run 49748105059. The private source register is again exactly the eight mirrored collections. The fresh private dataset audit passed in run 49747843259: 8 collections, 190 files, 5.628 GiB, and zero inspection errors; inventory and coverage stages both completed.


Both registers now have separate JSON Schemas and regression tests: the private register is constrained to the eight mirrored collections, while the external-candidate register is constrained to BAWF and Lira Phonics. External-candidate schema/content tests passed again in run 49748643727; the private register's schema/content tests also passed in run 49748643727. The complete control suite passed after the DOI-discrepancy update in run 49748643757.


A fresh check of Linguabase's official download page and its latest Hugging Face README commit (`5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e`) confirms both distribution sources cite DOI `10.5281/zenodo.20788427`; the IDEA.org reports page remains the only located source citing `20788428`. This makes a reports-page typographical error plausible, but the Zenodo record/API for `20788428` was not accessible for direct metadata verification. Keep the DOI discrepancy technically unresolved and cite `20788427` as the publisher's current dataset-download citation, not as proof that `20788428` is invalid.


The final private audit's coverage report records:
- CatVar: 10,514 of 10,927 Boku words (96.22%).
- MorphyNet and UniMorph derivations: 10,342 (94.65%).
- Open English WordNet: 10,204 (93.38%).
- UniMorph inflection: 9,986 (91.39%).
- Current MorphoSeg split: 8,733 (79.92%); the historical `val` split is tracked separately and is not a clean holdout.
- Linguabase vocabulary full: 10,927 (100%), with family relations and table-level lineage still subject to separate quality/licensing gates.

The pairwise and split analyses are in the uploaded metadata-only report. They do not grant approval to import relation rows or bypass the source-specific release gates.


A final rerun of the private inventory audit is underway as run 49748896661 after adding the JSON Schema validator to that workflow's dependencies. The preceding full private audit already passed in run 49747843259; this rerun is a validation of the workflow dependency change, not a change to dataset contents.


**Licence clarification:** the BAWF repository README is the controlling version-specific evidence for the project-level declaration: it explicitly states CC BY 4.0. The Frontiers article uses the generic CC BY wording without a version number. The external-candidate register now points to the README as the CC BY 4.0 evidence. This corrects the temporary generic-version wording in an intermediate register edit; it does not change the unresolved third-party dependencies or the research-only status.


The latest source-register tests and full control suite both passed after pinning the final Lira audit run in the external register: runs 49749366397 and 49749366546. The private audit workflow's JSON Schema dependency is now installed explicitly; its verification run 49748896661 completed successfully, including private-mirror inspection and the coverage comparison.


### Branch isolation checkpoint

At the latest check, `research/dataset-integration-2026-12-12` is at `cb7639753ba0448690aa6305cb6f42d5577eea59`; `main` remains at `6a87479b3b471d295da85e58c1de2d1bc223a668`. The branch heads are distinct. No changes were made to `main`, no merge was performed, and no dataset records were imported into the live app.


The final private audit with the JSON Schema dependency installed completed successfully in run 49748896661. It confirms the eight-collection inventory, 190-file inspection, zero inspection errors, and coverage comparison; this supersedes the earlier in-progress checkpoint.


## Superseding external-candidate audit dispositions (2026-12-16)

### BAWF V1

This section supersedes the earlier checkpoint statements that the BAWF CSV payloads had not yet been inspected and that exact file/version identification remained a future task. The V1 repository is pinned at `be24901b2083e7662bef5a1e53588f5d5a12e24f`; all five downloadable CSV assets were fetched, byte/hash checked, decoded, schema-inspected and counted in standalone audit run 49746612277. The two principal word-family exports and all three remaining assets are now covered.

| BAWF V1 asset | Rows | Key audit result |
|---|---:|---|
| `BAWF_FINAL.csv.gz` | 319,999 | Principal family export; AI-generated analyses remain candidate-only |
| `BAWF__freq_and_familair_families.csv.gz` | 50,326 | 50,280 unique wordforms; 9,542 overlap Boku |
| `BAWF_Compound_Words_FINAL__Main_Compound.csv.gz` | 57,945 | 57,943 unique word keys; two conflicting duplicate keys |
| `BAWF_Compound_Words_FINAL__Word_Family_Size_Stats.csv.gz` | 57,945 | Exact unique word-key set match to the compound export; two conflicting duplicate keys |
| `BAWF_alt_basewords_Wiktionary_etymology.csv` | 320,011 | 319,948 unique word keys; 63 exact repeated rows, no conflicting duplicate payloads |

The alternative-baseword file contains separate source columns attributed to Nation (2017), Brysbaert et al. (2016), Batsuren et al./MorphyNet and Wiktionary. Its source-specific nonempty counts and all duplicate classifications are in the aggregate report. No raw source rows or word-key hashes were exported.

**Current BAWF disposition:** the V1 repository README explicitly declares CC BY 4.0 for the project work, and the exact V1 files are now pinned and audited. This clears the earlier uncertainty about the project-level licence declaration and file identity. It does **not** clear the third-party dependencies: Nation's official list has no reuse licence located in the official materials reviewed; the Brysbaert article is CC BY but the supplementary file's exact licence scope/version remains to confirm; MorphyNet is CC BY-SA 3.0; Wiktionary is CC BY-SA 4.0; and BAWF's GPT-4.1 model was trained on MorphoLex, which is CC BY-NC-SA 4.0. The paper reports 73% exact agreement with MorphoLex overall and explicitly warns that outputs contain errors/noise and were not exhaustively human-corrected.

Therefore BAWF is a **pinned research/evaluation candidate**, not an approved source of Boku family edges and not cleared for production or commercial redistribution. Its compounds, predicted basewords, roots, affixes and etymological kin must remain separate feature classes. Conflicting duplicate compound rows and all AI-generated analyses require review. The BAWF V2 URL inspected redirects to V1; no distinct V2 data release was found.

### Lira Phonics

This section supersedes the earlier proposed next step to compare Lira against Boku and test whether its pair table could reconstruct written syllables. Those audits have now been completed against pinned revision `0e89a5cabe76d9bb63770f283bd90c4d3f2b79e3`; final combined audit run 49747664469 passed.

- Lira has 5,895 words in common with Boku's 10,927-word vocabulary (53.95% lexical coverage).
- 4,872 Boku words (44.59%) have an exact conservative written-syllable reconstruction without guessing silent-letter placement. This is structural alignment, not manual linguistic validation.
- Boku has 1,153 vocabulary words with no existing syllable count. Lira has count data for 503 of them; 370 have at least one exact reconstruction and 369 have exact reconstructions across all pronunciation groups. The other cases include silent graphemes, path/pair mismatches or internal syllable-count mismatches.
- Among Boku words that already have a syllable count and Lira data, 5,368 match unambiguously, 16 disagree by one syllable, and 8 have Lira pronunciation variants that disagree with each other. The 52 overlapping Boku manual estimates all match, but this is a small sample.
- Count agreement is not independent validation because both Boku's non-estimated counts and Lira use CMUdict-derived pronunciation data. Lira's divisions are heuristic and General American; its `word_family` field is a phonological rime family, not a morphological family.

**Current Lira disposition:** a useful research-only candidate for prioritising manual syllable review and potentially supplying candidate counts/segments for up to 369 currently missing-count words. Do not automatically overwrite Boku metadata or treat its boundaries as authoritative. Preserve the dataset's CC BY 4.0 attribution and CMUdict BSD 2-clause notice. No records were approved or imported.


Final regression checkpoint after pinning the BAWF README licence evidence: source-license/external-candidate register tests passed in run 49749710915, and the full dataset integration control suite passed in run 49749711013, both on commit `a86feaee6e962c79c9c33060d0a68cc77d4d3f84`. The private eight-source audit remains green in run 49748896661.


The external-candidate human review actions are now registered: LIC-16/17 and LING-01/02 in the action register, and HD-09/10 in the owner decision register. The review-queue index records that locator/hash-only row queues should be generated only after an explicit decision to adopt BAWF or Lira; no raw rows or lexical payloads are published for unselected candidates.

Final branch-isolation check: `main` remains at `6a87479b3b471d295da85e58c1de2d1bc223a668`; all work in this handoff was committed only to `research/dataset-integration-2026-12-12`. No merge, production import or live-site change occurred.


## Full research-test coverage checkpoint (2026-12-16)

A coverage review found that the consolidated CI workflow listed 31 of the repository's 83 dataset test modules. The workflow was expanded to execute all 83 modules. The first expanded run exposed missing flat-module import paths and the undeclared `requests` test dependency; the workflow now sets `PYTHONPATH=research/datasets` and installs `requests` alongside the existing CI dependencies. The generated lineage-requirements check passed, and the expanded suite passed **670 tests** in run [49773533588](https://github.com/Bukoooooo/Boku/actions/runs/49773533588) on commit `b35c2a1e552b107cfa9bbf718920e591765e8f9e`.

This closes the test-module coverage gap for the checked-in dataset research test files. It does not establish that every possible script invocation or private-data workflow has been exercised, and it does not change any rights, linguistic, owner-approval or production gate. No data was imported, no raw private rows were committed, and the research branch remains separate from `main`.

## Supplemental lexical candidates and external-register validation (2026-12-16)

The separate external-candidate register now contains four sources: BAWF, Lira Phonics, ESDB/SCOWL and the Simple English Dictionary mirror. These remain outside the private eight-source dataset manifest and production allowlist.

- **ESDB/SCOWL:** pinned source commit `92f7c7b7943e0f51d29a267cb5f402d5ed78f28b`, generated-output commit `fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`, output `en_US.txt` (1,024,457 bytes). Against the 10,927-word Boku baseline, 69,440 novel lowercase surface forms were identified after the stated normalization/exclusion rules. These are spelling candidates, not approved headwords. The maintainer's permission notice applies to qualifying plain word lists with required notice preservation, not automatically to the full database, affix files or other derived outputs.
- **Simple English Dictionary mirror:** remains review-only/excluded pending exact NLTK WordNet corpus version, generated Dropbox output snapshot/checksum and Princeton notice verification. The MIT licence covers generator/repository code, not necessarily the WordNet-derived generated records. It is not independent evidence relative to OEWN.

The pinned ESDB aggregate audit completed successfully in [run 49820228517](https://github.com/Bukoooooo/Boku/actions/runs/49820228517), verifying the output Git blob and SHA-256. It found 69,440 novel lowercase forms, 8,720 additional apostrophe-bearing novel forms held separately, 65 overlaps with existing curated family groups, and 543 candidates with existing POS and syllable metadata. The external register schema and candidate-specific regression tests passed in the complete dataset control suite, **732 tests successful**, run [49820892053](https://github.com/Bukoooooo/Boku/actions/runs/49820892053). The source-license register tests also passed in [run 49820891521](https://github.com/Bukoooooo/Boku/actions/runs/49820891521). This is software validation only; no candidate records were approved or imported.



## ESDB / SCOWL supplemental spelling-source audit (2026-12-16)

The official English Speller Database (ESDB, formerly SCOWL) has been audited as a separate external candidate, not added to the private eight-source mirror. The source repository is pinned at `92f7c7b7943e0f51d29a267cb5f402d5ed78f28b`; the generated-output repository is pinned at `fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`, whose commit points back to that source revision. The inspected US-English plain word list contains 109,142 lines and has a companion upstream copyright/permission notice.

The maintainer-authored notice grants broad permission, including sale, for ESDB and qualifying word lists created from it when the specified notices are preserved. It is MIT-like but is not labelled SPDX MIT. The permission for a qualifying plain word list must not be generalized to the full database, source tables, affix files or other derived outputs. The documented boundaries for Australian English, list sizes above 80, UKACD-derived material and WordNet-related non-list outputs must be respected. Qualified rights review remains required before public or commercial redistribution.

The pinned comparison against the public Boku vocabulary (10,927 entries) found 69,440 novel lowercase non-apostrophe surface forms. This is not a count of approved lemmas or WordCards: the list has no POS, definitions, senses, etymology or family relations, and the novel forms may include inflections, variants, abbreviations and rare or technical words. Another 543 novel forms already have POS and syllable metadata outside the current vocabulary, and 65 occur in existing curated family groups; these are prioritization signals only.

The source is now recorded as `ESDB-SCOWL` in `research/datasets/external_candidate_source_register.json`, separate from the eight-source private manifest and with `review_required` status. Its audit is run [49820270342](https://github.com/Bukoooooo/Boku/actions/runs/49820270342). No raw source payloads were committed, no records were approved, and no production import or change to `main` or the live website occurred.

Recommended future use is limited to a controlled spelling-candidate pipeline: regenerate a pinned plain list with explicit dialect/size/category filters, preserve the complete notice, classify lemmas versus inflections/variants/proper names/abbreviations, and route uncertain forms to human review. ESDB does not supply definitions or morphological family evidence.


## Final expanded regression checkpoint after ESDB register integration (2026-12-16)

The ESDB/SCOWL external-candidate record, exact pinned aggregate metrics and regression safeguards are now included in the separate external-candidate register. The complete dataset integration control suite passed **733 tests** in [run 49836399845](https://github.com/Bukoooooo/Boku/actions/runs/49836399845), and the dedicated source-license register tests passed in [run 49836399881](https://github.com/Bukoooooo/Boku/actions/runs/49836399881), both on commit `4f03edc9922866df60cd1d35cb4f70b968ac002c`. The ESDB checks assert source/output pins, audit run and SHA-256, candidate counts, notice scope, zero approvals and no production import.

This supersedes the earlier 732-test checkpoint for the current branch head. It verifies the checked-in research controls and tests; it does not approve any ESDB candidate, establish qualified rights clearance, or satisfy linguistic/editorial, audience, product-owner or production-authorization gates. No raw source payloads were committed, and no merge, production import, deployment or change to `main` or the live site occurred.
