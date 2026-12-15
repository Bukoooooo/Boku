# Boku third-party data rights review intake brief

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: reviewer intake and scoping aid only; no rights conclusion or release approval.

## Purpose

This brief packages the existing LIC-01 through LIC-15 register for a qualified rights reviewer. It does not replace the underlying evidence audits, the machine-readable source manifest, the distribution-model decision brief or legal counsel's own analysis.

**No source is cleared by this document.** No candidate data, public export, merge, deployment or production import is authorized.

## Required sequence

### Step 1: owner selects the intended distribution model (LIC-01)

The project owner must first select the intended model for source-derived data:

- bundled/offline data;
- served data;
- internal/research-only;
- downloadable, separately licensed data packages.

The owner should also state whether commercial use is intended, the likely jurisdictions/audience, and whether any source-derived data will be delivered to a user's device. "Served" must not be assumed to avoid redistribution or public-availability obligations.

If the owner has not selected a model, the reviewer may identify conditional issues, but should not issue a final compatibility opinion for an unspecified deployment.

### Step 2: define the exact review scope

For each opinion, pin:

- source and dataset ID;
- exact source revision and file(s);
- the Boku adapter/transform version and output type;
- whether the output is raw, filtered, normalized, inferred, transformed, or combined;
- intended use and distribution model;
- whether commercial use is planned;
- relevant jurisdiction(s);
- known upstream sources and lineage dependencies;
- exact notices and attribution currently retained.

Do not treat all eight research collections as one legal unit. Do not infer that a licence for code also licenses its data, or that a dataset-level declaration clears embedded upstream content.

## Priority review tracks

| Priority | Register items | Scope | Main question / release effect |
|---|---|---|---|
| P0 | LIC-01 | Owner distribution choice | Establishes the factual deployment model required for every later opinion. |
| P1 | LIC-02, LIC-07, LIC-08, LIC-14, LIC-15 | CC BY-SA and CogNet-influenced MorphyNet / UniMorph / Fixie lineage | Determine whether CogNet's possible CC BY-NC-SA 4.0 material affects the English derivation outputs, whether affected rows can be separated, and what obligations attach to downstream reformat/segmentation. Blocks unrestricted commercial redistribution of this lineage until resolved. |
| P1 | LIC-03 | CatVar 2.1 and embedded components | Determine OSL 1.1 application, external network deployment implications, derivative-work status and upstream component rights. CatVar remains excluded from public exports. |
| P1 | LIC-10, LIC-11, LIC-12 | Linguabase word-family core and 70+ upstream sources | Establish table-level source mapping, especially WordNet and Wiktionary, and whether the CC0 declaration covers the relevant extracted/compiled content. Blocks public/commercial distribution of affected family candidates. |
| P1 | LIC-04 | Simple English Dictionary / Tushar / Dropbox / WordNet chain | Establish actual corpus provenance, MIT grant scope, WordNet-derived content and applicable notice conditions. Keep the corpus out of redistributed packages pending resolution. |
| P2 | LIC-05 | Existing WordNet 3.1 data and Princeton notice chain | Confirm the actual archive used by Boku, embedded 3.1/2011 notices, root 3.0/2006 notice and notice treatment for the chosen model. |
| P2 | LIC-09 | MorphoSeg source-assets raw data | Identify exact generator inputs and whether MIT metadata covers the raw data; distinguish code from corpus/data rights. |
| P2 | LIC-13 | Open English WordNet / Taboo Wordnet / J-Lex | Confirm the authority and scope of the Taboo Wordnet CC BY 4.0 declaration and whether J-Lex-derived material is present in the pinned OEWN snapshot. |
| Separate owner decision | LIC-06 | Boku application code | Decide whether to grant an application-code licence. This is independent of all dataset rights and cannot relicense third-party data. |

Priority indicates a suggested order for scoping, not a legal risk ranking or an assumption that a particular source is infringing.

## Source-specific questions the opinion should answer

### CC BY-SA 3.0 and CogNet dependency (LIC-02, LIC-07, LIC-08, LIC-14, LIC-15)

1. For each exact source partition, does Boku's extraction/normalization implicate copyright, sui generis database rights, contractual terms, or more than one?
2. Are the outputs a Collection, Adaptation, database extraction/re-utilization, independent inference, or a mixture? State the reasoning and jurisdiction.
3. Does CogNet v2's CC BY-NC-SA 4.0 status apply to any MorphyNet English derivation material, and is the evidence input merely used to infer a relation or incorporated protected expression/database content?
4. Can any affected MorphyNet rows be reliably separated? If not, what conservative partition must remain held?
5. What obligations propagate to UniMorph's MorphyNet reformat and Fixie's dependent segmentation?
6. What exact attribution, licence links, change notices, share-alike terms and database permissions are required for each distributable partition?

The documented 3% English enrichment statistic is not a row-level estimate and must not be used to infer that only 3% of the later snapshot is affected.

### CatVar (LIC-03)

1. What is the legal status of the supplied CatVar clusters under OSL 1.1?
2. Would the proposed Boku output be a derivative work, collection or another form of use?
3. Does external network deployment count as distribution for this use?
4. What independent rights/permissions apply to WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, LDOCE and other named components?
5. What source separation, notices or source-availability obligations would apply?

CatVar lexical output remains excluded from public graph exports and candidate fingerprints. This brief does not relax that technical hold.

### Linguabase (LIC-10, LIC-11, LIC-12)

1. Obtain the complete 70+ source inventory, exact versions and licences.
2. Determine which sources contribute to `word_families.core` and `word_families.full`, not merely to the repository generally.
3. Determine whether WordNet, Roget's Thesaurus, Wiktionary or other third-party materials contribute protected content or database extraction to the family table.
4. Determine whether the CC0 declaration applies to IDEA.org's own contributions/compilation only or can validly cover the relevant table content.
5. Identify required upstream attribution/share-alike or other conditions and whether records can be partitioned by source.

The family table lacks row-level source/relation provenance. If source mapping cannot be established, identify the entire affected partition that must remain held rather than assuming a clean subset.

### Simple English Dictionary and WordNet (LIC-04, LIC-05)

1. Identify the actual Dropbox archive and exact bytes used to create the repackaged JSON.
2. Obtain the original generation environment, including NLTK version and WordNet corpus archive/version.
3. Determine the scope of each MIT repository licence and whether it grants rights in the imported corpus.
4. Determine Princeton WordNet notice/attribution requirements for any extracted definitions, examples, POS, lemma names, antonyms or hypernym context.
5. Confirm whether the existing Boku WordNet 3.1 data files and notices accurately describe the historical archive and what notice bundle is required.

An open upstream issue asking about licence compatibility is not permission or a legal answer.

### MorphoSeg source assets (LIC-09)

1. Identify the original generator and exact source files for `morph_candidates.json` and `wiki_morph.json`.
2. Establish whether the MIT metadata applies to the raw data, the exporter, or only code.
3. Identify whether all records are covered by the main MorphoSeg CC BY-SA 3.0 release or contain separately sourced data.
4. State the required attribution and share-alike treatment for any extracted segmentation/morpheme output.

### Open English WordNet / Taboo Wordnet (LIC-13)

1. Confirm the scope of the Taboo Wordnet XML's CC BY 4.0 declaration.
2. Establish whether J-Lex-derived terms/links are included in the pinned English OEWN snapshot.
3. Identify the required separate attribution for OEWN, Princeton WordNet and Taboo Wordnet.
4. State whether any J-Lex material remains uncleared and must be excluded.

## Required written opinion format

For each source partition, the reviewer should provide:

- **Scope:** source, revision, files, transform, output and distribution model.
- **Rights basis:** applicable licence(s), upstream components, database-right and contractual analysis.
- **Characterization:** Collection, Adaptation, extraction/re-utilization, independent inference or other; explain uncertainties.
- **Conditions:** attribution text, licence URI, change notice, share-alike, source availability, permission or other requirements.
- **Partition decision:** cleared for this exact scope; cleared with conditions; hold; or insufficient evidence.
- **Exclusions:** exact sources, rows, outputs or downstream lineages not covered.
- **Re-review triggers:** source/version change, transform change, new upstream evidence, distribution change or jurisdiction change.
- **Reviewer:** qualification/role, date and evidence references.

A decision must be explicitly scoped. "Dataset is open", "repository is MIT", "commercial use is allowed" or "CC0" without upstream and output analysis is not a sufficient conclusion.

## Project-side evidence packet index

The reviewer should receive the relevant documents from the research branch, plus the pinned source snapshots through the controlled private review environment:

- `docs/DATASET_DISTRIBUTION_MODEL_DECISION_BRIEF_2026-12-13.md`
- `docs/DATASET_LICENSE_REVIEW_2026-12-13.md`
- `docs/DATASET_LICENSE_COMPATIBILITY_REVIEW_2026-12-13.md`
- `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md` (LIC-01 through LIC-15)
- `data/research/dataset_source_manifest_2026-12-12.json`
- `docs/CC_BY-SA_3_0_DATABASE_RIGHTS_SCOPE_REVIEW_2026-12-14.md`
- `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md`
- `docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md`
- `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`
- `docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md`
- `docs/COGNET_V2_UPSTREAM_SOURCE_RIGHTS_REVIEW_2026-12-14.md`
- `docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md`
- `docs/SIMPLE_ENGLISH_DICTIONARY_WORDNET_DEPENDENCY_AUDIT_2026-12-15.md`
- `docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md`
- `docs/OEWN_TABOO_WORDNET_UPSTREAM_NOTICE_REVIEW_2026-12-14.md`
- `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md`

Some evidence documents may be updated as new upstream evidence is found. The reviewer must verify the current branch revision and source snapshot before relying on any conclusion.

## Current status and hold

As of 2026-12-15:

- no distribution model has been selected;
- no qualified rights reviewer is recorded as assigned;
- no final legal compatibility opinion exists;
- source-specific holds remain in force;
- no normalized candidate graph edge has been accepted or imported into production;
- no source partition is cleared by this intake brief.

The interim safe state remains internal, controlled research under the applicable source terms. A future opinion for one source or distribution model does not automatically clear other sources, versions, transforms or outputs.


## Supplemental source dependency and notice-condition inventory (2026-12-15)

The generated inventory at `data/research/lineage_dependency_requirements_2026-12-15.json` separates **12 actual upstream dependency requirements** from **43 source-register review conditions covering licence, attribution, lineage-independence and scope** across the eight source datasets. Only the 12 upstream dependencies require exact-scope lineage attestations. All 43 review conditions are carried into source-partition notices by condition ID and must be addressed during rights/editorial review. Attribution and share-alike clauses are obligations, not separate upstream datasets. The inventory is generated from the pinned source manifest and source licence register; its `--check` workflow verifies it remains current.

No reviewer decisions have been entered. The inventory is a review aid, not clearance. For every upstream requirement, record the exact source, version, partition and evidence or explicitly mark it unresolved. For every notice condition, verify the actual licence/attribution wording and distribution scope before approving the notice.


The assignment-ready matrix is in `docs/DATASET_LINEAGE_REVIEW_ASSIGNMENT_MATRIX_2026-12-15.md`. It lists all 12 upstream dependency requirements and 43 separate review conditions by source, with no decisions pre-filled.


## Inventory completeness correction (2026-12-15)

A completeness audit found that the earlier keyword-filtered inventory omitted source-register conditions that did not match its keyword list, and two source-register key mappings were incorrect for MorphoSeg-English and Open-English-WordNet. The generator and notice builder mappings have been corrected. The inventory now preserves **all 43 conditions** across the eight source-register entries, while retaining **12 upstream dependency requirements** as the separate lineage-attestation workload. The generated inventory freshness check and full CI suite must pass before relying on this corrected matrix. The worklist has been regenerated; all dispositions remain unreviewed.


## Exact source snapshot identity

Each rights decision must use the exact `source_snapshot_sha256` attached to the normalized assertion. This is the SHA-256 of canonical JSON containing the pinned top-level snapshot descriptor and that dataset's source-manifest entry. It identifies the manifest-pinned snapshot descriptor; it is not a raw file or source-row hash. The validator rejects any mismatch between the assertion and rights decision. Previously prepared review queues lacking this field must be regenerated before decisions are entered.


## Canonical legal-text and source-notice links added (2026-12-15)

The machine-readable source licence register now includes canonical legal-text URLs for all eight primary datasets. The source notice generator preserves the primary data-licence URL separately from any code licence, carries the exact Open English WordNet `WNDB_License.txt` notice URL, and exposes structured upstream dependency licence references. In particular, MorphyNet's CogNet dependency is explicitly recorded under CC BY-NC-SA 4.0 with its own source repository and licence URL. The exact historical CogNet release used by the pinned MorphyNet data remains unproven; the register retains this caveat and does not assign row-level provenance.

The register's schema requires licence declarations, absolute HTTPS legal-text links, conditions and integration status. This improves reviewer evidence navigation but does not establish that a licence applies to every row or that the combined data is compatible with any particular distribution model.


## Canonical legal text references added (2026-12-15)

- **CatVar OSL 1.1:** [SPDX Open Software License 1.1](https://spdx.org/licenses/OSL-1.1.html). Section 5 defines "External Deployment" to include network applications and states that external deployment of a derivative work is deemed distribution and must be licensed under OSL 1.1. This is the specific reason the reviewer must determine derivative-work status and the actual Boku deployment model; it is not a conclusion that Boku's output is necessarily derivative.
- **CogNet CC BY-NC-SA 4.0:** [Creative Commons legal code](https://creativecommons.org/licenses/by-nc-sa/4.0/). Its separate non-commercial/share-alike conditions must be assessed independently of the surrounding CC BY-SA 3.0 datasets.
- **OEWN CC BY 4.0:** [Creative Commons legal code](https://creativecommons.org/licenses/by/4.0/), alongside the pinned `WNDB_License.txt` notice already recorded in the source register.

The source licence register carries these links. They improve evidence navigation but do not establish licence authority, scope or compatibility for Boku's proposed use.
