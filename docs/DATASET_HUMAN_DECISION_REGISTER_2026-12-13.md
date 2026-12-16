# Dataset integration human decision register

Date: 2026-12-13  
Status: open decisions; no approvals inferred

This register lists decisions that cannot be safely made by normalization, hash comparison, or automated graph deduplication. All evidence and tools remain on the research branch. A blank decision is intentionally not treated as consent.

| ID | Decision | Evidence already prepared | Why automation must stop | Current safe state |
|---|---|---|---|---|
| HD-01 | Confirm Boku's redistribution/licensing strategy for third-party lexical data | Distribution-model decision brief; eight-source licence manifest; pinned licence IDs; source attribution fields; licence compatibility review; legacy source manifest; CC BY-SA 3.0 Unported database-rights scope analysis; MorphyNet paper's CogNet enrichment input and current CogNet CC BY-NC-SA 4.0 declaration; CMU and top-English notices plus both Simple English Dictionary repository MIT notices added on research branch; no root LICENSE; Simple English corpus rights chain unresolved; WordNet 3.1 database files with embedded Princeton 3.1/2011 notices alongside upstream root LICENSE headed 3.0/2006; NLTK's wordnet31 registry corroborates 3.1 notice but not Boku's historical archive | CC BY-SA 3.0 copyright/database-rights and Collection/Adaptation treatment; possible CogNet NC-SA 4.0 effect on MorphyNet-enriched English derivations; CogNet's UKC/PanLex upstream rights and snapshot identity; Linguabase CC0 70+ source inventory and word-family row provenance; WordNet is described as public domain although Princeton's licence requires notice retention if used; Wiktionary is explicitly used and carries CC BY-SA 4.0/GFDL; CatVar OSL 1.1 and upstream component rights; Etymology-DB data/code distinction; and WordNet notice chain; OEWN 2026 versus pinned 2025 version decision require qualified legal and project-owner review | CC BY-SA source partitions remain separated and research-only; MorphyNet-derived partitions remain subject to CogNet-enrichment review; CatVar lexical JSONL withheld; completed notices do not constitute licence clearance |
| HD-02 | Approve audience and content policy for clue/grouping resources | Core/full clue audits, ratings inventory, outlier counts, 60,097 schema-valid clue bundles with all audience statuses pending, 17,176 locator/hash clue review rows, topic member-count audit (49,266 valid rows, 2,842 duplicate headword/sense groups retained), local-only topic/category/category-antonym/opposite-topic group normalizer with 465,485 schema-valid resources, including 49,266 topic groups with 2,842 duplicate headword/sense groups retained separately, zero parse/schema failures, and group-resource schemas | Ratings are model estimates and do not establish suitability; raw clue text may include long excerpts or sensitive content | No clue or topic payload is exposed to learners; all clue bundles and group resources remain research-only with audience review pending |
| HD-03 | Decide whether to retain the historical MorphoSeg `val` file as an optional legacy benchmark | Exact SHA-256 match to `browndw/morphoseg-en/data/val-00000-of-00001.parquet` at upstream commit `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d`; historical file history; current train/validation/test config; exact row/word overlap | File identity is proven, but the current dataset card's metadata/configuration and older prose disagree about the split's continuing role; its alternate segmentations are not an exact union of current splits | Classify as `historical_upstream_val`; retain as a separate research-only resource and exclude from canonical training/validation/test until its role is clarified |
| HD-04 | Resolve conflicting Linguabase vocabulary, sense, association, antonym and score duplicates | Seven-table duplicate-payload audit with per-row conflict class and differing-field names; definition duplicate audit; exact-identical versus conflicting group counts; semantic queue reason breakdown | Choosing a row, merging lists, averaging ratings or selecting a maximum would invent source truth; multiple distinct definitions may be separate senses and should be preserved as separate candidates pending editorial policy | Conflicting groups remain review-only; exact definition duplicates are emitted as `unreviewed`, multiple distinct definitions as `insufficient_evidence`; all source rows and provenance are retained |
| HD-05 | Decide how to handle unresolved sense inventories and sense associations | Unique-inventory mismatch counts, duplicated-inventory blocked counts, source row locators/hashes; new semantic normalizer preserves 658,942 duplicate/unresolved assertions as `insufficient_evidence` with zero schema failures (run 49061474221) | A label cannot be matched reliably when the source inventory itself has conflicting duplicate rows | Ambiguous joins are retained as review-only graph assertions, never candidate-status edges or production relationships |
| HD-06 | Review segmentation alternatives and role conflicts | Fixie/MorphoSeg comparison, 1,014 differing surfaces, 685 multi-analysis words, 20 role conflicts, 15 unresolved alignments, and UniMorph row audit showing two missing-field records | Multiple analyses may be valid; frequency or one source's preference does not establish the correct analysis | Alternatives and role warnings are preserved; no automatic winner selected; UniMorph rows 222127 and 222128 remain excluded because they have only 2 and 3 fields, respectively |
| HD-07 | Approve relation taxonomy and learner-facing semantics | Etymology relation taxonomy, graph identity contract, lineage dependency map, latest post-CatVar-correction integrated graph run 49105409561 with 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only), and Linguabase family-tier comparison 49067051738 (1,384,925 shared pairs, 38 core-only, 4,599,903 full-only; core recommended as initial broad-family candidate tier) | Historical, semantic, family and morphological relations are different concepts; endpoint overlap is not semantic equivalence | Candidate, conflict and insufficient-evidence graph edges remain separate; no edge is accepted, rejected, merged or imported. Exact cross-source corroboration is absent under the strict graph identity contract. The owner still needs to approve the learner-facing relation taxonomy. |
| HD-08 | Authorize any production packaging/import or branch merge | Research branch outputs, aggregate reports, tested local graph builder | Research completion does not authorize production changes; main is intentionally untouched | No merge, rebase or production import |

## Evidence gates before a production decision

1. Every selected source row must have stable provenance, source version, file, row locator/hash, licence and attribution.
2. Conflicting duplicate groups must have an explicit resolution record, not a heuristic winner.
3. Candidate, conflict, insufficient-evidence, accepted and rejected statuses must remain distinguishable.
4. Distinct lineage groups must not be mistaken for independent upstream evidence.
5. Learner-facing clue/group resources must pass the approved audience/content policy.
6. Source licence and attribution obligations must be reviewed and notices completed.
7. Production import requires a separate explicit authorization.

The automated research branch is allowed to continue validating, counting, testing and documenting. It must not silently make any of the decisions above.


## Existing Boku repository rights decisions

| ID | Decision | Evidence | Current safe state |
|---|---|---|---|
| HD-09 | Choose a licence for Boku's own application code, if it is intended to be open source | Public repository currently has no root `LICENSE` file | Do not add a licence without the owner's choice; public visibility is not a reuse licence |
| HD-10 | Confirm the complete rights chain for the Simple English Dictionary data | Repository README traces repackaged JSON data to Dropbox uploads; both repository-level MIT notices and attributions are now present in `THIRD_PARTY_NOTICES.md`, but they do not independently establish every entry's upstream rights | Keep its source-derived content under review; do not assume repository MIT status clears the full corpus |
| HD-11 | Confirm WordNet 3.1 attribution and Princeton notice treatment for the selected distribution model | The pinned `moos/wordnet-db` README identifies WordNet 3.1; eight of nine database/index files embed the Princeton 3.1/2011 notice, while the package root `LICENSE` is headed WordNet 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice and archive hash but does not prove Boku's historical archive. Princeton's official page publishes the 3.0 license text. | Preserve the embedded 3.1/2011 data notice and retain the upstream 3.0/2006 root-LICENSE discrepancy for qualified review. Do not infer that the Princeton page resolves the package discrepancy or that the wrapper MIT licence covers the database. Keep `release_version_reconciliation_required`; this is not legal clearance. |


## Updated notice completion checkpoint

The research branch now includes the separate CMU Pronouncing Dictionary redistribution notice, top-English CC BY 3.0 attribution, and MIT notices for both Simple English Dictionary repositories. The machine-readable legacy manifest distinguishes `notice_status` from `rights_status`, and CI checks that declared notice markers are present in the active notice file. The Simple English corpus rights chain remains unresolved. WordNet's notice evidence is now more precise: eight upstream WordNet 3.1 data/index files embed the 3.1/2011 notice, while the same package's root LICENSE is headed 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but not Boku's historical archive. Qualified review remains open.


For a more operational breakdown with priority levels, exact resolution criteria and blocked release areas, see `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`.


## Latest automated evidence refresh (2026-12-13)

The graph evidence cited under HD-07 is superseded by successful post-CatVar-correction integrated run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561). The inspected artifact reports 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only; zero accepted/rejected), zero strict typed relation-pair overlap with each general source, and 89,101 endpoint-form overlaps for manual review only. CatVar remains withheld from graph and fingerprint export pending OSL-1.1 review. These results do not close HD-07: relation taxonomy, semantic equivalence and learner-facing meaning remain owner/editorial decisions. HD-01 through HD-11 remain open or safely constrained; no decision is inferred from CI.


## Moby input-list provenance evidence refresh (2026-12-13)

A pinned set-level comparison now covers all 15 Moby Word II word-list categories, not only the `SINGLE.TXT` subset. Of 466,544 distinct normalized entries in the recovered Tushar/Dwyl input, 466,049 occur in the union of the 15 Moby lists (99.89%); 495 remain unmatched. The 111,590 entries absent from `SINGLE.TXT` are mostly explained by other Moby categories: 111,095 occur elsewhere in the Moby list union. The original InfoChimps spreadsheet/archive and exact Tushar Dropbox output archive remain unverified. This strengthens source attribution but does not resolve the scope of the public-domain grant, Project Gutenberg header/credit request, or rights in the generated dictionary corpus. HD-10 remains open; no rights state or production approval changes. Detailed method and per-file metrics: `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`.


## Superseding WordNet evidence correction (2026-12-13)

The earlier HD-11 narrative that the apparent mismatch had been removed is superseded. Retain the upstream packaging/notice discrepancy: embedded WordNet 3.1/2011 data notice versus root LICENSE WordNet 3.0/2006. NLTK's `wordnet31` registry corroborates the 3.1 notice but does not establish Boku's historical archive. The formal rights gate remains open.


## Brown-derived POS data clarification (2026-12-14)

HD-01's rights review must explicitly include the `syllpos` Brown-derived POS wordlists. The pinned generator calls `brown.tagged_words()`; the Brown Manual identifies tagged Form C as copyrighted in its entirety and states that permission is required before any part is reproduced. NLTK's registry also labels its Brown package for non-commercial use. These facts do not determine the legal status of the transformed inventory or prove whether a separate permission applies. Keep `syllpos` at `data_chain_rights_confirmation_required` until qualified review resolves the scope. The CMU-derived syllable-count lineage is separate.


## CogNet/PanLex source-layer clarification (2026-12-14)

HD-01's rights-chain analysis must distinguish PanLex's stated CC0 release of its standardized database facts from its underlying source resources. PanLex's official documentation says source records carry source-specific rights metadata, its assimilated database is published under CC0, and its restricted resource archive contains many copyright-protected source copies that are not publicly redistributable. CogNet v2's published TSV does not expose the PanLex source IDs or UKC component IDs needed to recover row-level source provenance. This does not automatically invalidate PanLex's CC0 database release, but it also does not establish rights in any copied source text or solve the missing mapping in CogNet. LIC-07/LIC-15 remain open pending exact build/source provenance and qualified review.
## CogNet enrichment dependency: confirmed by MorphyNet primary paper (2026-12-14)

The MorphyNet paper explicitly documents CogNet as the cognate evidence database used during derivation enrichment. It describes inferring a derivation in one language from an attested derivation in another language using cognate links between source and target words. The paper reports a 25.6% increase in derivations overall and a 3% increase for English.

The CogNet author repository README explicitly declares CC BY-NC-SA 4.0. Its CogNet-v2.0 ZIP was added on 2021-03-21 (commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a), making it a strong candidate for the version used by MorphyNet, but no exact MorphyNet build pin has been located. MorphyNet's repository README declares CC BY-SA 3.0. The released TSV has no row-level marker for CogNet-inferred derivations, so the reported English 3% cannot be cleanly separated from the full English output.

This raises a specific compatibility and provenance question between CogNet CC BY-NC-SA 4.0 and MorphyNet CC BY-SA 3.0. It does not prove that all MorphyNet rows are subject to CogNet's terms, nor that the use of CogNet as inferential evidence is licence-neutral. Keep LIC-07 and LIC-15 open; require qualified review and continue withholding the affected MorphyNet-derived English derivation partition, its UniMorph reformat and dependent Fixie segmentation from public/commercial distribution. No owner decision or rights clearance is recorded.



## Supplementary external-candidate decisions (2026-12-16)

| ID | Decision | Evidence already prepared | Why automation must stop | Current safe state |
|---|---|---|---|---|
| HD-09 | Decide whether BAWF V1 should be considered for any Boku feature class (morphological family, compound, root, affix or etymological kin). | Five pinned assets audited; CC BY 4.0 project declaration recorded; component-level rights issues and model-quality limits documented. | Rights treatment of MorphoLex training, MorphyNet/Wiktionary share-alike sources and Nation/Brysbaert components is unresolved; model output is not human-verified and feature classes are not interchangeable. | External research candidate only; no source manifest, graph, package or production import. |
| HD-10 | Decide whether Lira Phonics should be considered for syllable-count and written-syllable support. | Pinned CC BY 4.0 dataset and BSD 2-clause CMUdict dependency; Boku overlap, count agreement, missing-count coverage and conservative reconstruction metrics recorded. | Lira is General American and heuristic; structural alignment is not linguistic correctness, and 16 count mismatches/8 variant disagreements remain. The learner-facing syllable policy is an owner/editorial decision. | External research candidate only; no WordCard metadata changes or automatic syllable import. |


## Supplemental candidate decisions: ESDB and Simple English Dictionary (2026-12-16)

| ID | Decision | Evidence already prepared | Why automation must stop | Current safe state |
|---|---|---|---|---|
| HD-11 | Decide whether ESDB/SCOWL should be adopted as a spelling-candidate source for Boku. | Exact plain-word-list source/output commits and hashes are pinned; 69,440 novel lowercase forms, 8,720 apostrophe-bearing forms held separately, 543 forms with existing POS+syllable metadata, and 65 curated-family overlaps are quantified. | The word list has no definitions or senses and does not distinguish lemmas from inflections, variants, abbreviations or rare/technical forms. The permission notice is scoped to qualifying plain lists and must be preserved. | Research-only external candidate. No word list entries or WordCards imported; qualified rights and editorial decisions remain open. |
| HD-12 | Decide whether to pursue the Simple English Dictionary mirror as a potential supplementary source. | Its generator is identified as NLTK WordNet-based; Princeton WordNet 3.0/3.1 packages are distinct. | Exact historical corpus package/version, generated Dropbox snapshot/checksum and Princeton notice chain are unknown; MIT code licence does not clear the generated data. | Excluded from ingestion pending source-version and notice evidence; do not count as independent OEWN evidence. |

Neither decision is an approval to import. The external-candidate register remains separate from the private eight-source manifest.
