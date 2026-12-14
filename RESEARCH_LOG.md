# Boku Word-Family Expansion Research Log

Research branch: `research/word-family-expansion-2026-12-09`
Research started: 2026-12-09
Status: source evaluation; no external dataset imported.

## Goal

Expand Boku's word-family browser from a small curated set into a broad, traceable English derivational-family resource. Preserve the distinction between:
- inflection (e.g. walk, walks, walked, walking),
- derivation (e.g. necessity, necessarily, necessitate, unnecessary),
- compounds,
- shared spelling that is not a genuine morphological relationship,
- etymological roots (Latin/Greek/etc.) versus modern English base words.

The user wants extensive coverage, but accuracy and family links matter more than maximizing raw row count.

## Existing Boku baseline

At the checkpoint baseline, Boku had:
- 9,614 unique vocabulary entries.
- 40 word-family groups containing 254 unique forms.
- 66 family forms not present in the vocabulary.
- POS and syllable metadata already bundled separately.

The existing files are:
- `vocabulary.json`
- `word-families.json`
- `word-metadata.json`
- `index.html`
- `sw.js`

Do not replace the existing vocabulary or user-edited chunks wholesale. New family data should be reconciled against the existing files.

## Candidate source evaluation

### 1. MorphyNet (primary candidate for derivational links)

Project: https://github.com/kbatsuren/MorphyNet
Paper: https://aclanthology.org/2021.sigmorphon-1.5/
License stated by project: CC BY-SA 3.0.
Source data: Wiktionary-derived resources.

The project documents derivational records as directed source-word -> target-word relations, with source POS, target POS, morpheme, and relation type (prefix/suffix). It separately contains inflectional paradigms. Its published statistics list English derivational data as 67,412 words and 225,131 forms; these are source-project statistics, not a promise of that many unique Boku family members. This is the strongest first candidate for building directed family trees. Need inspect the actual English files, field format, duplicate handling, and quality before import.

Attribution and share-alike obligations must be preserved if MorphyNet-derived data is redistributed. Keep a source-level provenance field or sidecar manifest for imported relations.

### 2. CatVar 2.1 (usefulness confirmed, held for license compatibility)

Official source: https://clipdemos.umiacs.umd.edu/catvar/download.html
UDer 1.1 reports the English CatVar resource at 82,675 lexemes, 24,628 relations, and 58,047 families. The official CatVar 2.1 download page confirms OSL-1.1 and describes clusters of uninflected lexemes with part-of-speech variants.

The OSL-1.1 text treats external deployment of derivative works as distribution and requires distributed original/derivative works to remain under OSL-1.1, with attribution and source-code notices. Because Boku has a public repository and web app, CatVar is held outside the Boku pipeline pending a separate compatibility review. See `docs/BAWF_CATVAR_SOURCE_ASSESSMENT.md`.

### 3. BAWF British and American Word Families Project (high-priority supplemental candidate)

Project: https://cgg-projects.github.io/BAWF_V1/; newer site: https://cgg-projects.github.io/BAWF_V2/.
The BAWF V1 repository README explicitly declares CC BY 4.0. The inspected V1 repository snapshot is pinned at commit `be24901b2083e7662bef5a1e53588f5d5a12e24f` and contains the main, compound, curated-family, and alternative-baseword/etymology datasets. The paper describes approximately 319,999 non-compound wordforms and 57,945 compounds, with baseword/root/affix parses and frequency/familiarity/educational metadata.

BAWF is AI-informed: the paper reports GPT-4.1 fine-tuned on approximately 6,000 MorphoLex-coded words and 73% exact overall coding agreement with MorphoLex among 65,900 overlapping words. The authors acknowledge errors and incomplete parses. BAWF's CC BY 4.0 declaration is recorded, but upstream provenance review remains necessary because the work uses MorphoLex training data, Wiktionary, and BNC/COCA-derived information. Keep BAWF as a separate, attributed, review-only candidate; do not automatically convert suggested bases or roots into approved directed edges. See `docs/BAWF_CATVAR_SOURCE_ASSESSMENT.md`.

### 4. Open English WordNet (supporting lexical validation, not a family generator)

Project: https://github.com/globalwordnet/english-wordnet
Useful for lexical entries, senses, and semantic relations. WordNet synsets and semantic links are not equivalent to derivational word-family relationships. Use as a validation/enrichment source only where its license and data model fit.

### 5. UniMorph (supporting inflection, not the main derivational source)

Project: https://unimorph.github.io/
UniMorph provides lemma-to-inflected-form paradigms and standardized grammatical features. It can help distinguish inflected forms from derived lexemes, but it should not be treated as a comprehensive derivational-family database. Verify the English dataset's own license and exact coverage before use.

### 6. MorphoLex-EN (do not import into the app without a separate rights review)

The reviewed derivative resource explicitly excludes analyses originating only from MorphoLex-EN because of its non-commercial license. Boku's current goal is a personal offline tool, but avoid adding restrictive data until the user explicitly approves the implications and the original terms are checked.

## Proposed data model

Do not flatten all relationships into one undifferentiated family list. Preserve directed edges where the source provides them.

Suggested normalized relation record:
- `source_word`
- `target_word`
- `relation_type` (derivation, inflection, compound, variant, etc.)
- `morpheme`
- `morpheme_type` (prefix/suffix/infix/other, when supplied)
- `source_pos`
- `target_pos`
- `source_dataset`
- `source_record_id` (when available)
- `confidence` or `review_status`

Boku's UI may render connected forms as a family tree or network, but should not imply that every member derives directly from the displayed base if the source only establishes a chain of relations.

## Validation rules before import

1. Normalize case and Unicode consistently; preserve display spelling.
2. Deduplicate identical directed relations while retaining all provenance.
3. Distinguish inflection from derivation.
4. Do not connect words merely because they share letters or a common ending.
5. Check that each candidate target is a plausible English lexical item; flag proper nouns, abbreviations, archaic/rare forms, and spelling variants.
6. Preserve source POS and target POS. Do not invent POS labels.
7. Do not merge homographs or unrelated senses into a family without evidence.
8. Compare source relationships against the existing Boku vocabulary and family groups.
9. Keep family forms that are valid but absent from `vocabulary.json` in a review queue; do not silently create incomplete dictionary entries.
10. Validate JSON, referential integrity, family connectivity, offline cache coverage, and app performance before merging.

## Next actions

- [x] Inspect MorphyNet's English derivational file and exact format. The TSV has six columns and 225,131 English derivational rows; see MORPHYNET_PILOT_AUDIT.md.
- [x] Inspect CatVar's official data description and OSL-1.1 terms; hold the source outside public Boku outputs pending compatibility review.
- [x] Confirm BAWF V1 repository's declared CC BY 4.0 license and pin its inspected source snapshot; upstream MorphoLex/corpus provenance review remains open.
- [ ] Acquire and audit BAWF V1 files as a separate review-only source, preserving source rows, file hashes, field semantics, and licensing notices.
- [x] Build and inspect a targeted pilot slice touching separate, necessity, necessary, necessitate, unnecessary, and beauty family forms; see MORPHYNET_PILOT_AUDIT.md.
- [ ] Compare precision and coverage across sources before choosing an import strategy.
- [ ] Design a reproducible script and a provenance manifest before producing a large JSON update.

## Current decision

MorphyNet is confirmed as a viable primary candidate source for directed derivational edges: its English TSV contains 225,131 rows with source/target words, POS, morpheme, and prefix/suffix type. A targeted pilot found useful relations and also questionable/technical/archaic forms, so automated filtering and review are mandatory. See MORPHYNET_PILOT_AUDIT.md. CatVar is a promising complementary source, pending terms review. BAWF V2 is now identified as a newer project site and a recent peer-reviewed paper describes a roughly 378,000-word resource; the exact dataset license version and redistribution conditions still need confirmation. No external dataset has been copied into Boku's app data files.

## 2026-12-09: Large-scale candidate-family atlas and lookup index

The MorphyNet-backed directed graph now feeds a full review-only candidate-family atlas. It does not treat connected components as approved families and does not change Boku's app data.

- 14,155 POS-specific Boku anchor neighborhoods; 10,312 have at least one reachable descendant.
- 1,904 source-root candidate neighborhoods for non-Boku source-attested nodes with zero incoming within-cluster edges in this source snapshot. This is a starting-point heuristic, not a historical-root conclusion.
- 124,065 of 124,067 non-Boku source-attested nodes are reached by the union of Boku-anchor and source-root neighborhoods. The remaining two nodes, thinner#noun and thinning#noun, are isolated in a cycle/directionality review queue with known cycle edge IDs and warnings.
- 163 ambiguous-POS Boku anchors are preserved in the search index with candidate POS alternatives and no guessed family assignment.
- 3,803 clusters contain multiple Boku anchors. The overlap audit identifies 3,425 anchor pairs sharing descendants, with directional reachability preserved. Shared descendants are not used to merge clusters.
- The POS-preserving lookup index covers 138,385 lexical/ambiguous-POS records and 131,682 unique lemmas. Its edge index contains 129,157 directed candidate edges, all resolving to graph edges with source provenance.
- The compact array format is 135,694,573 bytes; gzip is 13,207,134 bytes, a 90.3% reduction. Automated integrity validation confirms complete node, neighborhood, edge, and source-registry references. All decisions remain pending and unapproved.

Latest successful workflow: https://github.com/Bukoooooo/Boku/actions/runs/48413541604
Artifact ID: 16339332747 (expires 2027-01-08).
Research branch: research/word-family-expansion-2026-12-09, 703 commits ahead of main and 0 behind. No production application paths changed.


## 2026-12-10: evidence-linked candidate index and morphology review

Workflow #727 completed successfully. The inventory reports 1,762 distinct affix labels, with 622 classified and 1,140 unclassified. The surface-alignment audit covers 129,521 source edge records, of which 3,531 remain attached to unclassified labels; source and inventory counts reconcile with zero mismatches.

Candidate lookup index v3 exports 138,385 POS-tagged nodes, 131,682 distinct lemmas, 16,059 anchor neighborhoods, and 129,157 directed edge records. All indexed edges retain source provenance. The audit now separates 140 ambiguous-POS placeholder nodes from true Boku anchors; zero genuine anchors are missing neighborhoods.

The compact browser/offline representation preserves the complete edge-validation payload, source registry, shared-node memberships, and human-decision state. Its JSON representation is 135,689,348 bytes and gzip is 13,204,275 bytes (90.3% reduction). This is a research artifact only, not a production app update.

Newly reviewed affix records remain pending at the edge level. No edge/family approvals or production vocabulary changes were made. Research branch only; main remains untouched.


## 2026-12-10: Linguabase source-membership provenance and BAWF/CatVar source assessment

- Workflow #871 completed successfully: https://github.com/Bukoooooo/Boku/actions/runs/48545859547. All 50 steps passed.
- Artifact SHA-256 matched GitHub's published digest. The pair export contains 3,884,862 undirected pair rows and preserves all 4,251,838 source-membership identities, original headword/relative orientation, source tier, source row ID, and relative position. Full TSV validation found zero duplicate identities, orientation mismatches, missing fields, miscounts, or decision-state violations. All memberships remain pending and unapproved.
- Verified `main` remains at `ad0a86952a79f423db6715e2969080c58b3453e8`; no application or production data was changed.
- Added `docs/BAWF_CATVAR_SOURCE_ASSESSMENT.md`. BAWF V1's repository README declares CC BY 4.0 and its source snapshot is pinned. Its AI-generated morphology and upstream MorphoLex/Wiktionary/corpus provenance remain validation and rights-review concerns. CatVar's official OSL-1.1 terms impose external-deployment and share-alike conditions, so CatVar is held outside public Boku outputs.


## 2026-12-10 | Boundary diagnostics and source-base research

- Workflow #885 (run ID 48581736286) and workflow #886 (run ID 48581790374) both completed successfully with **51/51 steps and zero failures**. The latest artifact is ID 16422872783 from [workflow #886](https://github.com/Bukoooooo/Boku/actions/runs/48581790374).
- The split-boundary review remains complete at **188/188 proposals documented**. The source-row audit reports 150 exact matches, 4 normalized matches, 18 POS-enrichment reviews, 16 generic-placeholder rows, zero substantive mismatches, and zero unverified rows. All 188 human decisions remain pending; there are zero edge approvals and zero production approvals.
- The placeholder diagnostic wording was corrected to distinguish a placeholder graph node from a claim that the written lemma is not a word. The regression test and full workflow passed.
- Independent inspection found **19 possible source-lemma/target concatenation patterns** and **16 generic prefix source placeholders** among the 40 P4 proposals. For 35 candidate remainders, 30 are attested in OEWN 2025. The diagnostic-only source-base audit preserves raw source rows and human decisions; it does not repair or approve anything.
- The three generic-placeholder exceptions require nontrivial morphology: heterodont uses hetero- + -odont, dioxin uses di- + oxygen + -in, and befezzed is be- + fezzed with fezzed from fez + -ed.
- A Wiktionary spot-check of all 30 P1 candidates found historical, coined, layered, analogical, contraction, and root-level relations. It corrected the preliminary classification of transportation → teleportation: the documented formation is tele- + transportation, so the diagnostic routes it as a coined/lexicalized form rather than a parallel formation. University → multiversity is also documented as multi- + university.
- The shape classifier now distinguishes POS evidence that merely needs review from an edge POS not supported by the WordNet cross-check. Neither label is a rejection. The new source-base anomaly report and tests are added on the research branch; the next CI run validates these changes.
- No source rows, human decisions, approvals, family memberships, production files, or main changes were made. All work remains isolated on research/word-family-expansion-2026-12-09.


## 2026-12-11 | P2 independent etymology spot-check

- Workflow #887 (run ID 48585987610) completed successfully: all 52 reported job steps completed and no step failed. Artifact ID 16426052095 was produced from commit 5f0fd7c16b2cdd0e494b9a66257637a02088a2ad.
- A focused P2 etymology addendum checks nine representative pairs: recruit → decruit, recruitment → decruitment, minibus → midibus, intelligence → extelligence, predict → retrodict, inclusion → transclusion, prototype → pretotype, antibody → nanobody, and inspection → adspection.
- Findings distinguish direct prefixal formations from prefix substitution, layered clipping/coinage, technical naming, and unresolved proposals. In particular, antibody → nanobody is not established as a direct morphological edge; specialist literature identifies nanobody as a coined technical term for a single-domain antibody fragment.
- The P2 review remains a sample, not a full decision pass. All 104 proposals remain pending. No approvals, rejections, family membership, production app files, or main changes were made.


## 2026-12-11 | P2 historical morphology follow-up

- Extended the P2 independent etymology sample from nine to thirteen documented cases.
- Historical dictionaries show that forth → afford is a historical relationship through Old English geforðian, not a direct modern prefixation edge. The form preserves an older root and a changed prefix/spelling history.
- The Dictionary of the Scots Language documents greet → begrutten through the Scots participial form grutten; historic dictionaries document sweat → forswat through the old past tense swat; Collins and historic dictionaries identify reputation → demirep as demi-reputation clipped/contracted.
- These findings motivate distinct relation labels for historical root connection, dialectal/participial derivation, inflected-base formation, and clipping/contraction. The eat → ort and dismemberment → rememberment examples remain unresolved in this pass.
- All 104 P2 proposals remain pending. No source edges, human decisions, approvals, family membership, learner-facing data, production files, or main branch changes were made.
 

## 2026-12-11 P2 word-formation follow-up

- Added three independently sourced P2 examples: teleportation → chronoportation (direct coined formation), universe → metaverse (meta- + (uni)verse clipping/coinage), and navigation → astrogation (blend).
- These cases reinforce that source-edge labels such as prefix cannot be accepted without checking the actual formation and segmentation. In particular, a target may contain a shortened portion of its proposed source, or be a blend rather than ordinary affixation.
- The P2 sample now documents 16 selected cases out of 104. It remains a spot-check, not complete adjudication. All 104 proposals remain pending; no source edges or human decisions were changed.


## 2026-12-11 P2 historical and contrastive follow-up

- Expanded the independent P2 sample from 16 to 20 selected cases: prejudice → postjudice, char → ajar, one → bedeen, and worth → beword.
- *Postjudice* is documented as post- + (pre)judice, a contrastive coined formation. *Ajar* is historically connected with *on char* (“on the turn”), while the OUP discussion notes uncertainty in the precise phonological path. *Beword* is an alteration of *beworth*, itself related to be- + *worth*, so the intermediate form matters. *Bedeen* has a proposed be- + *one* analysis, but the source explicitly calls its origin uncertain; it remains unresolved.
- These cases reinforce the need to distinguish direct coinage, historical phrase formation, spelling variants/intermediate forms, and uncertain etymology. All 104 P2 proposals remain pending; no source edge or human decision was changed.


## 2026-12-11 P2 technical and blend follow-up

- Expanded the independent P2 sample from 20 to 23 selected cases: broadcast → unicast, forecast → tricast, and entertainment → agritainment.
- *Unicast* is analysed as uni- + broadcast, with an early networking attestation in RFC 966. *Tricast* is sense-ambiguous: its betting sense is tri- + forecast, while its broadcasting sense is tri- + -cast from broadcast. *Agritainment* is a blend of agriculture + entertainment, not ordinary derivation from the whole word entertainment.
- These findings support sense-level parentage and a distinct blend relation type. All 104 P2 proposals remain pending; no source edges or human decisions were changed.


## 2026-12-11 P2 technical morphology follow-up

- Expanded the independent P2 sample from 23 to 27 selected cases: endocrine → synaptocrine, electrode → polytrode, genome → toponome, and borate → ammonioborite.
- Specialist literature and lexical sources document synapto- + endocrine for *synaptocrine* and poly- + electrode for *polytrode*. In contrast, *toponome* is built from Greek elements meaning place + law, not from *genome*. *Ammonioborite* is named for its ammonium/borate composition; this does not by itself prove direct derivation from the whole word *borate*.
- These cases reinforce separate treatment of technical derivation, independent classical-root formations, and composition-based naming. All 104 P2 proposals remain pending; no source edges or human decisions were changed.


## 2026-12-11 | Run #887 boundary-tier reconciliation and independent evidence coverage

- Reconciled the boundary proposal queue against the latest verified OEWN 2025 overlay from workflow #887 (run ID `48585987610`, artifact `16426052095`, input commit `5f0fd7c16b2cdd0e494b9a66257637a02088a2ad`; MorphyNet source SHA-256 `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`).
- Current 188-proposal partition: P1 30, P2 115, P3 14, P4 29. This supersedes the older run #871 P1/P2/P3/P4 split of 30/104/14/40.
- Completed individual independent etymology evidence notes for all P1 proposals (30/30), all P2 proposals (115/115), and all P3 proposals (14/14). This is 159/188 independent case notes; it is not 159 approvals.
- P4 current-tier documentation now covers all 29 proposals: 16 concatenated-source anomalies have individual candidate-base case studies; 11 generic-prefix source placeholders have individual target-structure case studies; and both remaining `twain` endpoint/POS cases have individual historical/POS notes.
- The P4 source-base audit from the older 40-case profile was reconciled against run #887. Of the former 40 P4 records, 11 now fall in P2 because one endpoint has exact-POS attestation: 3 concatenated-source anomalies, 5 generic-prefix placeholders, and 3 other historical rows.
- Latest source-row audit: 150 exact six-field MorphyNet row matches, 4 normalized matches, 18 POS-enrichment reviews, 16 generic-placeholder source rows, zero source-row field mismatches, and zero unverified proposals.
- The P2 and P3 evidence reports distinguish direct derivation from historical root connections, clipped/blended formations, calques, technical combining-form constructions, POS/inflection mismatches, and unresolved source anomalies. Source spelling, POS, and provenance are preserved; uncertain relationships remain pending.
- All 188 proposals remain pending. Approvals: 0. Rejections: 0. Exact directed OEWN derivation-pair corroborations: 0. Absence of an OEWN pair is not rejection evidence.
- No human decision ledger, source row, production family edge, learner-facing vocabulary, metadata, app file, or `main` branch was modified by this research work.
- Current reports:
  - `docs/P1_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md`
  - `docs/P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md`
  - `docs/P3_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md`
  - `docs/P3_P4_RUN_887_RECONCILIATION.md`
  - `docs/P4_SOURCE_BASE_CASE_STUDIES.md`
  - `docs/P4_GENERIC_PLACEHOLDER_CASE_STUDIES.md`
  - `docs/P4_TWAIN_POS_CASE_STUDIES.md`
- Next work: investigate upstream source-row recovery for the 16 generic-prefix placeholder records and 19 concatenated-source anomaly records, preserving the raw pinned TSV rows. Do not replace or approve reconstructed candidate bases without an explicit human decision.


## 2026-12-11 | Raw MorphyNet boundary-source row verification

- Retrieved the exact upstream `eng/eng.derivational.v1.tsv` lines from pinned MorphyNet commit `378144f64df58c78db5245af19d16a511ccecf3a` using the recorded row numbers.
- Verified all 16 generic-prefix placeholder rows. Their literal raw source lemma is `prefix`, source POS `N`; this is a generic placeholder token, not a lexical source lemma. The target forms and target POS codes were verified against the TSV. Five of these rows are P2 and eleven are current P4.
- Verified all 19 concatenated-source anomaly rows. Their raw source and target POS codes are `U/U`. Three rows fall in P2 (`electronantielectron → antielectron`, `showforeshow → foreshow`, `stayforestay → forestay`); sixteen remain in current P4. The target POS shown by the review overlay for some of these cases is a resolved node POS, not the original MorphyNet annotation.
- The exact raw TSV strings, row numbers, affix strings, relation type, and source POS codes are preserved in the updated case-study reports. No malformed source lemma was split, normalized, or replaced with a reconstructed candidate base.
- This upstream verification supports source-row integrity only. It does not prove that any proposed morphological relationship is correct.
- All 188 proposals remain pending; approvals 0, rejections 0. No human decisions, production families, learner-facing data, app files, or `main` changes.


## 2026-12-11 | P3 and P4 raw-row annotation verification

- Retrieved all 14 P3 source rows from the pinned MorphyNet TSV and checked the exact source spelling, target spelling, source POS, target POS, affix, and relation type against the independent P3 report.
- Preserved proper-name capitalization in the raw P3 rows: `Caucasus → Transcaucasia` and `Doppler → isodop`.
- Retrieved the two remaining P4 `twain` rows. Their raw POS codes are `J/U`: `twain → between` (row 799; `be` prefix) and `twain → atween` (row 38805; `a` prefix). The target POS remains unresolved in the source overlay; historical dictionaries identify prepositional use.
- P4 raw source evidence is now explicitly separated from resolved lexical-node POS: generic placeholder rows preserve `prefix`/N and target POS codes; concatenated-source anomaly rows preserve U/U even when an external lexical overlay resolves the target POS.
- No raw source row, POS annotation, human decision, or production family relationship was changed. All 188 proposals remain pending.


## 2026-12-11 | MorphyNet POS-enrichment interpretation audit

- Re-opened the actual run #887 artifact (`16426052095`) and inspected all 188 structured source-row audit records rather than relying only on the Markdown summary.
- Confirmed all 18 `pos_enrichment_review` statuses concern the target POS field in the review overlay. Their raw MorphyNet source rows retain `U/U`; the source POS remains unknown, while an external lexical overlay supplies a target POS.
- Separately identified the nineteenth concatenated-looking `roundaround → around` row (2790), which also retains raw `U/U` but is classified `exact_match` because neither POS field was enriched. This prevents conflating all 19 source-shape anomalies with the 18 POS-enrichment statuses.
- Added `docs/MORPHYNET_POS_ENRICHMENT_AUDIT.md` with all 18 exact rows, raw strings, raw POS codes, overlay target POS, and safe data-handling rules.
- Interpretation: POS enrichment is a provenance/annotation reconciliation status, not a linguistic verdict. Keep raw TSV POS and overlay POS in separate fields; do not use enrichment to validate or approve an edge.
- The run #887 source-row totals remain 150 exact matches, 4 normalized matches, 18 POS-enrichment reviews, 16 placeholder-endpoint unresolved statuses, zero substantive field mismatches, and zero unverified proposals. All 188 decisions remain pending; no approvals, rejections, source rows, production data, app files, or `main` changes.


## 2026-12-11 | Cross-tier proposal adjudication framework

- Reviewed the current P1/P2/P3/P4 boundary-review memos, the run #887 reconciliation, the directed graph schema, sense review, cycle review, and pipeline documentation to avoid duplicating or contradicting existing safeguards.
- Added `docs/CROSS_TIER_PROPOSAL_ADJUDICATION_FRAMEWORK.md` as a research protocol, not a decision ledger. It defines 12 relationship interpretation classes, evidence levels E0-E4, source-priority guidance, a required proposal dossier, six human review gates, and reporting controls.
- The framework explicitly separates source-row fidelity, lexical attestation, morphological formation, directional edge adjudication, family-boundary decisions, and learner-facing compilation.
- Existing evidence notes cover 30/30 P1, 115/115 P2, 14/14 P3, and 29/29 P4 proposals. This is 188/188 documented, not 188/188 adjudicated or approved.
- Next implementation task is a read-only classification sidecar based on proposal-level records, with tests preventing changes to raw source rows and human decision fields. No category totals will be inferred from examples.
- No proposal decisions, source rows, human decision ledger, production family data, learner-facing vocabulary, application files, or `main` branch were changed.

## 2026-12-11: Read-only boundary interpretation sidecar

- Reopened workflow #887 artifact `16426052095` and confirmed that the proposal, source-row audit, and relationship-shape diagnostics each contain 188 records keyed by edge ID.
- Added a deterministic sidecar generator that joins those three inputs by exact edge ID and rejects missing, duplicate, or mismatched ID sets.
- The sidecar retains the original source-row audit payload and source provenance as snapshots. It does not mutate source rows or include human-decision, approval, rejection, or production-approval fields.
- Primary classes are intentionally conservative: explicit placeholder/source-integrity problems route to `SOURCE_ANOMALY`; all remaining proposals stay `UNRESOLVED`. Existing shape diagnostics can suggest candidate review classes, but do not establish a linguistic conclusion.
- Evidence level remains `E0_UNRESOLVED` for every proposal in this first pass. This is deliberate: local notes and automated shape/POS hints are not substitutes for cited formation evidence establishing the exact direction and base.
- Added focused unit tests for read-only behavior, no decision-field leakage, source-row preservation, placeholder routing, and exact input-ID reconciliation.
- Integrated the script into the research workflow and artifact upload. Workflow run #1010 (ID `48678814885`) for the latest code/test revision remains queued; test and generated-output verification remain pending.
- No human decision ledger, production family edge, vocabulary, metadata, app runtime, or `main` branch was modified.

## 2026-12-11: Proposal-level research-note linkage

- Extended the interpretation sidecar to attach existing individual research notes from P1, P2, P3, and P4 to exact proposal pairs.
- Matching is by source lemma/POS and target lemma/POS. Where possible, the matcher uses the raw MorphyNet source-row snapshot, preserving literal placeholder and unknown-POS values; the target POS uses the proposal's recorded overlay annotation when the raw source POS is unresolved.
- Linked note records include the document path, line number, a concise table-row summary, and source URLs already recorded in the memo. The linker explicitly marks those URLs as not independently verified.
- This is note discovery/linkage only. It does not change the evidence level, accept the note's interpretation, change source rows, or modify human decision fields. Every proposal remains E0 until the exact formation and direction are independently supported.
- Added a unit test for exact pair matching and the unverified-link marker; repaired the test module import and fixture newline during code review.
- Updated the research workflow to pass the six P1/P2/P3/P4 note documents into the sidecar.
- CI run verification is pending; no output coverage count is claimed yet.


## 2026-12-11: Boundary interpretation sidecar CI validation

- Workflow #1017 (run ID `48683485845`, commit `393a4fbdbcb0dae0cd1067defd88fdf236573a34`) completed successfully: 53/53 steps, zero failed steps.
- Downloaded and inspected artifact `16474545393`. The generated `build/word-family-boundary-interpretation-sidecar.json` contains all 188 proposals and links 188/188 research-note records; zero proposals are unmatched.
- The sidecar classifies 19 proposals as `SOURCE_ANOMALY` and 169 as `UNRESOLVED`. All 188 remain `E0_UNRESOLVED`. This is diagnostic routing, not linguistic adjudication.
- Source-row audit statuses remain 150 exact matches, 4 normalized matches, 18 POS-enrichment reviews, and 16 placeholder-endpoint unresolved records; zero substantive field mismatches and zero unverified proposals. Preserve original POS codes and overlay annotations separately.
- Every linked note's recorded source URLs remain explicitly marked `source_links_independently_verified: false`. Note linkage confirms retrieval and pair matching, not that each cited page currently supports the claim.
- No approvals, rejections, production family edges, learner-facing vocabulary, application files, or `main` changes were created.

## 2026-12-11: Independent source verification of boundary anomalies, batch 1

- Reviewed all 19 proposal records routed as `SOURCE_ANOMALY` in the run #1017 sidecar against independent public references.
- Added `docs/INDEPENDENT_SOURCE_VERIFICATION_BOUNDARY_ANOMALIES_BATCH_1.md` with per-case URLs, evidence type, POS/direction caveats, and source-row status.
- 14 target formations/constituent analyses received direct external support, 2 received partial/historical support (until and between), and 2 were not independently checked (unisex and amain). The malformed `roundaround` source endpoint is an overlapping source-integrity flag; the target `around` formation itself is independently documented.
- Verified examples include heterodont as hetero- + -odont (combining forms), dioxin as chemical nomenclature, befezzed as a layered be- + fezzed construction, and separate noun/verb formations of forehold.
- The till/until record has a POS mismatch: the relevant constituent is prepositional, not the proposed noun. The twain/between record is a historical relationship through Old English `betweonum`, not a direct modern `twain` → `between` derivation.
- External references support target analyses but do not recover the missing generic MorphyNet `prefix` source lemma. No edge is approved or rejected. All 188 proposal evidence levels and all human decision fields remain unchanged.
- No raw source rows, production data, learner-facing vocabulary, application files, or `main` branch content were modified.

## 2026-12-11: MorphyNet literal source-field audit

- Scanned the public English derivational TSV (225,131 non-empty rows) and found 27 rows whose source-word field is literally `prefix`, spanning 26 target words.
- Separated 16 prefix-type rows with unrelated targets from 11 suffix-type rows where `prefix` can be a genuine lexical source (e.g. `prefix → prefixal`). This prevents a dangerous blanket cleanup rule.
- For the 16 affected boundary records, found 9 same-target/same-affix non-placeholder counterpart records for 8 targets: `asweat`, `petrodollar`, `unisex`, `revamp`, `outstrip`, `forehold` (noun and verb placeholder rows share one noun counterpart), `megadiverse`, and `amain`.
- Five counterpart records match target, affix, and both POS fields exactly (petrodollar, unisex, revamp, outstrip, forehold noun); two have source-POS differences (asweat, megadiverse); two have target-POS differences (amain, forehold verb). Counterpart rows are candidate evidence, not automatic corrections.
- Also found `round → around` alongside malformed `roundaround → around`, and `til → until` alongside `till → until`; these alternatives require separate historical/POS review.
- Added `docs/MORPHYNET_LITERAL_PREFIX_SOURCE_FIELD_AUDIT.md` with all counts, row numbers, field values, method, and decision safeguards.
- Updated the boundary anomaly report's follow-up tasks. No raw TSV, Boku source row, graph edge, decision ledger, approval/rejection, production data, learner-facing vocabulary, application file, or `main` branch content was changed.

## 2026-12-11: Follow-up verification of remaining placeholder targets

- Added `docs/MORPHYNET_PLACEHOLDER_TARGET_FORMATION_VERIFICATION_BATCH_2.md` with independent evidence for heterodont, bering, telenursing, unforget, dioxin, preformative, befezzed, unisex, amain, and the forehold verb.
- Resolved the two previously unchecked target analyses: Wiktionary supports `uni- + sex` for unisex and `a- + main` for the adverb amain. Unisex also has an exact TSV counterpart `sex → unisex` (row 206968). Amain's candidate counterpart `main → amain` is tagged N→V, while the placeholder record is N→R; preserve the POS mismatch and the separate Spanish-derived verb etymology.
- Additional formation distinctions: heterodont is hetero- + -odont (combining forms); dioxin is di- + oxy(gen) + -in (technical formation); befezzed is layered via immediate base *fezzed*; telenursing is a technical tele- + nursing construction.
- These sources verify target formation but do not fix the original MorphyNet source fields. All affected proposal edges remain pending.
- No source rows, family edges, decision fields, production vocabulary, application files, or `main` branch content were modified.


## 2026-12-11 | MorphyNet extraction and enrichment provenance review

- Added `docs/MORPHYNET_EXTRACTION_AND_ENRICHMENT_PROVENANCE_REVIEW.md` after reviewing the primary 2021 MorphyNet paper.
- Confirmed the documented pipeline separates Wiktionary morphology-template extraction from cross-lingual derivational enrichment. The paper reports a 25.6% overall increase in derivations from enrichment; English's reported increase is 3%.
- This means Boku must not assume every English TSV edge has a direct English Wiktionary template record. Per-row origin must be traced before assigning direct-extraction or enrichment provenance.
- The paper describes the derivational source word as the immediate source word. Preserve that field and its POS exactly; candidate stripping/reconstruction is not a source correction.
- Dataset-level manual precision (>98%, as stated in the paper abstract) is not an individual-edge guarantee and does not resolve known anomalous rows.
- Next: trace the 16 current P4 unknown-POS concatenation rows and 11 generic-prefix rows against exact Wiktionary revisions/templates and, where relevant, the cross-lingual enrichment path. Inspect WiktConv implementation/version if accessible.
- No raw source rows, POS fields, human decisions, family edges, learner-facing data, app files, or `main` content changed. All 188 proposals remain pending; approvals 0; rejections 0.


## 2026-12-11 | P4 five-counterpart formation verification

- Added `docs/MORPHYNET_P4_FIVE_COUNTERPART_FORMATION_VERIFICATION.md`.
- Independently checked five same-target/same-affix candidate counterparts: `dollar → petrodollar`, `sex → unisex`, `vamp → revamp`, `strip → outstrip`, and `hold → forehold` (nautical noun).
- Current dictionary evidence supports all five target formations. Important constraints: *outstrip* uses an obsolete sense of *strip*; *revamp* noun is layered from the verb; *forehold* noun and rare verb have distinct etymologies/POS; *petrodollar* uses technical combining form petro-.
- This is formation evidence, not generation-time provenance. No historical Wiktionary revisions or exact WiktConv template invocations recovered; all five remain `ORIGIN_UNRESOLVED`.
- No source TSV row, POS, proposal decision, family graph, learner-facing data, app file, or `main` changed. No approvals/rejections.


## 2026-12-11 | MorphyNet paper-method precision correction

- Rechecked the full paper PDF, Sections 3.1–3.3 and 5. The derivation-enrichment rule is explicit: infer a missing relation in language A only when source, target, and affix are cognate with an explicitly attested derivation in language B; CogNet provides cognate evidence.
- The paper's 3% English figure is the derivation-enrichment increase for English, not a claim that any particular anomalous row is enriched.
- Corrected evaluation detail: 1,000 records per language across five languages, half derivational; overall manual precision 98.9%, English 99.5%, range 98.2%–99.5%. This sample-level result is not row-level certification.
- Updated `docs/MORPHYNET_EXTRACTION_AND_ENRICHMENT_PROVENANCE_REVIEW.md` to include the exact mechanism, extraction from recurring Wiktionary markdown/HTML patterns, and accurate evaluation figures.
- WiktConv remains linked by the paper as the extraction tool, but code/version correspondence and row-level source provenance remain unverified.


## 2026-12-11 | MorphyNet English TSV upstream history audit

- Added `docs/MORPHYNET_ENGLISH_TSV_HISTORY_AUDIT.md` after inspecting the upstream GitHub path-specific commit history for `eng/eng.derivational.v1.tsv`.
- Verified the file was first added on 2021-08-05 (commit `b4293fb68c540644e3963f03a9f122d00bd00012`) and last modified on 2021-08-25 by the “coverage upgrade” commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` (50,394 additions; 11,542 deletions). The Boku-pinned 2023-04-02 commit changes the README, not this TSV; no later TSV edit appears in path history.
- Directly checked the `afferentbaroafferent → baroafferent` row at the pinned 2023 snapshot and the 2021-08-25 file commit. All six TSV fields match. This proves persistence across those snapshots, not the record's first appearance.
- Important: physical line numbers are not stable across the major 2021 file update. At line 181,953 the initial 2021-08-05 file has a different record, so same-line comparison cannot establish whether the anomaly existed before the coverage upgrade. A content-level full-file diff is required.
- The paper-cited WiktConv repository lookup at the author's GitHub namespace returned 404. Record only that the code/version was not verified at that endpoint, not that the tool never existed.
- No Wiktionary revision/template invocation or direct-extraction versus enrichment origin was recovered. Do not label the record as enriched based on the “coverage upgrade” commit message.
- No raw source row, POS, human decision, family edge, learner-facing data, app file, or `main` changed. All 188 proposals remain pending; approvals 0, rejections 0.


## 2026-12-11 | MorphyNet English TSV content-level comparison

- Added `docs/MORPHYNET_ENGLISH_TSV_CONTENT_DIFF_AUDIT.md` after fetching both complete TSV blobs by immutable commit URLs and comparing exact six-field line strings.
- Initial 2021-08-05 file: 186,279 physical lines, 186,089 distinct exact row strings (190 duplicate physical lines). Coverage-upgrade 2021-08-25 file: 225,131 physical lines, 225,131 distinct rows. Unique-row set difference: 39,042 revised-only records and 11,244 initial-only records. These are distinct-row set counts, not GitHub patch line counts.
- All 19/19 exact six-field concatenation-pattern anomaly records in the current audit are absent from the initial file and present in the 2021-08-25 coverage-upgrade file.
- Their plausible lexical-base counterparts mostly appear in the same upgrade: only exact `way → underway` N→N was already present in the initial file. Initial `electron → antielectron` was N→U, while the revised counterpart is N→N. Thus same-release counterpart records are not independent historical corroboration for these cases.
- Of the 16 current generic literal-`prefix` source records, 4 exact rows predate the upgrade (`asweat`, `dioxin`, `preformative`, `befezzed`); 12 first appear in the revised file (including both `forehold` POS rows).
- Target-specific comparison also exposed material POS/source shifts for `between`, `atween`, `anent`, `antielectron`, `forehold`, `telenursing`, `unforget`, `amain`, `palaeoheterodont`, and `aroundness`. Preserve as a separate POS-history review; do not auto-normalize.
- The commit establishes release-level appearance only. It does not prove cross-lingual enrichment for any particular row. No raw MorphyNet/Boku rows, POS, decisions, family edges, app files, or `main` changed. Approvals/rejections remain 0/0; all 188 proposals remain pending.


## 2026-12-11 | Successful workflow #1083 post-run audit and proposal reconciliation

- Workflow #1083 (run ID `48756297163`, source commit `299043b7b8cb9b09808a3a47daf2075166b174d2`) completed successfully; downloaded and inspected artifact `16509815774`.
- Current boundary proposal population is 195, not the 188 in the earlier #887 checkpoint. OEWN exact-POS endpoint profile is 30 both / 117 one / 48 neither; 19 proposals have placeholder endpoints; zero exact directed OEWN derivation-pair matches. All 195 remain pending and E0.
- The interpretation sidecar linked 188 proposals to existing notes and surfaced seven unmatched proposals. Added a dedicated evidence-routing memo at `docs/POST_RUN_1083_AUDIT_AND_NEW_BOUNDARY_PROPOSALS.md`, preserving exact proposed spellings/POS and distinguishing historical contractions, analogical formation, technical constituents, and unresolved cases. Preliminary source leads are not adjudications.
- Completed artifact-level checks: exploratory graph 6,936 clusters, 153 split components, 209 quarantined prefix edges; POS audit 13,370 flagged nodes and 56,134 flagged edges; named-family audit 31 families / 332 expected lemmas / 328 found / 4 absent, with 3 families spanning multiple clusters; anchor connectivity audit 715 pairs, 214 disconnected, 465 cuts <=3 edges; alternate directed paths found for 6 of 14 quarantined edges.
- The four missing expected forms are `disorganized`, `underdeveloped`, `redeveloped`, and `mismanaged`. These remain vocabulary/coverage investigation items, not automatic additions.
- The approved learner-facing graph remains empty (0 approved families, 0 accepted edges). The sidecar created 0 human adjudications and 0 production edges. No production vocabulary, metadata, app runtime, curated family data, or `main` branch changes.
- Next: create individual research notes for the seven unmatched proposals; verify the reason the proposal population expanded from 188 to 195; investigate the three multi-cluster named families and four missing expected forms; preserve all pending states.



## 2026-12-11 | Reconcile #887 to #1083 boundary proposal expansion

- Downloaded and compared both archived workflow artifacts. #1083 contains exactly the 188 #887 proposal IDs plus seven new IDs; no old proposal IDs were removed or replaced.
- Compared the pinned input commits: canonical `vocabulary.json` changed from blob `acb0213eaab82d2b19bbb50cd181eb8af1fd64ae` at the #887 input to `24748b12af356bd3e65ab2fd35c411a7eadcfecb` at the #1083 input. The generator uses this canonical file to anchor candidate components.
- Artifact candidate counts show Boku-anchored nodes increasing 9,181 → 10,299, selected source groups 5,841 → 6,743, split components 146 → 153, and boundary proposals 188 → 195. This accounts for the seven additional proposal IDs as coverage from the expanded canonical vocabulary, not new MorphyNet source rows.
- Updated the #1083 audit memo with this run-to-run reconciliation. No edge validity or approval is implied; all 195 remain pending and E0.



## 2026-12-11 | Historical formation evidence recovered for nim → withername

- Follow-up search located historic dictionary evidence for *withernam / withername*. Webster 1913, surfaced via Historic Dictionary, analyzes it as Old English `wiþernām`, with `wither` “against” + `nam` “a seizure,” from `niman` “to take.” A Wiktionary-derived Kaikki record traces the historical form through Old English `wiþernām` and Old Norse `viðrnam`, segmented as `wither- + nim`.
- This establishes a genuine historical etymological component connection, but not necessarily a direct contemporary English `nim#verb → withername#noun` derivation. The exact MorphyNet row remains `nim\twithername\tV\tN\twither\tprefix`; preserve V→N and do not rewrite the source record.
- Updated the #1083 seven-proposal audit memo. Recommended interpretation route: historical formation/shared etymological base, with POS-history caveat; still pending and no E-level or approval change entered.



## 2026-12-11 | Seven-proposal follow-up source classification

- Completed a second source pass on all seven proposals introduced by the expanded canonical vocabulary anchor set.
- `shall → chell` and `could → chud` are documented West Country historical contractions, not ordinary derivational formations; preserve raw target POS U for both.
- `enclave → exclave` has explicit historical dictionary evidence for formation by substituting `ex-` for `en-`, independently corroborated by Collins. Route as analogical/contrastive formation, not a routine productive prefix family link.
- `logia → eulogy` is explained by Greek `eu + -logia` through Latin/Greek borrowing; evidence supports a combining constituent, not English `logia` as immediate lexical parent.
- `nim → withername` has historical evidence for the `wither- + nim/nam` element relationship through Old Norse/Old English; the row's V→N annotation should not be read as proof of a direct modern English verb-to-noun edge.
- `perturbative → nonpertubative` has a dictionary-derived entry for the exact spelling and an explicit `non- + perturbative` analysis, but the target spelling is nonstandard relative to `nonperturbative`; preserve exact source form and seek independent lexical verification.
- `acridine → nitracrine` is supported as a technical chemical derivative/member of acridines by PubChem/ChEBI and peer-reviewed chemistry literature, but exact word-formation and learner-facing family status remain unresolved.
- Expanded the #1083 audit memo with sources and interpretation routes. No formal E-level change, human decision, production edge, or approval was entered; the sidecar remains E0/pending for all 195.



## 2026-12-11 | Named-family gap and cluster-boundary investigation

- Investigated all four forms absent from the 31-family audit and all three families spanning multiple exploratory clusters.
- `disorganized` is present in MorphyNet but sits in an unanchored component with `disorganize`; the pinned TSV has `disorganize → disorganized` (row 222936), but no `organize → disorganize` edge. Etymonline and Webster support the historical `dis-/dés- + organize/organiser` formation. Proposed route is `organize → disorganize → disorganized`, with the first edge independently sourced and still pending.
- `underdeveloped` is present as a source for `underdevelopedness` (row 76096), but is not connected to `develop` in MorphyNet. Etymonline defines its formation as `under +` the past participle of `develop`. Keep it distinct from `undeveloped`, which has its own MorphyNet edge `developed → undeveloped` (row 6417).
- `redeveloped` and `mismanaged` do not occur as exact endpoints in the pinned derivational TSV. Cambridge identifies `redeveloped` as past simple/past participle of `redevelop`; Dictionary.com identifies `mismanaged` as past tense/past participle of `mismanage`. These belong in inflection/conjugation data, not as new derivational edges.
- The `necessary` split is supported by distinct Latin borrowing histories for *necessary* and *necessity*; do not invent `necessary → necessity`.
- The `form` split reflects several historically distinct Latin/French borrowing and formation paths (formal, formation, transform, inform, conform, reform); do not merge all clusters by spelling/root similarity.
- The `develop` split reflects the missing inflectional bridge `develop → developed` before the MorphyNet prefix edge `developed → undeveloped`. This is expected when inflections are kept outside the derivational graph.
- Added `docs/NAMED_FAMILY_GAPS_AND_CLUSTER_BOUNDARY_AUDIT.md`. No seeds, source rows, decisions, graph edges, production data, or `main` changed.



## 2026-12-11 | Curated family-seed edge and POS audit

- Inspected `curated_edges()` and the graph exporter. The generator turns each curated `word-families.json` group into directed base-to-member `curated_seed` edges with unknown POS and no source rows; the exporter preserves them as `relation_kind: curated_seed`, not derivation.
- Artifact counts: 214 curated seed edges; all 214 source endpoints and 212 target endpoints have POS metadata; 83 pairs have exactly one POS for both endpoints; 111 pairs have at least one ambiguous/unavailable endpoint. A unique POS pair still does not prove direct derivation or direction.
- The named-family anchor edge-cut audit includes 119 placeholder curated-edge cases across 10 families, involving 32 unique curated seed edges and 28 unique unknown-POS nodes. These are not 119 MorphyNet source errors; they are untyped curated membership suggestions participating in exploratory connectivity.
- Added `docs/CURATED_FAMILY_SEED_EDGE_AND_POS_AUDIT.md`. Recommendation: keep curated memberships as a separate reviewable family-membership layer, and exclude them from claims about directed derivational paths. Preserve the existing curated list as a discovery source; do not auto-promote or delete it.
- No source rows, POS metadata, decisions, graph edges, production files, or `main` were modified.



## 2026-12-11 | Combining-form queue expansion and 11 new preliminary assessments

- Compared the 319-entry combining-form research ledger with the #1083 queue of 330 exact edge IDs. All 319 prior IDs remain; 11 new edge IDs were added.
- Researched the 11 new edges and appended source-linked preliminary assessments to `data/research/combining_form_edge_decisions.json`: 5 likely valid combining-form compounds and 6 requiring sense/layer review.
- The five direct candidates are `pathogenic → cytopathogenic`, `theism → monotheism`, `phoneme → morphophoneme`, `phonemic → morphophonemic`, and `phonemics → morphophonemics`.
- The six retained for sense review are `theist → monotheist`, `theistic → monotheistic`, `theism → polytheism`, `theist → polytheist`, `theistic → polytheistic`, and `gnostic → telegnostic`. Their dictionary etymologies indicate layered formation or competing historical segmentation rather than a straightforward immediate base-to-target edge.
- All 11 entries retain `human_decision=pending`, `edge_approved=false`, and `production_approved=false`. Total ledger is now 330 entries. Added `docs/COMBINING_FORM_NEW_EDGES_1083_ASSESSMENT.md`.
- Expected compiled preliminary counts after successful validation: 318 likely valid, 12 needs sense review, 0 pending; all 330 human decisions pending, 0 approved. Await workflow verification.



## 2026-12-11 | Classified-affix boundary review: 20 preassessment flags

- The #1083 classified-affix queue contains 12,693 edges; its research decision ledger was empty. Reviewed all 20 generated `likely_inflectional_or_non_derivational` flags and added evidence-linked preliminary assessments.
- 18 are confirmed as inflectional or grammatical forms: five adjective comparatives (`droller`, `honester`, `joyfuller`, `painfuller`, `saucier`), the past participle `forgiven`, ten negative contractions (`couldn't`, `didn't`, `doesn't`, `hadn't`, `hasn't`, `oughtn't`, `shan't`, `shouldn't`, `wasn't`, `wouldn't`), and archaic `shalt`.
- `hark → hearken` was re-routed to `needs_sense_review`: historical relation is supported, but direction/segmentation is uncertain.
- `abduce → abduct` was re-routed to `likely_wrong_analysis`: the target is likely a back-formation from `abduction`, not `abduce + -t`.
- `owe → ought` is an old past form of `owe`, now detached as a modal; retained as likely inflectional/non-derivational.
- Added 20 records to `data/research/classified_affix_edge_decisions.json`, all with human decisions pending, no edge approvals, and no production approvals. Added `docs/CLASSIFIED_AFFIX_20_BOUNDARY_CASES.md`.
- This creates a preliminary review sample only; the remaining 12,673 classified-affix edges are still pending unless already covered by future evidence work.



## 2026-12-11 | BAWF V1 field-semantics and evidence-independence audit

- Reviewed the live BAWF V1 column definitions and the 2026 published paper against the previously pinned repository snapshot.
- Clarified that BAWF's `Baseword`, GPT-coded word parts, `GPT_Root`, and estimated prefix/suffix fields are AI-assisted hypotheses; the classical-root fields are derived from Wiktionary etymology with LLM assistance.
- Identified a critical evidence-independence rule: BAWF's `ALTBASE_Batsuren et al _2021` field is explicitly an alternative-baseword source from MorphyNet. It cannot count as independent corroboration of a MorphyNet edge. BAWF's shared Wiktionary lineage also means some lexical/etymological comparisons may share upstream evidence.
- Confirmed BAWF's useful separate role: broad lexical discovery, frequency/familiarity prioritization, and learner-oriented metadata. Its 2026 paper reports approximately 378,000 wordforms and explicitly acknowledges errors/noise in AI-generated parses.
- Added `docs/BAWF_V1_FIELD_SEMANTICS_AND_EVIDENCE_INDEPENDENCE_AUDIT.md`. It records field roles, provenance dependencies, source limitations, and the redistribution gate.
- BAWF remains a review-only supplemental source. No BAWF rows were imported, no family edges or human decisions were created, and no production files or `main` branch were changed.


## 2026-12-11 | Multi-parent derivation audit from workflow #1116 artifact

- Downloaded and inspected artifact `16512966487` from workflow #1116 (`48765637984`). Graph generation and directed-graph export completed before the workflow was cancelled during the later Linguabase audit.
- Found 3,374 lexical nodes with multiple incoming relationship records: 2,765 have at least two distinct parent nodes; 609 are repeated incoming records from only one parent and are not true multi-parent targets. 77 targets have three or more incoming records.
- Exclusive structural partition of the 2,765 distinct-parent targets: 126 include a curated-seed edge; 525 share the same affix type and exact label across parents; 566 share affix type but differ in label; 1,548 have mixed affix types and/or relation kinds.
- Overlapping risk indicators: 2,061 have at least one review-required incoming edge; 2,133 have multiple POS transitions; 259 use an unknown-original-POS fallback. These are review flags, not error or approval counts.
- Added `docs/MULTI_PARENT_DERIVATION_AUDIT_1116.md`. It documents the revised counts, category method, representative patterns, WordCard data-model implications, and the workflow cancellation qualification.
- No human decisions, approvals, production graph, vocabulary, metadata, app runtime, or `main` changes. All relationships remain research-only.


## 2026-12-11 | Additional English morphology dataset reuse audit

- Reviewed CatVar 2.1, Linxie's English morpheme segmentation dataset, MorphoLex-en, E-CELEX, and the English Morpho-Semantic Database through their publisher or maintainer pages and the Universal Derivations resource catalogue.
- CatVar 2.1 contains 82,675 unique words in 51,972 clusters. It groups uninflected lexemes and POS variants, uses a mixture of lexical resources plus Porter-stemmer clustering, and carries Open Software License 1.1. The UDer-harmonized table reports 24,628 relations and 58,047 families; those counts are not interchangeable with raw CatVar cluster counts. Treat CatVar as a broad candidate-discovery and review source only, not as typed directed derivation edges.
- Linxie's dataset contains 8,740 segmentations and affix tables for 73 prefixes and 79 suffixes under CC BY-SA 3.0. The publisher explicitly says it derives from MorphyNet. It includes inflectional forms such as plural and participial examples, so it can be a segmentation/affix hint source but cannot independently corroborate MorphyNet relations.
- MorphoLex-en contains roughly 68,624 English words and morphological variables, but its repository LICENSE.md is CC BY-NC-SA 4.0. Do not place its data in a production dataset or learner-facing Boku distribution without a separately granted permission; it may be considered only for non-commercial research consistent with the licence.
- E-CELEX is listed by UDer as an English resource with roughly 52,447 lexemes and 9,319 relations, but the underlying CELEX data is governed by a CELEX Agreement. The UDer table's GPL-3.0 note is for scripts, not proof that the CELEX-derived dataset itself is freely redistributable. No import or redistribution without explicit rights verification.
- The English Morpho-Semantic Database in UDer is listed at 13,813 lexemes and 7,855 relations under CC BY-NC-SA 3.0, so it is not a production-ready commercial-use source.
- Overall decision: no new source is promoted to Boku production. Linguabase CC0 remains the best low-friction discovery input; MorphyNet remains the main typed derivational source, with WordNet/OEWN and independent dictionary/etymology evidence used for verification. Preserve source lineage so derived resources do not count as independent corroboration.
- Sources: https://clipdemos.umiacs.umd.edu/catvar/ ; https://github.com/nizarhabash1/catvar ; https://ufal.mff.cuni.cz/universal-derivations ; https://ling.fixie.tools/morphology/data ; https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md ; https://catalog.ldc.upenn.edu/LDC96L14 ; https://lukyjanek.github.io/publications/2018-techrep-dermorpho.pdf


- Additional licensing boundary noted: the repository root currently has no `LICENSE` file. `THIRD_PARTY_NOTICES.md` covers selected third-party sources but does not declare a licence for Boku's own code or data. No overall licence or compatibility with reciprocal/share-alike datasets is assumed; the project owner must decide separately.


- Workflow #1131 first exposed malformed `unresolved_questions` values; seven records were normalized to string lists without dropping their question text. The subsequent endpoint-tuple attempt was superseded by binding the `could → chud` preassessment to exact proposal ID `edge:ebb87fb75f95eba9799f`, because the proposal review layer uses target POS `verb` while the raw MorphyNet target POS code remains `U`. The note now keys `could#verb → chud#verb`; raw POS codes and the source row remain unchanged. `shall → chell` remains `unknown`. Regression tests cover schema validation and exact proposal-ID binding.


## 2026-12-11 | Syllable/POS data provenance and licence audit

- CMUdict has its own BSD 3-Clause licence and an upstream acknowledgement request. The pysyllables MIT licence applies to its package/code but does not replace CMUdict's underlying data licence. Corrected `THIRD_PARTY_NOTICES.md` to retain both sources and require the CMUdict notice in distributions containing derived syllable counts.
- The syllpos README says its wordlists are taken from the Brown Corpus; its MIT LICENSE describes the code but does not separately license those corpus-derived wordlists. NLTK's Brown package metadata says non-commercial use only, and the Brown Corpus manual restricts corpus printouts to bona fide non-profit research and requires permission for commercial public use.
- Current Boku `word-metadata.json` declares WordNet 3.1 and manual tagging as POS sources, and no standalone syllpos/Brown wordlist directory exists. Brown is therefore treated as legacy/unverified provenance, not a confirmed current production dependency. No Brown data was imported or changed.
- Added `docs/THIRD_PARTY_DATA_PROVENANCE_AND_LICENSE_REVIEW.md` and corrected the Brown wording in `THIRD_PARTY_NOTICES.md`. No application data or `main` branch changed.
- Sources: https://github.com/cmusphinx/cmudict/blob/master/LICENSE ; https://github.com/voberoi/pysyllables ; https://github.com/mewo2/syllpos ; https://github.com/nltk/nltk_data/blob/gh-pages/packages/corpora/brown.xml ; https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM

- Confirmed the WordNet 3.1/3.0 label distinction: moos/wordnet-db packages WordNet 3.1 data while its bundled Princeton licence file is titled WordNet Release 3.0. Kept the database version and licence-document version explicit in the notices.

- Recorded a CMUdict reproducibility gap: current word-metadata.json names the source but does not pin its exact revision/checksum. Future syllable-count regeneration must use a pinned CMUdict commit and preserve manually estimated values; no current metadata was regenerated.

- Traced Boku's dictionary-definition source chain: `nightblade9/simple-english-dictionary` repackages `tusharlock10/Dictionary`; the latter's generator uses NLTK WordNet synsets. NLTK's corpus manifest identifies WordNet 3.0. Added the Princeton WordNet 3.0 provenance to the notices, distinct from WordNet 3.1 POS metadata; exact NLTK corpus snapshot remains unpinned.
- Added explicit CC BY 3.0 attribution for the Google Books Ngram-derived frequency list (david47k compilation, Ngram dataset 20120701, 1950-2012). No vocabulary or definition data were changed.

- Clarified the separate Princeton copyright notices: WordNet 3.0 dictionary definitions use the 2006 copyright line; WordNet 3.1 POS data also require the 2011 copyright line, with the same Princeton permission terms.


- Completed a reproducible syllable-count alignment against pinned pysyllables snapshot e1950ac306975f5d197bca7ad5ed9b0c680b0fb2 / blob bc56e6c7bcdf9d642fe0db789b68e67e257fea07: 10,187 of 10,191 shared words match exactly; 64 absent words are all flagged estimates. The two unflagged differences (our, ours) have valid one-syllable alternate CMUdict pronunciations; two other differences are already flagged estimates. No syllable values changed.
- Traced pysyllables to CMUdict 0.7b via Alexir/CMUdict; its download script uses an unpinned master URL. Recorded the audited CMUdict file commit 042e84a2afdae37ab91723dd552dc52aa5616a28 and corrected the notice link. The exact original import revision remains unknown.


## 2026-12-11 | Boundary preassessment evidence-level calibration

- Audited all five records labelled E4 against the adjudication framework's requirement for independent corroboration of the exact directional formation.
- Downgraded `atwind → betwynde` and `university → multiversity` from E4 to E3. For the first, Word.ws is adapted from Wiktionary and the separate Anglo-Saxon source attests the source form, not the target formation. For the second, Collins explicitly gives multi- + university, while Cambridge independently documents coinage/context but does not independently establish the morphological base analysis.
- Retained E4 for `aby`, `borophene`, and `besprenge`, where the cited historical/technical sources provide independent corroboration of the formation or model relation.
- Added `docs/BOUNDARY_PREASSESSMENT_EVIDENCE_LEVEL_CALIBRATION.md`. All 71 records remain provisional; human decisions and production approvals remain unchanged.


## 2026-12-11 | Boundary interpretation taxonomy alignment

- Reconciled the structured-preassessment validator with the 13 primary interpretation classes in the review framework. Added validator support for `COMBINING_FORM` and `CLIPPING_OR_BACKFORMATION`, and documented `UNRELATED_OR_FALSE` as distinct from `UNRESOLVED` (absence of evidence is not evidence of unrelatedness).
- Reclassified the existing `logia → eulogy` preassessment as `COMBINING_FORM`, because the relation is through the Greek constituent `-logia`, not the standalone English noun as an immediate base. Reclassified `co-ed`, `teleportation`, `pretotype`, `demirep`, and `metaverse` under `CLIPPING_OR_BACKFORMATION` to reflect their documented shortening/clipping pathways.
- Updated the framework to distinguish its historical #887 188-proposal baseline from the expanded #1083 population of 195. Added a regression test requiring the validator's class vocabulary to match the framework.
- All 71 structured preassessments remain provisional. No human decision, approval, rejection, production edge, vocabulary entry, metadata, or `main` change was created.


## 2026-12-11 | Missing syllable metadata coverage audit

- Compared all 10,865 vocabulary words against word-metadata.json, pinned pysyllables snapshot e1950ac306975f5d197bca7ad5ed9b0c680b0fb2 (blob bc56e6c7bcdf9d642fe0db789b68e67e257fea07), and CMUdict 0.7b snapshot 042e84a2afdae37ab91723dd552dc52aa5616a28 (blob 7efeb18b5bd77083f7b0db67f9133f3fbac453eb).
- 9,698 vocabulary words have syllable metadata; 1,167 are missing it. Of the missing words, 991 have pysyllables counts: 983 are unambiguous across all CMUdict pronunciation variants, and 8 have different syllable counts across variants. 176 are absent from both sources and need manual pronunciation research.
- Existing values: 9,649 exact matches, 45 estimated entries absent from source (already flagged), 2 estimated overrides, and 2 valid one-syllable alternate pronunciations (our/ours). No syllable counts changed.
- Added a reproducible research audit script, tests, pinned-source workflow downloads, and a coverage report. All proposed counts remain unapproved and production metadata is unchanged.


- Resolved the sole unmatched boundary-note link in the #1138 sidecar audit: `could → chud` has raw MorphyNet POS codes `V/U`, while the proposal review layer assigns the target POS `verb`. Bound its preassessment by exact proposal ID, recorded both raw POS codes separately, and aligned the note's pair label with the review-layer endpoint POS. The raw source row remains unchanged.


## 2026-12-11 | External morphology dataset reuse audit

- Reviewed Fixie's 8,740-word English morpheme segmentation lexicon. It derives from MorphyNet, includes inflectional forms (for example, `teachers = teach + -er + -s`), lacks per-word directed family relations/POS, and does not expose per-record confidence. Recommended review-only use for segmentation and affix-glossary cross-checks, never as independent edge evidence or automatic family import. Its stated licence is CC BY-SA 3.0 with attribution and share-alike conditions.
- Verified MorphoLex-EN's repository licence is CC BY-NC-SA 4.0. Although its paper describes morphological variables for 68,624 English words, its non-commercial restriction makes it unsuitable for commercial Boku redistribution. Fixie states it excludes analyses sourced only from MorphoLex-EN.
- Added `docs/EXTERNAL_ENGLISH_MORPHOLOGY_DATASET_REUSE_AUDIT.md`. No data or production metadata changed.


- Audited CatVar 2.1 as a potential English cross-POS family source. Pinned `catvar21.signed` blob `7d3c11b6e71425a35a1fba555595931ff334eedc` at commit `849925e11458ee59c77175759a21d023698d2255`: 51,972 clusters, 82,675 unique word/POS lexemes, and 13,368 non-singleton clusters. It overlaps 10,458 of Boku's 10,865 vocabulary spellings; 3,853 clusters contain at least two Boku words. CatVar is cluster-based, direction-neutral, and mixes older sources (WordNet 1.6, Brown, ENGLEX, NOMLEX, LDOCE, LCS and Porter clustering), so it is candidate discovery only.
- CatVar's OSL-1.1 includes copyleft and external-deployment conditions; its underlying source-rights chain also needs review. No CatVar data was imported or copied into Boku. Added this decision to the external morphology dataset reuse audit.


- Reviewed E-CELEX as an English derivational benchmark based on CELEX 2.5. The 2018 resource review reports approximately 43,650 lemmas, 56,245 relations, and 10,535 families; CELEX covers derivational/compositional structure and inflectional paradigms. The LDC user agreement restricts CELEX to research use and prohibits copying or redistribution outside the research group. Classified as research-only, not a Boku production source. Clarified that the Stuttgart DErivCELEX page describes the German resource, not E-CELEX.


- Refined MorphyNet provenance calibration: the paper's 3% English enrichment is an increase over its 2021 snapshot (Table 3: 200,365 derivational entries), not the percentage of rows in the later pinned TSV. The Boku-pinned repository README reports 225,131 English derivational forms; the English TSV was changed in 2021-08-25 commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` (“coverage upgrade on English derivations”; 50,394 additions, 11,542 deletions). The current TSV has no per-row extraction/enrichment origin or CogNet evidence fields, so exact enriched rows cannot be identified from it. The paper's WiktConv extractor URL is currently inaccessible. Updated `docs/MORPHYNET_EXTRACTION_AND_ENRICHMENT_PROVENANCE_REVIEW.md` to prevent applying the historical 3% rate to the current file.

- Confirmed the repository root currently has no `LICENSE` file. Boku's project-level licensing remains unspecified; do not import or redistribute adapted CC BY-SA or OSL-licensed morphology datasets until the intended project licence and compatibility are deliberately resolved.

- Reviewed the full Linguabase-to-OEWN pair-level sense-relation join from workflow #1138 (artifact run ID `48768808551`): 3,884,862 undirected pairs; 17,415 exact OEWN sense-relation pair matches; 12,090 pairs with derivational evidence; 3,882 pertainym; 60 participle; 6,302 other sense-relation evidence. OEWN derivational rows split exactly 21,780 A→B and 21,780 B→A; 11,836 pairs have both directions and zero pairs have only one direction. This confirms OEWN corroborates relatedness but cannot orient parent/base versus derived word. No human or production approvals.


- Verified the full corrected boundary-preassessment stage in workflow [#1165](https://github.com/Bukoooooo/Boku/actions/runs/48791014585): 61/61 workflow steps passed, all 195 proposals received linked research notes, 71 structured preassessments were applied, and no human adjudications or production edges were created.


## 2026-12-12 | Necessary-family lexical and POS spot check

- Added `docs/NECESSARY_FAMILY_LEXICAL_SPOT_CHECK_2026-12-12.md` with source-led checks of `necessitous`, `necessitously`, and `unnecessariness`, plus a renewed check of `necessitate`.
- Confirmed `necessitous` is an adjective and Collins explicitly lists `necessitously` as its adverb; preserve the French `nécessiteux` history and do not overstate a modern English suffix analysis.
- Confirmed `unnecessariness` is a noun derived from `unnecessary`, with historical dictionary attestations (1755–1860) and contemporary published usage. Its rarity and absence from OEWN remain separate inclusion considerations.
- Oxford and Etymonline trace `necessitate` through Medieval Latin `necessitatus/necessitare` from Latin `necessitas`; this does not establish direct English derivation from the English noun `necessity`. Keep the MorphyNet edge as a source-attested candidate pending human review.
- No vocabulary entries, POS metadata, family edges, approvals, or production data were changed. `main` remains untouched.


## 2026-12-12 | Beauty/happy family lexical and morphology follow-up

- Added `docs/BEAUTY_HAPPY_LEXICAL_AND_MORPHOLOGY_FOLLOWUP_2026-12-12.md` covering the unresolved immediate base of `beautification` and the alternative parses of `unhappily`.
- Confirmed `beautiful` is analyzed as `beauty + -ful`, and `beautify` as `beauty + -fy`; Collins lists `beautification` as a derived form of the verb `beautify`.
- Preserved the source conflict for `beautification`: Etymonline gives `beauty + -fication`, while Wiktionary gives `beautify + -ication`. These are competing immediate-base hypotheses, not two approved parent edges.
- Confirmed `unhappily` is an adverb with two source-attested parses: `un- + happily` and `unhappy + -ly`. Both are retained without selecting one.
- Documented WordCard implications and a limitation: exact current Boku vocabulary/POS rows still require inspection against the pinned dataset before any inclusion or graph decision.
- No vocabulary rows, POS metadata, family edges, approvals, production data, or `main` changes.


## 2026-12-12 | Create-family sense and direction audit

- Added `docs/CREATE_FAMILY_RECREATE_RECREATION_PROCREATE_SENSE_AUDIT_2026-12-12.md`.
- Distinguished the two `recreate` verb senses: “create anew” (English `re- + create`) versus “refresh/restore” (historical Latin `recreatus/recreare` pathway).
- Distinguished the ordinary leisure/refreshment noun `recreation` (borrowed through Old French/Latin) from the “re-creation” sense meaning creating anew; do not make the leisure noun a straightforward English derivative of the “make again” verb.
- Preserved both documented formation possibilities for `procreate`: back-formation from `procreation` or borrowing/formation through Latin `procreatus/procreare`. No direct English parent edge was approved.
- All findings remain research-only; exact Boku raw lexical/POS rows remain a separate validation requirement. No vocabulary, POS, graph, approval, production, or `main` changes.


## 2026-12-12 | Different-family lexical/POS follow-up

- Added `docs/DIFFERENT_FAMILY_LEXICAL_POS_FOLLOWUP_2026-12-12.md`.
- Verified `differently` is an adverb formed from adjective `different + -ly`; historical dictionaries also describe it as “from different.”
- Confirmed `differentiated` has both verb-form use (past tense/past participle of `differentiate`) and independently lexicalized adjective uses, including biological specialization and “clearly different.”
- Confirmed Oxford explicitly labels `undifferentiated` as an adjective. Preserve its lexicalized adjective sense and the prefixal relation to the differentiated participial/adjectival form; do not draw a direct untyped edge from `different`.
- Public lexical/POS evidence is verified; exact current Boku raw lexical rows still require the pinned-dataset check before changes. No data, graph, approval, production, or `main` changes.


## 2026-12-12 | Educate-family lexical/POS follow-up

- Added `docs/EDUCATE_FAMILY_LEXICAL_POS_FOLLOWUP_2026-12-12.md`.
- Verified `educationally` is an adverb with immediate base `educational`, not directly `education`.
- Verified `re-educate` is a verb formed with English `re- + educate`; Collins explicitly identifies `re-education` as derived from `re-educate`, while Wiktionary also records a compositional `re- + education` analysis. Preserve the immediate-base candidate and alternative decomposition separately.
- Verified Oxford labels `uneducated` as an adjective; preserve its lexicalized adjective sense and participial use without inventing an `uneducate` verb.
- Public POS/morphology evidence is verified; exact Boku raw lexical rows still require dataset alignment before any changes. No data, graph, approvals, production, or `main` changes.


## 2026-12-12 | Lexical/POS spot-check reconciliation with active Boku dataset

- Reconciled five existing lexical/POS spot-check notes (employ/decide/move; govern/organize; learn; play/work; use) against the exact `vocabulary.json` and `word-metadata.json` snapshot on the research branch.
- Audited 65 unique spellings: 14 are present in active vocabulary and all 14 have POS metadata; 51 are absent from active vocabulary and none has a POS metadata record in this snapshot.
- Added `docs/LEXICAL_POS_SPOT_CHECK_BOKU_DATASET_RECONCILIATION_2026-12-12.md` with per-lemma active-vocabulary status and exact Boku POS labels. This distinguishes external lexical evidence from actual dictionary inclusion and prevents absent forms from being treated as searchable WordCard entries.
- Retained all immediate-base and sense ambiguities from the source notes; no candidate was imported, no family edge or human decision was approved, and no production data or `main` was changed.


## 2026-12-12 | Nation-family lexical/POS spot-check

- Added `docs/NATION_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `multinationally`, `nationalistic`, `internationalist`, and `denationalization`.
- Verified the immediate-base chains `multinational + -ly`, `nationalist + -ic`, and `international + -ist`; retained adjective/noun distinctions for `internationalist`.
- Preserved the competing `denationalization` analyses (`de- + nationalization` versus the noun related to `denationalize`) and the historical French pathway rather than selecting an unsupported single edge.
- Cross-checked all four against the Boku lexical coverage snapshot: all are absent from active vocabulary and POS metadata, with human decisions still pending. No words, POS records, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Value-family lexical/POS spot-check

- Added `docs/VALUE_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `valuably`, `evaluator`, and `invaluable`.
- Confirmed `valuably` is based on `valuable#adjective` and `evaluator` is an agent noun based on `evaluate#verb`; kept evaluate's back-formation/borrowing history separate.
- Preserved the two historical/sense analyses of `invaluable`: the older positive “beyond value” formation and the later negative “without value” formation.
- Cross-checked the Boku coverage snapshot: all three target forms are absent from active vocabulary and POS metadata; `valuable#adjective/noun`, `evaluate#verb`, and `valuation#noun` are present. No words, POS records, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Communicate / develop / manage lexical/POS spot-check

- Added `docs/COMMUNICATE_DEVELOP_MANAGE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `communicatively`, `telecommunicate`, `telecommunicator`, `developmentally`, and `managerially`.
- Confirmed adjective-mediated immediate bases for `communicatively`, `developmentally`, and `managerially`; confirmed `telecommunicate` as `tele- + communicate` and `telecommunicator` as `tele- + communicator`.
- Kept the borrowed/compositional history of `telecommunication` separate from the English verb and preserved the two telecommunicator senses.
- All five targets are absent from active Boku vocabulary and POS metadata in the coverage snapshot. No entries, POS records, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Connect / produce lexical/POS spot-check

- Added `docs/CONNECT_PRODUCE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `connectable`, `reconnection`, and `reproducible`.
- Confirmed `connectable` as `connect + -able`, `reconnection` as `re- + connection` (distinct from `reconnect = re- + connect`), and `reproducible` as `reproduce + -ible` with adjective and noun uses.
- Preserved the separate spellings/analyses `connectible` and `reproduceable` rather than normalizing suffix variants.
- All three targets are absent from active Boku vocabulary and POS metadata in the coverage snapshot; `reproduce#verb` is present. No words, POS records, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Read / write / run lexical/POS spot-check

- Added `docs/READ_WRITE_RUN_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `readably`, `unread`, `underwriting`, `runny`, and `underrun`.
- Confirmed `readably` is based on `readable#adjective`; preserved the three POS uses and sense/pronunciation distinctions for `unread`; separated the inflectional verb form and financial noun uses of `underwriting` and retained the historical Old English pathway of `underwrite`.
- Confirmed `runny` as `run + -y` and `underrun` as `under- + run`, preserving their multiple senses and irregular verb forms.
- All five targets are absent from active Boku vocabulary and POS metadata in the coverage snapshot. No words, POS records, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Form-family lexical/POS spot-check

- Added `docs/FORM_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `formality`, `formalization`, and `transformative`.
- Preserved competing French-borrowing versus transparent `formal + -ity` analyses for `formality`; confirmed `formalization` as `formal + -ization`; retained the Latin/Medieval Latin history and synchronic `transform + -ative` analysis for `transformative`.
- Reconciled Boku status: `formality#noun`, `formal#adjective/noun`, and `transform#verb` are present; `formalization` and `transformative` are absent from active vocabulary and POS metadata. No entries, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Beauty / happy / create / differ / educate lexical/POS spot-check

- Added `docs/BEAUTY_HAPPY_CREATE_DIFFER_EDUCATE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `beautification`, `unhappily`, `recreate`, `recreation`, `procreate`, `differently`, `differentiated`, `educationally`, and `reeducation`.
- Preserved competing immediate-base analyses for `beautification` and `unhappily`; split the two homographic senses/histories of `recreate` and `recreation`; retained the Latin borrowing history for `procreate`.
- Confirmed Boku has `differently#adverb` and `differentiated#adjective`; the other checked forms, including `reeducation` and `re-education`, are absent from active vocabulary and POS metadata. No entries, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Lexical/POS validation progress handoff

- Added `docs/LEXICAL_POS_VALIDATION_PROGRESS_2026-12-12.md` as a durable index of targeted spot-check batches and remaining work.
- The handoff records the completed priority-family checks, the 65-spelling dataset reconciliation (14 present with POS metadata; 51 absent), and the next row-level coverage tasks.
- It explicitly preserves the pending-human-decision boundary, keeps all source-attested-but-absent words out of active Boku, and reiterates that `main` and production data remain untouched.


## 2026-12-12 | Full named and curated lexical coverage revalidation

- Added `docs/FULL_NAMED_AND_CURATED_LEXICAL_COVERAGE_REVALIDATION_2026-12-12.md` after independently recomputing all 31 named-family groups and all 40 curated groups against the active vocabulary and metadata.
- Reconfirmed 332/332 named lemmas (148 present, 184 absent), 254/254 curated lemmas (188 present, 66 absent), and 483 unique combined spellings (261 active, 222 absent).
- Reconfirmed five metadata-only words in the 483-word union (`differ`, `rely`, `wonderful`, `knowledge`, `knowledgeable`); zero active union words lack metadata; the full metadata file has 557 metadata-only entries; only two morphology records are marked verified.
- Compared all 483 joined rows to the existing machine audit, including family membership, active status, metadata presence, and exact POS labels: **zero differences**. No vocabulary, metadata, graph, approvals, production data, or `main` changes.


## 2026-12-12 | Produce-family reproductive lexical/POS spot-check

- Added `docs/PRODUCE_FAMILY_REPRODUCTIVE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `reproductive`, `reproductively`, `reproduction`, `reproductible`, `reproducibility`, `reproducible`, and `reproduceable`.
- Preserved the two immediate-base analyses for `reproduction` (re- + production versus noun of action from reproduce), the adjective/adverb chain `reproductive → reproductively`, and the distinct `reproductible` / `reproduceable` analyses.
- Exact Boku lookup: `reproduction#noun` and `reproduce#verb` are present; the other checked forms are absent from active vocabulary and POS metadata. Updated the lexical validation handoff to close this targeted follow-up. No entries, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Necessary-family exact dataset reconciliation

- Extended `docs/NECESSARY_FAMILY_LEXICAL_SPOT_CHECK_2026-12-12.md` with exact active-vocabulary/POS lookups for all eight seed lemmas plus `necessitousness`.
- Confirmed `necessary#adjective/noun`, `necessarily#adverb`, `unnecessary#adjective`, and `necessity#noun` are active; `necessitate`, `necessitous`, `necessitously`, `unnecessariness`, and `necessitousness` are absent from active vocabulary and POS metadata.
- Preserved the warning that shared Latin `necessitas` does not establish a modern direct English `necessity → necessitate` edge. Updated the lexical validation handoff. No words, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Act / separate / possible active-dataset POS reconciliation

- Added `docs/ACT_SEPARATE_POSSIBLE_ACTIVE_DATASET_POS_RECONCILIATION_2026-12-12.md` covering all 24 expected seed lemmas in the three families.
- Confirmed `act` 8/8 and `separate` 8/8 active; `possible` 4/8 active. Combined, 20 entries are present and all 20 have POS metadata; the four absent possible-family forms have no metadata-only records.
- Updated the validation handoff. Family presence does not approve any direct derivational edge; no words, POS records, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Participial form POS/sense reconciliation

- Added `docs/PARTICIPIAL_FORMS_POS_SENSE_RECONCILIATION_2026-12-12.md` for `educated`, `differentiated`, `unread`, `underwritten`, and `recreated`.
- Confirmed `educated` is active with adjective+verb POS; `differentiated` is active with adjective POS only, while the external lexical entry also lists its verb-form use; `unread`, `underwritten`, and `recreated` are absent from active vocabulary and metadata.
- Updated the durable validation handoff to record completion of the 483-word full coverage revalidation and the targeted participial check. No POS records, vocabulary, graph edges, approvals, production data, or `main` changes.


## 2026-12-12 | Word-level morphology annotation coverage and validation contract

- Added `docs/BOKU_WORD_MORPHOLOGY_ANNOTATION_COVERAGE_AND_VALIDATION_CONTRACT_2026-12-12.md` after scanning all `word-metadata.json` entries.
- Found exactly two morphology objects (`beautiful` and `beautifully`), both marked verified; checked all segment offsets against exact spellings and confirmed the layered adjective-to-adverb sequence.
- Documented why visual spelling chunks, morphological segmentation, derivational edges, family membership, and inflection must remain separate. Proposed a schema/validator/test sequence before expanding annotations.
- Updated `docs/LEXICAL_POS_VALIDATION_PROGRESS_2026-12-12.md`. No metadata, vocabulary, edges, approvals, production data, website branch, or `main` changes.


## 2026-12-12 | Nation-family remaining lexical/POS spot-check

- Added `docs/NATION_FAMILY_MULTINATIONAL_NATIONALISTIC_INTERNATIONALIST_DENATIONALIZATION_SPOT_CHECK_2026-12-12.md` for `multinationally`, `nationalistic`, `internationalist`, and `denationalization`.
- Preserved the layered immediate-base chains (`multinational → multinationally`; `national → nationalist → nationalistic`; `international → internationalist`) and the `de- + nationalization` / French-borrowed `denationalize` histories.
- Exact Boku lookup: `nation#noun`, `national#adjective/noun`, `nationalist#adjective/noun`, and `international#adjective/noun` are present; all four target forms are absent from active vocabulary and POS metadata. Updated the named-family coverage note and lexical validation handoff. No vocabulary, metadata, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Value-family valuably/evaluator lexical/POS follow-up

- Added `docs/VALUE_FAMILY_VALUABLY_EVALUATOR_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `valuably` and `evaluator`, with the immediate-base and history checks for `valuable`, `evaluate`, and `evaluation`.
- Confirmed `valuably = valuable + -ly` (adverb) and `evaluator = evaluate + -or` (agent noun). Preserved the back-formation/borrowing ambiguity in `evaluate` relative to `evaluation`.
- Exact Boku lookup: `valuable#adjective/noun`, `evaluate#verb`, and `evaluation#noun` are active; `valuably` and `evaluator` are absent from active vocabulary and POS metadata. No words, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Employ-family employable/employability/reemployment follow-up

- Added `docs/EMPLOY_FAMILY_EMPLOYABLE_EMPLOYABILITY_REEMPLOYMENT_SPOT_CHECK_2026-12-12.md` for `employable`, `employability`, `reemployment`, and `re-employment`.
- Confirmed `employable = employ + -able`, `employability = employable + -ity`, and `reemployment = re- + employment`; retained the hyphenated spelling as an orthographic variant. Kept `employer`, `employee`, and `employment` as sibling formations, not a chain.
- Exact Boku lookup: `employment#noun`, `employer#noun`, and `employee#noun` are active; `employ`, `employable`, `employability`, `reemployment`, and `re-employment` are absent from active vocabulary and POS metadata. This flags a missing active base-card issue without authorizing an import. No data, edges, approvals, production, or `main` changes.


## 2026-12-12 | Decide-family decisional/adverb/noun derivative follow-up

- Added `docs/DECIDE_FAMILY_DECISIONAL_ADVERB_NOUN_DERIVATIVES_SPOT_CHECK_2026-12-12.md` for `decisional`, `decisively`, and `decisiveness`.
- Confirmed `decisional = decision + -al`, `decisively = decisive + -ly`, and `decisiveness = decisive + -ness`; retained the historical borrowing/learned-formation distinction for `decision` and `decisive`.
- Exact Boku lookup: `decide#verb`, `decision#noun`, `decisive#adjective`, `decisively#adverb`, and `decidedly#adverb` are active; `decisional`, `decisiveness`, and `indecision` are absent. No words, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Produce-family reproductive derivatives lexical/POS follow-up

- Added `docs/PRODUCE_REPRODUCTIVE_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` to complete the five-form produce-family follow-up for `reproductive`, `reproductively`, `reproduction`, `reproductible`, and `reproducibility`.
- Preserved the source conflict for `reproductive` (`reproduce + -ive` versus `re- + productive`), the specialized noun sense, and the immediate-base chain `reproductive → reproductively`.
- Confirmed `reproduction` as a noun of action from `reproduce`; retained `reproductible = reproduction + -able` separately from `reproduceable = reproduce + -able`, and `reproducibility = reproducible + -ity`.
- Exact active-file lookup: `reproduction#noun` and `reproduce#verb` are present; `reproductive`, `reproductively`, `reproductible`, `reproducibility`, and `reproducible` are absent from active vocabulary and POS metadata.
- Updated `docs/LEXICAL_POS_VALIDATION_PROGRESS_2026-12-12.md`. All findings remain research-only; no vocabulary, metadata, family edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Decide / move remaining lexical/POS gaps

- Added `docs/DECIDE_MOVE_REMAINING_LEXICAL_POS_GAPS_SPOT_CHECK_2026-12-12.md` to close three open source checks: `decisional`, `indecisively`, and `remover`.
- Confirmed `decisional` is an adjective from `decision + -al`; `indecisively` is an adverb from `indecisive + -ly`; and `remover` is a noun from `remove + -er`. Preserved the POS/sense distinction between decisional and decisive and the multiple person/thing senses of remover.
- Exact active-file lookup: all three target spellings are absent from Boku vocabulary and POS metadata; `decision#noun` and `remove#verb` are present, while `indecisive` is absent.
- Updated the lexical/POS validation progress index. No words, metadata, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Separate-family curated derivatives lexical/POS follow-up

- Added `docs/SEPARATE_CURATED_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for twelve curated forms: `separateness`, `separableness`, `separably`, `separability`, `separatism`, `separatist`, `separatistic`, `separationist`, `separationism`, `separatrix`, `separative`, and `separatively`.
- Exact Boku lookup confirms all twelve are active and all twelve have POS metadata. This is lexical coverage only, not edge approval.
- Clarified the separate branches `separate → separatist → separatistic` and `separation → separationist/separationism`; retained `separatrix` and `separative` as historical borrowings and kept the immediate segmentation of `separability` provisional.
- Updated the lexical/POS progress index. No application data, POS records, family memberships, graph edges, approvals, or `main` changes.


## 2026-12-12 | Possible-family remaining derivatives lexical/POS follow-up

- Added `docs/POSSIBLE_FAMILY_REMAINING_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` for `impossibly`, `impossibility`, `possibleness`, and `impossibleness`.
- Confirmed `impossibly` as an adverb from `impossible + -ly`; `impossibleness` as a noun from `impossible + -ness`; and preserved the French/Latin borrowing ambiguity alongside the surface English analysis of `impossibility`.
- Historic dictionary evidence establishes `possibleness` as a noun, but its earliest cited etymologies point to Latin/French forms rather than a clearly demonstrated modern English `possible + -ness` coinage.
- Exact Boku lookup: all four targets are absent from active vocabulary and POS metadata; `possible#adjective/noun`, `impossible#adjective/noun`, and `possibility#noun` are active.
- Updated the lexical/POS validation progress index. No words, metadata, edges, approvals, production data, or `main` changes.


## 2026-12-12 | Entrepreneur curated-family lexical/POS audit

- Added `docs/ENTREPRENEUR_FAMILY_CURATED_LEXICAL_POS_AUDIT_2026-12-12.md` for the five curated forms and the externally attested variant `entrepreneurism`.
- Verified the immediate-base structure: `entrepreneur#noun → entrepreneurial#adj → entrepreneurially#adv`; `entrepreneurial#adj → entrepreneurialism#noun`; and the separate `entrepreneur#noun → entrepreneurship#noun` suffixal branch.
- Exact Boku lookup: all five curated spellings are active with POS metadata. `entrepreneurism` is absent from active vocabulary and metadata and is not automatically added to the curated group.
- Updated the lexical/POS progress index. No vocabulary, POS metadata, family memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12 | Hope curated-family lexical/POS audit

- Added `docs/HOPE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for the five curated forms and the related nouns `hopefulness` and `hopelessness`.
- Confirmed the noun-selected chain `hope#noun → hopeful#adj → hopefully#adv` and the separate chain `hope#noun → hopeless#adj → hopelessly#adv`. Morphological selection evidence rules out using the homophonous verb sense as the direct base of *hopeful*.
- Exact Boku lookup: `hope#noun/verb`, `hopefully#adv`, and `hopeless#adj` are present. `hopeful`, `hopelessly`, `hopefulness`, and `hopelessness` are absent from active vocabulary and POS metadata.
- Updated the lexical/POS progress index. No vocabulary, POS metadata, curated membership, graph edges, approvals, production data, or `main` changes.


## 2026-12-12 | Kind curated-family lexical/POS audit

- Added `docs/KIND_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for curated forms `kind`, `kindly`, `kindness`, `unkind`, and related `kindliness`, `unkindly`, `unkindness`.
- Preserved POS/sense distinctions: *kind* adjective vs noun; *kindly* adjective vs adverb; *kindness* from the adjective sense; and *kindliness* as a distinct noun from *kindly*.
- Recorded the affix-selection order `un- + kind#adjective → unkind#adjective → unkindness#noun`, and the historically layered analysis of *unkindly*.
- Exact Boku lookup: `kind`, `kindly`, and `kindness` are active with POS metadata; `unkind`, `kindliness`, `unkindly`, and `unkindness` are absent from active vocabulary and POS metadata.
- Updated the lexical/POS progress index. No vocabulary, POS metadata, curated membership, graph edges, approvals, production data, or `main` changes.


## 2026-12-12 | Perform curated-family lexical/POS audit

- Added `docs/PERFORM_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for curated forms `perform`, `performance`, `performer`, and `performing`, plus related derivative candidates.
- Confirmed `performance` as a derived noun from `perform + -ance`, distinct from inflectional/gerund `performing`; `performer` is an agent noun. Preserved the Anglo-French/Old French borrowing history of *perform* rather than forcing an English `per- + form` analysis.
- Exact Boku lookup: `perform#verb` and `performance#noun` are active; `performer` and `performing` are absent. Related candidates `performable`, `performability`, `performative`, `outperform`, and `underperform` are also absent.
- Updated the lexical/POS progress index. No vocabulary, POS metadata, curated membership, graph edges, approvals, production data, or `main` changes.


## 2026-12-12 | Inform curated-family lexical/POS audit

- Added `docs/INFORM_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for the six curated forms and related forms including `informant`, `informational`, `misinform`, and participial forms.
- Preserved the Old French/Latin borrowing history of `inform`; distinguished the historical learned formation of `information` and `informative` from straightforward modern English suffixation; confirmed `misinformation = mis- + information` and `uninformed = un- + informed`.
- Reconciled exact active Boku files: `inform#verb`, `information#noun`, and `informed#adjective/verb` are active; `uninformed` and `misinformation` are absent. Related forms were separately checked; no absent word is recommended for automatic import.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, curated membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Predict curated-family lexical/POS audit

- Added `docs/PREDICT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for the six curated forms and related derivatives.
- Preserved the chronology that `prediction` predates the English verb `predict`; Etymonline treats `predict` as a possible back-formation from `prediction` or a Latin-based form. Kept `predictable → predictably` and `unpredictable → unpredictably` as layered chains, and kept `predicted` / `predicting` inflectional.
- Exact active Boku lookup: `predict#verb`, `prediction#noun`, `predictable#adjective`, and `unpredictable#adjective` are present; `predictably` and `unpredictably` are absent. Related forms were separately checked.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, curated membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Responsible curated-family lexical/POS audit

- Added `docs/RESPONSIBLE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for the five curated forms and the related noun `irresponsibility`.
- Preserved the French/Latin borrowing history of `responsible`; confirmed `responsibility = responsible + -ity`, `irresponsible = ir- + responsible`, and `irresponsibility = irresponsible + -ity`. Kept both adverbs as adjective-based `-ly` formations.
- Exact active Boku lookup: `responsible#adjective`, `responsibility#noun`, and `irresponsible#adjective` are present; `responsibly`, `irresponsibly`, and `irresponsibility` are absent.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, curated membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Succeed curated-family lexical/POS audit

- Added `docs/SUCCEED_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for all seven curated forms and related forms.
- Preserved the Latin `succedere / successus` history; distinguished the borrowed formations `successor`, `succession`, and `successive` from direct modern English derivation; mapped `successful → successfully` and `unsuccessful → unsuccessfully` as adjective-to-adverb chains.
- Exact active Boku lookup: six of seven curated forms are present; `unsuccessfully` is absent. `succession#noun` is active, `succeeding#adjective/verb` is active, and `successive`, `successively`, `successlessness`, and `succeeded` are absent.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, curated membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Vary curated-family lexical/POS audit

- Added `docs/VARY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for all seven curated forms and related lexical forms.
- Preserved shared Latin `varius / variare` history while distinguishing borrowings (`variety`, `various`, `variation`, `variance`, `variant`) from direct English derivation; confirmed `variability = variable + -ity` and `variously = various + -ly`.
- Exact active Boku lookup: six of seven curated forms are present; `various` is absent. Related `variance` and `variant` are active; `variously`, `variably`, `variate`, `invariant`, `invariance`, and `varies` are absent; `varying` is active as adjective/verb.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, curated membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Wonder curated-family lexical/POS audit

- Added `docs/WONDER_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` for the four curated forms and related variants.
- Preserved noun/verb POS distinctions, Old English `wonder + -ful`, `wonderment = wonder (verb) + -ment`, and the mixed/uncertain history of `wondrous`; treated `wonderous` as a spelling variant.
- Exact active Boku lookup: only `wonder` is an active dictionary entry among the four curated forms. `wonderful` has adjective metadata but no active vocabulary row; `wonderfully` and `wonderment` have neither active rows nor POS metadata.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, curated membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Science / strong / train family audits

- Added `docs/SCIENCE_STRONG_TRAIN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering three families and targeted derivatives beyond the named-family seed ledger.
- Preserved French/Latin borrowing history for `science` and `scientific`, competing analyses for `scientist`, same-root rather than direct suffixal relation between `strong` and `strength`, `strengthen = strength + -en`, and the `trainer` agent / `trainee` recipient contrast.
- Reconciled exact active vocabulary and POS metadata for the checked spellings; active entries all have POS metadata. Missing forms remain research-only candidates.
- Updated lexical/POS validation handoff. No vocabulary, metadata, family membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Friend / comfort curated-family lexical/POS audit

- Added `docs/FRIEND_COMFORT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering ten curated spellings across two families.
- Preserved `friendly` as an adjective formed with adjectival `-ly`; mapped `friendliness` from `friendly` and `unfriendly` from `un- + friendly`; treated `comfortable` as an Anglo-French borrowing and kept `comfortably` / `uncomfortably` adjective-based adverbs.
- Exact active Boku lookup: seven of ten curated forms are active, all with POS metadata. `friendliness`, `unfriendly`, and `uncomfortably` are absent.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, family membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Accept / apply curated-family lexical/POS audit

- Added `docs/ACCEPT_APPLY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering ten curated spellings across two families.
- Preserved French/Latin borrowing paths for `accept`, `acceptable`, `acceptance`, `apply`, `application`, and `applicant`; kept `unacceptable = un- + acceptable` and `inapplicable = in- + applicable` as immediate-base chains.
- Exact active Boku lookup: eight of ten curated forms are present, all with POS metadata. `unacceptably` and `inapplicable` are absent.
- Updated the lexical/POS validation handoff. No vocabulary, metadata, family membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Appear / believe / explain / rely family audits

- Added `docs/APPEAR_BELIEVE_EXPLAIN_RELY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering four curated families and their immediate-base relationships.
- Preserved *appearance* and *explanation* as borrowed learned formations; *belief* as a historically distinct noun with spelling influenced by *believe*; and `reliable → reliably / reliability` plus `reliable → unreliable → unreliability` derivation chains.
- Exact active Boku reconciliation: all active rows have POS metadata. `rely` has verb metadata but no active vocabulary row; all other absent spellings remain inactive candidates.
- Updated lexical/POS validation handoff. No vocabulary, metadata, family membership, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12: Know family lexical/POS audit

Added `docs/KNOW_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Audited the curated *know* family and related forms against etymological evidence and exact Boku vocabulary/metadata records. Key boundary decisions: *knowledge* has an obscure second element and must not be mechanically parsed as *know + -ledge*; modern *knowledgeable* is analyzed from *knowledge + -able* while preserving its earlier obsolete sense; *known* is primarily a participle/inflection; *unknowable* is layered from *knowable*; and *unknowingly* is associated with *unknowing*. Active vocabulary rows: *know*, *known*. Metadata-only: *knowledge* (noun), *knowledgeable* (adjective). No production data or `main` changes.


## 2026-12-12: Govern family lexical/POS audit

Added `docs/GOVERN_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation confirms all five curated forms (*govern*, *government*, *governor*, *governmental*, *governing*) are active and have POS metadata. Historical boundaries preserve *government* and *governor* as Old French/Latin borrowings, not assumed modern English *-ment* / *-or* derivatives; *governmental* is a clear *government + -al* formation. Participles remain separate from derivation. No production data or `main` changes.


## 2026-12-12: Write family lexical/POS audit

Added `docs/WRITE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation finds *write*, *writer*, *writing*, and *written* active with POS metadata; *rewrite* and *rewriting* are absent. Research distinguishes the inherited verb, historical agent noun, lexicalized verbal noun, participial inflection, and *re- + write* derivative. No production data or `main` changes.


## 2026-12-12: Read family lexical/POS audit

Added `docs/READ_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation finds *read*, *reader*, and *reading* active with POS metadata; *readable*, *unreadable*, and *reread* are absent. Research preserves noun/verb distinctions, historical formation of *reader*, lexicalized noun *reading*, and transparent derivational pathways for *readable*, *unreadable*, *readability*, *reread*, and *misread*. No production data or `main` changes.


## 2026-12-12: Separate family lexical/POS audit

Added `docs/SEPARATE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation finds all eight curated spellings (*separate*, *separately*, *separation*, *separable*, *inseparable*, *inseparably*, *separability*, *inseparability*) active with POS metadata. Research preserves historical Latin/Old French borrowing paths and separates English suffix formations from inherited or borrowed forms. No production data or `main` changes.


## 2026-12-12: Necessary family lexical/POS audit

Added `docs/NECESSARY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation finds *necessary*, *necessarily*, *unnecessary*, and *necessity* active with POS metadata; *necessitate*, *necessitous*, *necessitously*, and *unnecessariness* are absent. Research distinguishes Latin/French borrowings from modern English suffix and prefix formations, and keeps inflections separate. No production data or `main` changes.


## 2026-12-12: Act family lexical/POS audit

Added `docs/ACT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. All eight seed spellings are active in Boku with POS metadata. Research distinguishes historical borrowing/cognate relationships from modern English derivation and records the transparent `active → actively` and `active → activate → activation` paths. The existing `action` record's narrow legal-action gloss is flagged for later sense review. No production data or `main` changes.


## 2026-12-12: Happy family lexical/POS audit

Added `docs/HAPPY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation finds four of six seed spellings active with POS metadata; `unhappily` and `unhappiness` are absent. The note distinguishes English derivation from inflection, preserves competing immediate-base analyses for `unhappily`, and flags the historical `unhap` caveat for `unhappy`. No production data or `main` changes.


## 2026-12-12: Beauty family lexical/POS audit

Added `docs/BEAUTY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Exact Boku reconciliation finds `beauty`, `beautiful`, and `beautifully` active with POS metadata; `beautify`, `beautification`, `beautician`, and `beauteous` are absent. The report validates the existing `-ful` and `-ly` morphology offsets, keeps the adverb's immediate base as `beautiful`, and preserves competing `beautification` analyses. No production data or `main` changes.


## 2026-12-12: Different family lexical/POS audit

Added `docs/DIFFERENT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Eight of thirteen seed forms have active vocabulary rows. The `differ#verb` POS metadata entry has no matching active vocabulary row and is flagged for separate data-integrity review. The report preserves historical borrowing paths and identifies transparent English derivatives without approving graph edges or changing production data.


## 2026-12-12: Create family lexical/POS audit

Added `docs/CREATE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Six of fifteen seed forms are active with POS metadata. The report preserves the borrowing history of `create`, `creation`, and `creator`, identifies the English `creative` and `creativity` branch, and carefully separates `recreate` "create anew" from `recreation` "refreshment/leisure". Active `recreational` is noted as lacking its immediate base in the active seed set. No production data or `main` changes.


## 2026-12-12: Educate family lexical/POS audit

Added `docs/EDUCATE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Four of thirteen seed forms are active with POS metadata; nine are absent. Research separates historical French/Latin borrowings (`education`, `educator`) from transparent English derivatives and records the `education → educational → educationally` chain, the participial adjective `uneducated`, and the `mis-`/`re-` branches. No production data or `main` changes.


## 2026-12-12: Nation family lexical/POS audit

Added `docs/NATION_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Six of fifteen seed forms are active with POS metadata. The report distinguishes the historical Old French/Latin borrowing `nation`, the `national` derivative branch, Bentham's `international` coinage, and the `nationalize` / `denationalize` branches. POS and sense distinctions are retained; no production data or `main` changes.


## 2026-12-12: Connect family lexical/POS audit

Added `docs/CONNECT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Six of fifteen unique forms are active with POS metadata. The report distinguishes the Latin/Old French history of `connect` and `connection` from English suffixal and prefixal formations, preserves `connective → connectivity`, and keeps participles separate from lexicalized adjectives. No production data or `main` changes.


## 2026-12-12: Value family lexical/POS audit

Added `docs/VALUE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Four of fourteen unique forms are active with POS metadata. Research preserves the French origin of `valuation`, the back-formation possibility for `devalue`, and the distinct historical senses of `invaluable`. It also flags normalization of hyphenated variants and records the active `devaluation` noun despite the absence of `devalue`. No production data or `main` changes.


## 2026-12-12: Employ family lexical/POS audit

Added `docs/EMPLOY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Six of fifteen forms are active with POS metadata, but the core verb `employ` is absent. The report documents the Old French/Latin borrowing, English derivations, French-modelled `employee`, and separate `unemployed` / `unemployment` / `underemployment` pathways. The missing base is flagged for a dedicated integrity check, not automatically repaired. No production data or `main` changes.


## 2026-12-12 | Move-family lexical/POS audit

- Added `docs/MOVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering twenty spellings, exact active-vocabulary/POS reconciliation, and source-backed immediate-base distinctions.
- Active forms: `move` (noun/verb), `movement` (noun), `moved` (adjective/verb), `moving` (adjective/noun/verb), `remove` (noun/verb), `removal` (noun), and `removed` (adjective/verb). All seven have POS metadata.
- Preserved historical borrowing for `movement`, `movable`, and `remove`; documented modern analyses for `movability`, `removable`, `immovable` derivatives, `unmovable` derivatives, and `removalist`. `remover` remains pending direct lexical/POS confirmation.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Form-family lexical/POS audit

- Added `docs/FORM_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with exact Boku presence/POS checks for thirty spellings.
- Twenty forms are active and all twenty have POS metadata; ten are absent from both active vocabulary and metadata.
- Preserved French/Latin borrowing boundaries and separated productive English derivatives, participial forms, and the distinct `reformation` / `re-formation` spellings. `formalization` and `transformative` remain direct-source follow-up candidates.
- No vocabulary, metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Communicate-family lexical/POS audit

- Added `docs/COMMUNICATE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with twenty exact vocabulary/POS checks and source-led formation distinctions.
- Active: `communicate` (verb), `communication` (noun), `communicative` (adjective); all have POS metadata. Seventeen checked forms are absent from both active vocabulary and metadata.
- Preserved the historical French/Latin borrowings and separated them from English derivatives `communicatively` and `communicativeness`, and prefixal `telecommunicate`. `communicator` retains competing historical/reanalysis accounts; `telecommunicator` and other unsupported candidates remain pending.
- No vocabulary, metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Manage-family lexical/POS audit

- Added `docs/MANAGE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with twenty-one exact vocabulary/POS checks and source-led immediate-base distinctions.
- Active: `manage` (verb), `management` (noun), `managerial` (adjective); all have POS metadata. Eighteen checked spellings are absent from both active vocabulary and metadata.
- Preserved the layered manager/managerial and manageable/manageability branches, distinguished `mismanagement` from `mismanage`, and flagged active `managerial` with absent immediate-base candidate `manager`.
- No vocabulary, metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Develop-family lexical/POS audit

- Added `docs/DEVELOP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with seventeen exact vocabulary/POS checks and source-led immediate-base distinctions.
- Six forms are active, all with POS metadata; eleven are absent from both active vocabulary and metadata.
- Preserved the noun-based `development → developmental → developmentally` branch, the distinct verb `redevelop` and noun `redevelopment` branches, and the separate participial forms `undeveloped` / `underdeveloped`.
- No vocabulary, metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Play-family lexical/POS audit

- Added `docs/PLAY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with fourteen exact vocabulary/POS checks and source-led immediate-base distinctions.
- Active: `play` (noun/verb), `player` (noun), `playing` (noun/verb), and `played` (adjective/verb); all have POS metadata. Ten are absent from both active vocabulary and metadata.
- Preserved the noun-based `play → playful` branch, verb-based `play → playable/player/replay` branch, competing `playability` analyses, and compound `playmate`.
- No vocabulary, metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Work-family lexical/POS audit

- Added `docs/WORK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with twenty-six exact vocabulary/POS checks and source-led immediate-base distinctions.
- Active: `work` (noun/verb), `worker` (noun), `workplace` (noun), `working` (adjective/noun/verb), and `workshop` (noun); all have POS metadata. Twenty-one are absent from both active vocabulary and metadata.
- Preserved the direct `work + -ability` analysis of `workability`, the `un- + workability` path for `unworkability`, and the distinctions among compounds, blends, prefixal forms, and inflections.
- No vocabulary, metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12 | Think-family lexical/POS audit

- Added `docs/THINK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 25 spellings in the think/thought family.
- Exact active Boku lookup: `think`, `thought`, `thinking`, and `thoughtful` are active, all with POS metadata; 21 checked forms are absent from vocabulary and metadata.
- Preserved the irregular `thought` verb/noun distinction, layered `thoughtful` / `thoughtless` derivatives, prefixal `rethink` / `overthink`, participial and compound distinctions, and excluded a direct modern `think → thank` edge.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.
 

## 2026-12-12 | Come-family lexical/POS audit

- Added `docs/COME_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 30 spellings.
- Seven active vocabulary entries were confirmed, all with POS metadata. `coming` and `comely` have metadata only; 21 checked forms are absent from both vocabulary and metadata.
- Preserved irregular `came/overcame`, participial distinctions, historical compounds and phrase-derived formations, and the historical `wilcuma` formation of `welcome`. `comely` is excluded from direct come-family links.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.
 

## 2026-12-12 | Make-family lexical/POS audit

- Added `docs/MAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 23 lexical spellings/variants.
- Five active entries (`make`, `made`, `making`, `maker`, `makeup`) were confirmed, all with POS metadata; 18 are absent from vocabulary and metadata.
- Preserved irregular `made`, participial/gerund `making`, agentive `maker`, prefixal `remake/unmake`, phrase-derived compounds, and orthographic variants.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.
 

## 2026-12-12 | Take-family lexical/POS audit

- Added `docs/TAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 41 spellings.
- Six active entries were confirmed, all with POS metadata; `forsake` has metadata only and no active vocabulary row.
- Preserved irregular `take/took/taken` and compound-verb inflections, `partake` back-formation, phrase-derived compounds, and the separate history of `forsake`.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.
 

## 2026-12-12 | Get-family lexical/POS audit

- Added `docs/GET_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 32 spellings and expressions.
- Four active vocabulary entries were found: `get` and `forget` (family members), plus unrelated controls `target` and `together`; all have POS metadata. 28 checked forms are absent from both vocabulary and metadata.
- Preserved Old English cognate-compound histories for `beget` and `forget`, irregular strong-verb inflections, layered forget derivatives, and phrase-derived noun boundaries.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.
 

## 2026-12-12 | Give-family lexical/POS audit

- Added `docs/GIVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 29 spellings/variants.
- Seven active entries were confirmed, all with POS metadata; 22 checked forms are absent from vocabulary and metadata.
- Preserved irregular give/forgive inflections, inherited `forgive`, layered `forgiveness`, specialized `misgive → misgiving`, and the historical gift relationship with noun-to-verb conversion.
- No vocabulary, metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.


## 2026-12-12: Stand / understand / withstand lexical and POS audit

Added `docs/STAND_UNDERSTAND_WITHSTAND_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 44 unique spellings against the branch dataset: 10 active with POS metadata, 34 absent; `withstand` is metadata-only (verb). Research separates inflection from derivation, documents the inherited compounds `understand` and `withstand`, records uncertainty around the semantic history of `under-` in `understand`, treats `standard` as etymologically disputed rather than a settled English derivative of `stand`, and classifies `stance` as a borrowing ultimately cognate with `stand`. No production data, graph edges, approvals, or `main` changes.


## 2026-12-12: Hold / behold / withhold / uphold lexical and POS audit

Added `docs/HOLD_BEHOLD_WITHHOLD_UPHOLD_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 49 unique spellings: five active rows (four family members plus unrelated `threshold`), all with POS metadata; 44 absent. `uphold` is metadata-only (verb). Research distinguishes irregular forms, inherited compounds, agent nouns, the historical `upholdester → upholsterer → upholster` development, and the false resemblance between `threshold` and `hold`. No production data, graph edges, approvals, or `main` changes.


## 2026-12-12: Break-family lexical and POS audit

Added `docs/BREAK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 48 unique spellings: eight active rows (seven family members plus related `brake` control), all with POS metadata; 40 absent; no metadata-only entries. The audit distinguishes strong-verb inflections, derivational suffixes, compounds, phrase-derived `breakfast` and its later verb conversion, and historical cognate `brake`. No production data, graph edges, approvals, or `main` changes.


## 2026-12-12: Build-family lexical and POS audit

Added `docs/BUILD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 39 unique spellings: six active rows (`build`, `builder`, `building`, `built`, `rebuild`, `buildup`), all with POS metadata; 33 absent; no metadata-only candidates. Research distinguishes irregular `built`, agentive `builder`, noun/verb `building`, prefixed `rebuild`, phrase-derived `buildup`, archaic `builded`, and unverified candidate compounds/derivatives. No production data, graph edges, approvals, or `main` changes.


## 2026-12-12: Send-family lexical and POS audit

Added `docs/SEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 45 unique spellings/expressions: three active entries (`send`, `sending`, `sent`), all with POS metadata; 42 absent; one metadata-only control (`foresee`). Research separates irregular inflection, agent/recipient nouns, `re-` prefixation, phrase-derived `send-off` / `send-up`, and historical `godsend`; it also records the homographic but unrelated `resent` lexeme. No production data, graph edges, approvals, or `main` changes.


## 2026-12-12: Keep-family lexical and POS audit

Added `docs/KEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 47 unique spellings/expressions: four active entries (`keep`, `keeping`, `keeper`, `housekeeper`), all with POS metadata; 43 absent; no metadata-only candidates. Research separates irregular `kept`, agentive `keeper`, compounds `housekeeper` / `bookkeeper`, unusual compound `keepsake`, possible back-formation in `housekeeping`, and phrasal forms. No production data, graph edges, approvals, or `main` changes.


## 2026-12-12: Look-family lexical and POS audit

Added `docs/LOOK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 53 unique spellings/expressions: four active vocabulary entries (`look`, `looking`, `lookout`, `overlooked`), all with POS metadata; 48 absent from active vocabulary; `overlook` is metadata-only. Research distinguishes inflection, the inherited base, agent noun `looker`, `over- / out- + look` formations, phrase-derived `lookout`, `onlooker` built on `looker`, compounds, and phrasal verbs. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Find-family lexical and POS audit

Added `docs/FIND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 68 unique spellings/expressions: five active entries (`find`, `found`, `finding`, `findings`, `founder`), all with POS metadata; 63 absent and no metadata-only candidates. Research separates strong-verb inflection, verbal/noun forms, agent noun `finder`, participial-base `foundling`, `findability`, phrasal verbs and compounds; `founder` is retained as a homographic control, not a `find` derivative. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Take-family lexical and POS audit

Added `docs/TAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 86 unique spellings/expressions: seven active vocabulary entries (`take`, `taken`, `undertake`, `undertaking`, `mistake`, `intake`, `uptake`), all with POS metadata; 79 absent and no metadata-only candidates. Research distinguishes irregular inflection, prefixed verbs, the uncertain `mistake` etymology, `partake` as a back-formation, and phrase-derived nouns/compounds. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Give-family lexical and POS audit

Added `docs/GIVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 74 unique spellings/expressions: seven active entries (`give`, `given`, `giving`, `giver`, `forgive`, `forgiveness`, `gift`), all with POS metadata; 67 absent and no metadata-only candidates. Research distinguishes strong-verb inflection, prefixal `forgive`, `misgive/misgiving`, the historical but structurally separate `gift` family, and compounds/phrasal verbs. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Make-family lexical and POS audit

Added `docs/MAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 84 unique spellings/expressions: five active entries (`make`, `made`, `making`, `maker`, `makeup`), all with POS metadata; 79 absent and no metadata-only candidates. Research distinguishes verbal inflection, agent noun, prefixed verbs `remake`/`unmake`, and phrase-derived compounds such as `makeup`, `makeover`, `makeshift`, `makeweight`, and `make-work`. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Get-family lexical and POS audit

Added `docs/GET_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 104 unique spellings/expressions: two actual family entries (`get`, `forget`) plus unrelated `target` as a substring false-positive control; all three active entries have POS metadata. The report distinguishes the Old Norse borrowing `get` from inherited Old English prefixed relatives `forget` and `beget`, inflectional paradigms, lexicalized derivatives, phrasal verbs, and false positives. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Come-family lexical and POS audit

Added `docs/COME_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 97 unique spellings/expressions: six active entries (`come`, `incoming`, `overcome`, `become`, `becoming`, `welcome`), all with POS metadata; 91 absent from active vocabulary, including two metadata-only records (`coming`, `comely`). Research distinguishes the inherited strong-verb paradigm, historical compounds `become` and `overcome`, `welcome` from Old English `willa + cuma`, phrase-derived `incoming`/`outcome`, and phrasal verbs. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Have-family lexical and POS audit

Added `docs/HAVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 68 unique spellings and expressions. Nine active vocabulary entries were found (`have`, `has`, `had`, `haven`, `behave`, `behavior`, `behavioral`, `heaven`, `behalf`), all with POS metadata; 59 candidates are absent from both vocabulary and metadata. `heaven` and `behalf` are false-positive controls, while `haven` is an etymological boundary case, not an approved direct derivative. Research separates the irregular have paradigm, historical `behave`, the behavior derivational branch, `misbehave`, and deeper cognate hypotheses for `haft`/`heave`. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Say-family lexical and POS audit

Added `docs/SAY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 62 unique spellings and expressions. Six active entries (`say`, `saying`, `gainsay`, `saw`, `assay`, `essay`) were found, all with POS metadata; 56 candidates are absent from both vocabulary and metadata. Research distinguishes the irregular say paradigm, historical `gainsay`, agent/compound forms, three distinct senses of `saw`, and the French doublet relationship between `assay` and `essay`, which are not derivatives of say. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: See-family lexical and POS audit

Added `docs/SEE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` covering 98 unique spellings and expressions. Ten active entries were found (`see`, `saw`, `seeing`, `foreseeable`, `overlooked`, `sight`, `sights`, `insight`, `foresight`, `seem`), all with POS metadata; 86 candidates are absent from active vocabulary and metadata; `foresee` and `overlook` are metadata-only. Research distinguishes the irregular see paradigm, inherited `foresee/oversee`, the sight derivational and compound branches, sense ambiguity in `saw`, and unrelated `seem/seam/overlook` controls. No vocabulary, metadata, memberships, graph edges, approvals, production data, or `main` changes.

## 2026-12-12: Know family lexical/POS audit

- Audited 49 candidate forms against the current 10,865-entry vocabulary and POS metadata.
- 7 active vocabulary entries: `know`, `known`, `knowing`, `unknown`, `acknowledge`, `acknowledgment`, and `acknowledged`; all have POS metadata.
- 2 metadata-only entries: `knowledge` (noun) and `knowledgeable` (adjective).
- 40 candidates absent from both files.
- Key findings: `know` descends from Old English `cnāwan`; `knew/known/knowing` are inflectional; `knowledge` has a complex Middle English history and should be its own lexicalized branch; `acknowledge` is historically related through `oncnāwan` and Middle English forms, not a transparent modern `ac- + know` formation; compounds and wider PIE cognates must remain separate.
- Report: `docs/KNOW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`.
- Report commit: `017f31f288d831a8e31e5974a36c962222288592`.
- No vocabulary, metadata, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Think-family lexical and POS audit

Recorded the existing `docs/THINK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Its focused 25-form reconciliation found four active entries (`think`, `thought`, `thinking`, `thoughtful`), all with POS metadata, and 21 absent from both vocabulary and metadata. The report distinguishes the historical convergence of Old English `þencan` and `þyncan`, the irregular `thought` paradigm, layered thought-based derivatives, prefixal verbs, compounds, and remote cognacy with `thank` from direct modern derivation. No vocabulary, metadata, family memberships, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Expanded work-family exact inventory

Expanded the existing `docs/WORK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` with an 80-form exact reconciliation against the current research-branch snapshots. Eleven candidates are active (`work`, `worker`, `workplace`, `working`, `workshop`, `works`, `network`, `framework`, `homework`, `fieldwork`, `paperwork`), all with POS metadata; 69 are absent from both files and none are metadata-only. The expanded findings distinguish compounds and lexicalized formations from direct derivation, and flag the POS ambiguity of `works`. No vocabulary, metadata, family graph, approvals, production data, or `main` changes.


## 2026-12-12: Go-family lexical and POS audit

Added `docs/GO_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 54 exact candidate spellings/expressions: four active core-family entries (`going`, `gone`, `foregoing`, `ongoing`), all with POS metadata; one metadata-only entry (`undergo`, verb); and 45 absent from both files. Four additional active matches (`goose`, `goal`, `goad`, `govern`) were explicitly identified as unrelated false-positive controls. The report documents go's suppletive past (`went`, historically from `wend`), distinguishes `forego` from `forgo`, and separates inflections, lexicalized participles, compounds, and historical formations. No vocabulary, metadata, graph edges, approvals, production data, or `main` changes.


## 2026-12-12: Read-family lexical and POS audit

Added `docs/READ_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Reconciled 71 unique candidate spellings/expressions: four active entries (`read`, `reading`, `reader`, `ready`), all with POS metadata; no metadata-only candidates; 67 absent from both files. `ready` is an unrelated historical false-positive control, leaving three active core-family entries. The report distinguishes the homographic present/past forms of read, agent noun `reader`, layered readable/unreadable branches, compound verbs `proofread` and `lip-read`, and unrelated `re- + adjust/admit/adopt/adapt` lookalikes. No vocabulary, metadata, family graph, approvals, production data, or `main` changes.


## 2026-12-12: run-family lexical and POS audit

Added `docs/RUN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 79 unique candidates against the research snapshots. Active entries: `run`, `running`, `runner`, `runway`; all have POS metadata. No metadata-only candidates. The report separates direct derivations, inflections, compounds, and historical lookalikes. Research-only; no production vocabulary, metadata, family edges, approvals, or `main` changes.


## 2026-12-12: put-family lexical and POS audit

Added `docs/PUT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 86 unique candidates against the research snapshots. Active entries: `put`, `putative`, `input`, `output`, `reputation`, `disreputable`, `computer`, `impute`, `deputy`; all have POS metadata. No metadata-only candidates. The report separates direct derivations, inflections, compounds, and historical lookalikes. Research-only; no production vocabulary, metadata, family edges, approvals, or `main` changes.


## 2026-12-12: hold-family lexical and POS audit

Added `docs/HOLD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Audited 64 candidates. Active: `hold`, `held`, `holder`, `behold`, `threshold`; all have POS metadata. Metadata-only: `uphold`. Report distinguishes inflections, direct derivations, compounds, homonyms, and false positives. Research-only, no production data or `main` changes.


## 2026-12-12: keep-family lexical and POS audit

Added `docs/KEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Audited 52 candidates. Active: `keep`, `keeping`, `keeper`; all have POS metadata. No metadata-only candidates. Report separates irregular inflection, agent noun, lexicalized keepsake, compounds, and compounds with keeper as head. Research-only, no production data or `main` changes.


## 2026-12-12: let-family lexical and POS audit

Added `docs/LET_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Audited 52 candidates. Active entries: `let`, `letter`, `letters`; all have POS metadata. No metadata-only candidates. Only `let` belongs to the target family; letter/letters are false-positive controls. The report distinguishes the two historical homonymous verbs let (allow vs hinder) and phrase-derived formations. Research-only, no production data or `main` changes.


## 2026-12-12: fall-family lexical and POS audit

Added `docs/FALL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 74 candidates. Seven active entries: `fall`, `falls`, `fell`, `fallen`, `falling`, `fallacy`, `downfall`; all have POS metadata. Report separates irregular inflection and homographic fell from the unrelated Latin fallacy/fallacious branch, and treats compound formations separately. No production changes.

## 2026-12-12: stand-family lexical and POS audit

Added `docs/STAND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 96 candidates. Nine active entries: `stand`, `standing`, `standard`, `standardized`, `understand`, `understood`, `understanding`, `misunderstood`, `outstanding`; all have POS metadata. `withstand` is metadata-only. Report records the uncertain history of standard and the non-transparent history of understand. No production changes.

## 2026-12-12: leave-family lexical and POS audit

Added `docs/LEAVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 81 candidates. Five active entries: `leave`, `left`, `cleave`, `cleft`, `cleavage`; all have POS metadata. Report separates leave from bereave, cleave homonyms, leaven, and left-based compounds. No production changes.


## 2026-12-12: break-family lexical and POS audit

Added `docs/BREAK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 79 candidates. Six active entries: `break`, `broke`, `broken`, `breakdown`, `breakthrough`, `breakfast`; all have POS metadata. Report distinguishes inflection, derived agent forms, phrasal compounds, and breakfast's lexicalized history. No production changes.

## 2026-12-12: build-family lexical and POS audit

Added `docs/BUILD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 65 candidates. Six active entries: `build`, `built`, `building`, `builder`, `buildup`, `rebuild`; all have POS metadata. Report separates irregular inflection, agent noun, lexicalized buildup, and prefixed rebuild. No production changes.

## 2026-12-12: bring-family lexical and POS audit

Added `docs/BRING_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 67 candidates. Only `bring` is active and has POS metadata. No metadata-only candidates. Report records brought/brought irregular forms and warns against overgenerating phrasal verb derivatives. No production changes.


## 2026-12-12: write-family lexical and POS audit

Added `docs/WRITE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 89 candidates. Five active: `write`, `written`, `writing`, `writer`, `handwriting`; all have POS metadata. Report distinguishes irregular inflection, direct agent noun, compound branches, and phrase-derived forms. No production changes.

## 2026-12-12: draw-family lexical and POS audit

Added `docs/DRAW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 76 candidates. Nine active: `draw`, `drew`, `drawn`, `drawing`, `drawer`, `drawers`, `drawback`, `withdraw`, `withdrawal`; all have POS metadata. Report records the draw/drew/drawn paradigm, the withdraw compound, and downstream withdrawal noun. No production changes.

## 2026-12-12: cut-family lexical and POS audit

Added `docs/CUT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 88 candidates. Four active: `cut`, `cutting`, `cutter`, `cutoff`; all have POS metadata. Report notes the invariant cut paradigm, cutter agent noun, and phrasal compounds. No production changes.


## 2026-12-12: eat-family lexical and POS audit

Added `docs/EAT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 46 candidates. Three active: `eat`, `ate`, `eating`; all have POS metadata. No metadata-only candidates. Report distinguishes irregular forms, eater, eatable, eatery and phrasal formations. No production changes.

## 2026-12-12: drink-family lexical and POS audit

Added `docs/DRINK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 49 candidates. Four active: `drink`, `drunk`, `drinking`, `drunkenness`; all have POS metadata. No metadata-only candidates. Report distinguishes drank/drunk inflection, drinker, drinking and drunkenness derivation. No production changes.

## 2026-12-12: sleep-family lexical and POS audit

Added `docs/SLEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 57 candidates. Four active: `sleep`, `sleeping`, `sleepy`, `asleep`; all have POS metadata. No metadata-only candidates. Report distinguishes inflection, sleeper, sleepy/sleepless derivatives, asleep formation and compound branches. No production changes.


## 2026-12-12: buy-family lexical and POS audit

Added `docs/BUY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 64 candidates. Three active: `buy`, `buying`, `buyer`; all have POS metadata. No metadata-only candidates. Report records bought as the irregular form and buyer as agent noun; deeper origin uncertain. No production changes.

## 2026-12-12: sell-family lexical and POS audit

Added `docs/SELL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 65 candidates. Five active: `sell`, `sold`, `selling`, `seller`, `sellers`; all have POS metadata. No metadata-only candidates. Report separates inflection, agent noun, resell and phrase-derived forms. No production changes.

## 2026-12-12: pay-family lexical and POS audit

Added `docs/PAY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 102 candidates. Two active: `pay`, `paid`; both have POS metadata. No metadata-only candidates. Report covers payable, payer/payee, repayment, prefixed verbs and lexicalized compounds. No production changes.


## 2026-12-12: teach-family lexical and POS audit

Added `docs/TEACH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 41 candidates. Three active: `teach`, `teaching`, `teacher`; all have POS metadata. No metadata-only candidates. Report distinguishes taught inflection, teacher agent noun, teachable derivation, and historical distinction from learn. No production changes.

## 2026-12-12: learn-family lexical and POS audit

Added `docs/LEARN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 56 candidates. Three active: `learn`, `learning`, `learner`; all have POS metadata. No metadata-only candidates. Report records learned/learnt variants, unlearn branch and distinction from teach. No production changes.

## 2026-12-12: catch-family lexical and POS audit

Added `docs/CATCH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 61 candidates. Two active: `catch`, `catching`; both have POS metadata. `caught` is metadata-only with verb/adjective POS. Report covers French/Latin origin, irregular caught form, catcher agent noun, and compound lookalikes. No production changes.


## 2026-12-12: choose-family lexical and POS audit

Added `docs/CHOOSE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 53 candidates. Three active: `choose`, `chosen`, `choice`; all have POS metadata. Report distinguishes irregular choose/chose/chosen inflection from the historical, only remotely related choice noun/adjective branch. No production changes.

## 2026-12-12: throw-family lexical and POS audit

Added `docs/THROW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 60 candidates. Two active: `throw`, `thrown`; both have POS metadata. Report distinguishes throw/threw/thrown inflection, agent noun thrower, and phrase-derived compounds. No production changes.

## 2026-12-12: fly-family lexical and POS audit

Added `docs/FLY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 77 candidates. Three active: `fly`, `flies`, `flying`; all have POS metadata. No metadata-only candidates. Report disambiguates the two historical verbs fly (soar/flee) and the insect noun, with distinct modern paradigms. No production changes.


## 2026-12-12: drive-family lexical and POS audit

Added `docs/DRIVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 89 candidates. Six active: `drive`, `drove`, `driven`, `driving`, `driver`, `driveway`; all have POS metadata. Report records drive/drove/driven, driver agent noun, driveway compound and phrasal forms. No production changes.

## 2026-12-12: ride-family lexical and POS audit

Added `docs/RIDE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 81 candidates. Three active: `ride`, `riding`, `rider`; all have POS metadata. Report distinguishes verbal riding from the unrelated Yorkshire district noun and documents compounds. No production changes.

## 2026-12-12: rise-family lexical and POS audit

Added `docs/RISE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Seven active: `rise`, `rose`, `risen`, `rising`, `arise`, `sunrise`, `sunset`; all have POS metadata. Report distinguishes rose homonyms, arise and sunrise formation, and flags sunset as a false-positive control. No production changes.


## 2026-12-12: lay-family lexical and POS audit

Added `docs/LAY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 90 candidates. Nine active entries include `lay`, `laid`, `laying`, `layer`, `layout` plus four unrelated controls (`relate`, `related`, `relation`, `relative`); all have POS metadata. Report separates lay (cause to lie), lie's past tense lay, the unrelated lay adjective/noun, and Latin relation lookalikes. No production changes.

## 2026-12-12: lie-family lexical and POS audit

Added `docs/LIE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Nine active entries: `lie`, `lay`, `lying`, `liar`, `lieutenant`, `belie`, `belief`, `believer`, `believing`; all have POS metadata. Report separates the two lie verbs (falsehood vs recline), distinguishes lay/lain, and flags lieutenant/belief-branch false positives. No production changes.

## 2026-12-12: lead-family lexical and POS audit

Added `docs/LEAD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 93 candidates. Four active: `lead`, `leading`, `leader`, `leadership`; all have POS metadata. `misleading` is metadata-only (adjective). Report separates lead (guide) from lead (metal), with pronunciation/sense distinctions and the leader/leadership derivation chain. No production changes.


## 2026-12-12: hear-family lexical and POS audit

Added `docs/HEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 57 candidates. Three active: `hear`, `heard`, `hearing`; all have POS metadata. No metadata-only candidates. Report distinguishes the irregular paradigm, hearing verbal noun, overhear/mishear prefixes, and compounds. No production changes.

## 2026-12-12: wear-family lexical and POS audit

Added `docs/WEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 77 candidates. Three active: `wear`, `worn`, `underwear`; all have POS metadata. No metadata-only candidates. Report distinguishes wear/wore/worn, wearable, underwear compound and wearwear compounds. No production changes.

## 2026-12-12: tear-family lexical and POS audit

Added `docs/TEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 64 candidates. Two active: `tear`, `torn`; both have POS metadata. No metadata-only candidates. Report separates the ripping verb from the crying-tear noun and their separate derivatives. No production changes.


## 2026-12-12: bear-family lexical and POS audit

Added `docs/BEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 89 candidates. Five active: `bear`, `bore`, `born`, `bearing`, `bearer`; all have POS metadata. `forbearance` is metadata-only. Report distinguishes born/borne and the animal noun bear from the verb. No production changes.

## 2026-12-12: bite-family lexical and POS audit

Added `docs/BITE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 55 candidates. Three active: `bite`, `bit`, `biting`; all have POS metadata. No metadata-only candidates. Report distinguishes irregular inflection, bit noun senses, biter and compounds. No production changes.

## 2026-12-12: blow-family lexical and POS audit

Added `docs/BLOW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 94 candidates. Three active: `blow`, `blown`, `blowing`; all have POS metadata. No metadata-only candidates. Report distinguishes the two Old English blow verbs (air movement vs blossom) and their overlapping forms. No production changes.


## 2026-12-12: freeze-family lexical and POS audit

Added `docs/FREEZE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 68 candidates. Two active: `freeze`, `frozen`; both have POS metadata. No metadata-only candidates. Report covers freeze/froze/frozen, freezer as a missing agent/instrument noun, compounds, and frostbite exclusion. No production changes.

## 2026-12-12: shake-family lexical and POS audit

Added `docs/SHAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 77 candidates. Three active: `shake`, `shook`, `shaking`; all have POS metadata. No metadata-only candidates. Report distinguishes irregular forms, shaker agent/instrument noun, unshakable and lexicalized compounds. No production changes.

## 2026-12-12: steal-family lexical and POS audit

Added `docs/STEAL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 51 candidates. Two active: `steal`, `stole`; both have POS metadata. No metadata-only candidates. Report distinguishes steal/stole/stolen, stealing, stealth branch, and stole garment homograph. No production changes.


## 2026-12-12: shine-family lexical and POS audit

Added `docs/SHINE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 60 candidates. Two active: `shine`, `shining`; both have POS metadata. `shiny` is metadata-only (adjective). Report distinguishes shine/shone/shined, shiny derivation, sunshine/moonshine compounds, and unrelated shinny. No production changes.

## 2026-12-12: shoot-family lexical and POS audit

Added `docs/SHOOT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 77 candidates. Four active: `shoot`, `shot`, `shooting`, `shooter`; all have POS metadata. No metadata-only candidates. Report records shoot/shot inflection, shooter agent noun, and lexicalized compound formations. No production changes.

## 2026-12-12: sing-family lexical and POS audit

Added `docs/SING_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 90 candidates. Seven active: `sing`, `sung`, `singing`, `singer`, `single`, `singular`, `song`; all have POS metadata. Report separates the direct sing family and related song branch from false-positive single/singular. No production changes.


## 2026-12-12: swim-family lexical and POS audit

Added `docs/SWIM_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 64 candidates. Two active: `swim`, `swimming`; both have POS metadata. No metadata-only candidates. Report distinguishes swim/swam/swum, swimmer agent noun and swimwear/swimming-pool compounds. No production changes.

## 2026-12-12: swear-family lexical and POS audit

Added `docs/SWEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 67 candidates. Two active: `swear`, `sworn`; both have POS metadata. No metadata-only candidates. Report records swear/swore/sworn, swearer, swearword and phrasal formations; origin remains uncertain. No production changes.

## 2026-12-12: sweep-family lexical and POS audit

Added `docs/SWEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 65 candidates. Three active: `sweep`, `swept`, `sweeping`; all have POS metadata. No metadata-only candidates. Report distinguishes inflection, sweeper agent/instrument noun, sweepings and sweepstakes. No production changes.


## 2026-12-12: ring-family lexical and POS audit

Added `docs/RING_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 87 candidates. Three active: `ring`, `rings`, `ringing`; all have POS metadata. No metadata-only candidates. Report distinguishes ring noun/verb senses and compounds including ringlet, ringmaster, ringworm and ringside. No production changes.

## 2026-12-12: sink-family lexical and POS audit

Added `docs/SINK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 67 candidates. Two active: `sink`, `sinking`; both have POS metadata. No metadata-only candidates. Report covers sink/sank/sunk, sunken, sinker and lexicalized compounds. No production changes.

## 2026-12-12: sit-family lexical and POS audit

Added `docs/SIT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 86 candidates. Three active: `sit`, `sitting`, `babysitter`; all have POS metadata. No metadata-only candidates. Report records sit/sat, sitter, babysit/babysitter and phrasal compounds. No production changes.


## 2026-12-12: hide-family lexical and POS audit

Added `docs/HIDE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 59 candidates. Four active: `hide`, `hidden`, `hiding`, `hideous`; all have POS metadata. Report distinguishes concealment hide from hideous, which is an unrelated French borrowing, and flags animal-hide/land-hide homonyms. No production changes.

## 2026-12-12: hit-family lexical and POS audit

Added `docs/HIT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 77 candidates. Only `hit` is active and has POS metadata. No metadata-only candidates. Report notes the invariant hit/hit/hit paradigm and separates compounds/phrase formations. No production changes.

## 2026-12-12: hurt-family lexical and POS audit

Added `docs/HURT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 44 candidates. Only `hurt` is active and has POS metadata. No metadata-only candidates. Report notes invariant forms, hurtful and unhurt derivatives, and uncertainty around hurt's deeper origin. No production changes.


## 2026-12-12: hang-family lexical and POS audit

Added `docs/HANG_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 80 candidates. Two active: `hang`, `hanging`; both have POS metadata. No metadata-only candidates. Report distinguishes the two Old English verbs merged into modern hang and the hanged/hung usage split; hangar is a false positive. No production changes.

## 2026-12-12: lend-family lexical and POS audit

Added `docs/LEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 51 candidates. Three active: `lend`, `lent`, `lending`; all have POS metadata. No metadata-only candidates. Report covers the historical -d addition, lender agent noun, and loan as a related but separate borrowing. No production changes.

## 2026-12-12: lose-family lexical and POS audit

Added `docs/LOSE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 92 candidates. Four active: `lose`, `lost`, `loser`, `loss`; all have POS metadata. No metadata-only candidates. Report distinguishes irregular inflection, agent noun, loss abstract noun and lossless/lossy derivatives. No production changes.


## 2026-12-12: bend-family lexical and POS audit

Added `docs/BEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 70 candidates. Four active: `bend`, `bent`, `bending`, `bender`; all have POS metadata. Report distinguishes bent's homonymous grass noun from the participle/adjective and records bender as an agent/instrument noun. No production changes.

## 2026-12-12: send-family lexical and POS audit

Added `docs/SEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 76 candidates. Three active: `send`, `sent`, `sending`; all have POS metadata. No metadata-only candidates. Report records sender as absent, resend as a prefixed verb, and send-off/send-up as lexicalized phrase formations. No production changes.

## 2026-12-12: spend-family lexical and POS audit

Added `docs/SPEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 86 candidates. Three active: `spend`, `spending`, `spendthrift`; all have POS metadata. No metadata-only candidates. Report distinguishes spent and spender as absent, spendthrift as compound, and over/under/misspend prefixed verbs. No production changes.


## 2026-12-12: swing-family lexical and POS audit

Added `docs/SWING_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 75 candidates. Only `swing` is active and has POS metadata. No metadata-only candidates. Report records swing/swung, swinger as agent noun, and compounds; deeper root remains uncertain. No production changes.

## 2026-12-12: stick-family lexical and POS audit

Added `docs/STICK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 85 candidates. Three active: `stick`, `stuck`, `sticky`; all have POS metadata. No metadata-only candidates. Report distinguishes inflection, sticker, sticky/-iness and compounds. No production changes.

## 2026-12-12: strike-family lexical and POS audit

Added `docs/STRIKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 85 candidates. Only `strike` is active and has POS metadata. No metadata-only candidates. Report distinguishes strike/struck/stricken, striker and lexicalized strike compounds. No production changes.


## 2026-12-12: smell-family lexical and POS audit

Added `docs/SMELL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 60 candidates. Only `smell` is active and has POS metadata. No metadata-only candidates. Report distinguishes smelled/smelt inflection, smell/smelly formation and unrelated smelt homographs. No production changes.

## 2026-12-12: taste-family lexical and POS audit

Added `docs/TASTE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 83 candidates. Two active: `taste`, `tasty`; both have POS metadata. No metadata-only candidates. Report records Old French/Latin route, taster agent noun, tasty/tastiness and compounds. No production changes.

## 2026-12-12: touch-family lexical and POS audit

Added `docs/TOUCH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Two active: `touch`, `touched`; both have POS metadata. No metadata-only candidates. Report records French/Latin origin, touched inflection, touchy uncertainty and compounds. No production changes.


## 2026-12-12: cry-family lexical and POS audit

Added `docs/CRY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 81 candidates. Two active: `cry`, `crying`; both have POS metadata. No metadata-only candidates. Report distinguishes French/Latin origin, crier agent noun, crybaby compound, and Greek cryo- false positives. No production changes.

## 2026-12-12: laugh-family lexical and POS audit

Added `docs/LAUGH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 66 candidates. Two active: `laugh`, `laughing`; both have POS metadata. No metadata-only candidates. Report separates laughter's older lexical history from laugh, and identifies laughable, laugher and compounds. No production changes.

## 2026-12-12: smile-family lexical and POS audit

Added `docs/SMILE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 70 candidates. Only `smile` is active and has POS metadata. No metadata-only candidates. Report records smile's uncertain borrowing route, smiley formation, and relation to but distinction from laugh. No production changes.


## 2026-12-12: open-family lexical and POS audit

Added `docs/OPEN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 98 candidates. Four active: `open`, `opened`, `opening`, `openly`; all have POS metadata. Report distinguishes open adjective/verb senses, opener/openness as missing candidates, and compounds. No production changes.

## 2026-12-12: close-family lexical and POS audit

Added `docs/CLOSE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 93 candidates. Six active: `close`, `closed`, `closing`, `closer`, `closely`, `closeness`; all have POS metadata. Report distinguishes the adjective/adverb/verb homographic forms and layered derivatives. No production changes.

## 2026-12-12: shut-family lexical and POS audit

Added `docs/SHUT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 65 candidates. Two active: `shutting`, `shutter`; both have POS metadata. No metadata-only candidates. Core lemma `shut` is absent from active vocabulary, so the report flags a missing-head review. No production changes.


## 2026-12-12: watch-family lexical and POS audit

Added `docs/WATCH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 81 candidates. Only `watch` is active and has POS metadata. No metadata-only candidates. Report distinguishes watch (guard duty/timepiece) senses and identifies watcher/watchful as missing candidates and watch compounds. No production changes.

## 2026-12-12: listen-family lexical and POS audit

Added `docs/LISTEN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 48 candidates. Two active: `listen`, `listening`; both have POS metadata. No metadata-only candidates. Report records the Old English/Germanic source and possible list influence, listener as absent, and compound expressions. No production changes.

## 2026-12-12: speak-family lexical and POS audit

Added `docs/SPEAK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 96 candidates. Six active: `speak`, `spoke`, `spoken`, `speaking`, `speaker`, `speech`; all have POS metadata. Report separates spoke's wheel-spoke homograph, speech's related but separate lexical branch, and speechwriting compounds. No production changes.


## 2026-12-12: talk-family lexical and POS audit

Added `docs/TALK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 83 candidates. Only `talk` is active and has POS metadata. No metadata-only candidates. Report distinguishes the uncertain tale/talk historical relationship, talker and talkative derivatives, and phrase compounds. No production changes.

## 2026-12-12: shout-family lexical and POS audit

Added `docs/SHOUT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 70 candidates. Two active: `shout`, `shouted`; both have POS metadata. No metadata-only candidates. Report records uncertain origin, shouting/shouter missing entries and phrase-derived compounds. No production changes.

## 2026-12-12: whisper-family lexical and POS audit

Added `docs/WHISPER_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 69 candidates. Two active: `whisper`, `whispered`; both have POS metadata. No metadata-only candidates. Report records Old English/Germanic imitative origin, whispering/whisperer missing entries and phrase compounds. No production changes.


## 2026-12-12: count-family lexical and POS audit

Added `docs/COUNT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 80 candidates. Four active: `count`, `counter`, `countless`, `countenance`; all have POS metadata. Report separates count-derived counter/countless from countenance's unrelated French/Latin origin and counterfeit's distinct branch. No production changes.

## 2026-12-12: measure-family lexical and POS audit

Added `docs/MEASURE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 73 candidates. Three active: `measure`, `measured`, `measurement`; all have POS metadata. Report distinguishes French/Latin mensura history, measurement suffixation, measurable/immeasurable, and technical compounds. No production changes.

## 2026-12-12: number-family lexical and POS audit

Added `docs/NUMBER_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 89 candidates. Two active: `number`, `numbers`; both have POS metadata. No metadata-only candidates. Report separates plural/verb inflection from the broader Latin numerus branch and compounds. No production changes.


## 2026-12-12: tell-family lexical and POS audit

Added `docs/TELL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Two active: `tell`, `telling`; both have POS metadata. No metadata-only candidates. Report distinguishes tell's older counting sense, teller agent noun, telltale/storytelling compounds, and tell (mound) homonym. No production changes.

## 2026-12-12: show-family lexical and POS audit

Added `docs/SHOW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 106 candidates. Two active: `show`, `shower`; both have POS metadata. Report identifies shower as an unrelated Old English scūr false positive and records show/showed/shown inflection and compound forms. No production changes.

## 2026-12-12: set-family lexical and POS audit

Added `docs/SET_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 99 candidates. Three active: `set`, `setting`, `setup`; all have POS metadata. No metadata-only candidates. Report distinguishes verb, collection noun, Egyptian proper-name homonym, invariant inflection, and phrasal setup formation. No production changes.


## 2026-12-12: turn-family lexical and POS audit

Added `docs/TURN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 119 candidates. Five active: `turn`, `turned`, `turning`, `turner`, `turnover`; all have POS metadata. Report records Latin/Old French history, turner agent noun, turnover phrase noun and compounds. No production changes.

## 2026-12-12: try-family lexical and POS audit

Added `docs/TRY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 91 candidates. Three active: `try`, `trying`, `trial`; all have POS metadata. Report distinguishes the French trier source, tryout phrase noun, trial's historical relation, and unrelated trypsin forms. No production changes.

## 2026-12-12: use-family lexical and POS audit

Added `docs/USE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 116 candidates. Five active: `use`, `used`, `user`, `useful`, `useless`; all have POS metadata. Report distinguishes the French/Latin use history, user agent noun, useful/useless suffixation, and compounds. No production changes.


## 2026-12-12: win-family lexical and POS audit

Added `docs/WIN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 92 candidates. Five active: `win`, `won`, `winning`, `winner`, `wine`; all have POS metadata. Report distinguishes the win family from wine, which is a false positive, and records irregular forms and derivatives. No production changes.

## 2026-12-12: wait-family lexical and POS audit

Added `docs/WAIT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 94 candidates. Four active: `wait`, `waiting`, `waiter`, `waitress`; all have POS metadata. No metadata-only candidates. Report records Anglo-French/Germanic origin, waiter agent noun, waitress -ess formation, and compounds. No production changes.

## 2026-12-12: wish-family lexical and POS audit

Added `docs/WISH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 80 candidates. Only `wish` is active and has POS metadata. No metadata-only candidates. Report records Old English/Germanic root, wishful derivation, wishbone compound and wishy-washy reduplication. No production changes.


## 2026-12-12: walk-family lexical and POS audit

Added `docs/WALK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 115 candidates. Two active: `walk`, `walker`; both have POS metadata. No metadata-only candidates. Report records the Old English verb merger, walker agent noun, walkabout/walkway and walkie-talkie compounds. No production changes.

## 2026-12-12: wash-family lexical and POS audit

Added `docs/WASH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 117 candidates. Three active: `wash`, `washed`, `washington`; all have POS metadata. Report identifies Washington as a proper-name false positive and records wash/washing/washer/washable and compounds. No production changes.

## 2026-12-12: wave-family lexical and POS audit

Added `docs/WAVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 121 candidates. Two active: `wave`, `wavelength`; both have POS metadata. No metadata-only candidates. Report distinguishes verb/noun history, waver/wavy, wavelength compound, and wavelet diminutive; waive is a false-positive homophone. No production changes.


## 2026-12-12: believe-family lexical and POS audit

Added `docs/BELIEVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 63 candidates. Four active: `believe`, `believing`, `believer`, `belief`; all have POS metadata. Report distinguishes the older West Germanic belief noun from the believe verb, agent noun, and layered -able/-less branches. No production changes.

## 2026-12-12: help-family lexical and POS audit

Added `docs/HELP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 79 candidates. Four active: `help`, `helping`, `helpless`, `helpful`; all have POS metadata. Report records helpan/holpen history, helper, helpful/helpless suffixation, helping noun, and helpmeet misanalysis. No production changes.

## 2026-12-12: hope-family lexical and POS audit

Added `docs/HOPE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 65 candidates. Three active: `hope`, `hopefully`, `hopeless`; all have POS metadata. Report records hope/hopa, hopeful -> hopefully, hopeless branches, and compound expressions. No production changes.


## 2026-12-12: play-family lexical and POS audit

Added `docs/PLAY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 175 candidates. Five active: `play`, `played`, `playing`, `player`, `playground`; all have POS metadata. Report records Old English plegan, player agent noun, suffixal playable/playful, and compounds including playwright (play + wright). No production changes.

## 2026-12-12: move-family lexical and POS audit

Added `docs/MOVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 110 candidates. Four active: `move`, `moved`, `moving`, `movement`; all have POS metadata. Report distinguishes the Latin movere route, movable variants, movement as a borrowed/related noun branch, and compounds. No production changes.

## 2026-12-12: change-family lexical and POS audit

Added `docs/CHANGE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 79 candidates. Three active: `change`, `changed`, `changing`; all have POS metadata. No metadata-only candidates. Report records Old French/Late Latin history, changeable/changeless derivation and compounds. No production changes.


## 2026-12-12: begin-family lexical and POS audit

Added `docs/BEGIN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 64 candidates. Two active: `begin`, `beginning`; both have POS metadata. No metadata-only candidates. Report records the opaque Old English be- compound, begin/began/begun paradigm, and beginner as a missing agent noun. No production changes.

## 2026-12-12: end-family lexical and POS audit

Added `docs/END_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 120 candidates. Four active: `end`, `ending`, `endless`, `endlessly`; all have POS metadata. No metadata-only candidates. Report distinguishes noun/verb end, regular inflection, -less/-ly derivation and compound phrases. No production changes.

## 2026-12-12: finish-family lexical and POS audit

Added `docs/FINISH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 83 candidates. Two active: `finish`, `finished`; both have POS metadata. No metadata-only candidates. Report records Old French/Latin finis route, finish noun conversion, and finishing/finisher as missing entries. No production changes.


## 2026-12-12: appear-family lexical and POS audit

Added `docs/APPEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 91 candidates. Six active: `appear`, `disappear`, `appearance`, `disappearance`, `apparently`, `apparent`; all have POS metadata. Report distinguishes the Latin apparere route, appearance abstract-noun branch, apparent participial adjective, and dis-/re- prefixed verbs. No production changes.

## 2026-12-12: arrive-family lexical and POS audit

Added `docs/ARRIVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 86 candidates. Two active: `arrive`, `arrival`; both have POS metadata. No metadata-only candidates. Report records the Anglo-French/Vulgar Latin shore-origin, arrival as a separate noun branch, and compound arrival expressions. No production changes.

## 2026-12-12: return-family lexical and POS audit

Added `docs/RETURN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 93 candidates. Two active: `return`, `returning`; both have POS metadata. No metadata-only candidates. Report distinguishes Old French re- + torner origin, returned/returning inflection, returnable and returner candidates, and phrase compounds. No production changes.


## 2026-12-12: accept-family lexical and POS audit

Added `docs/ACCEPT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 90 candidates. Seven active: `accept`, `accepted`, `accepting`, `acceptable`, `acceptability`, `unacceptable`, `acceptance`; all have POS metadata. Report records Latin acceptare/accipere route and distinguishes borrowed acceptable/acceptability/acceptance branches from productive morphology. No production changes.

## 2026-12-12: except-family lexical and POS audit

Added `docs/EXCEPT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 84 candidates. Three active: `exception`, `exceptional`, `exceptionally`; all have POS metadata. Report records Latin excipere origin, exception/exceptional derivation, and distinction from accept despite shared capere root. No production changes.

## 2026-12-12: expect-family lexical and POS audit

Added `docs/EXPECT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 89 candidates. Four active: `expect`, `expected`, `unexpected`, `expectation`; all have POS metadata. Report records Latin exspectare/spectare origin, expected/unexpected forms, and borrowed expectation/expectant branches. No production changes.


## 2026-12-12: allow-family lexical and POS audit

Added `docs/ALLOW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 37 candidates. Three active: `allow`, `allowable`, `allowance`; all have POS metadata. No metadata-only candidates. Report records the merged Old French alouer/aloer histories and distinguishes the two main allowance senses. No production changes.

## 2026-12-12: deny-family lexical and POS audit

Added `docs/DENY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 61 candidates. Two active: `deny`, `denial`; both have POS metadata. No metadata-only candidates. Report records Latin denegare/negare origin and layered deniable/undeniable/denialism branches. No production changes.

## 2026-12-12: refuse-family lexical and POS audit

Added `docs/REFUSE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 70 candidates. Two active: `refuse`, `refusal`; both have POS metadata. No metadata-only candidates. Report distinguishes refuse (reject) verb from refuse (waste) noun/adjective and assigns refuse-bin/refuse-collection to the waste sense. No production changes.


## 2026-12-12: own-family lexical and POS audit

Added `docs/OWN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 101 candidates. Four active: `own`, `owned`, `owner`, `ownership`; all have POS metadata. Report records Old English agan, the verb's revival/back-formation history, owner and ownership branches. No production changes.

## 2026-12-12: owe-family lexical and POS audit

Added `docs/OWE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Six active: `owe`, `debt`, `debtor`, `indebted`, `due`, `duty`; all have POS metadata. Report separates owe's possessive root and own relationship from debt/due/duty Latin-French semantic neighbors. No production changes.

## 2026-12-12: borrow-family lexical and POS audit

Added `docs/BORROW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 74 candidates. Three active: `borrow`, `borrowing`, `borrower`; all have POS metadata. No metadata-only candidates. Report records Old English borgian's meaning reversal, borrower agent noun, and distinction from lend. No production changes.


## 2026-12-12: charge-family lexical and POS audit

Added `docs/CHARGE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 99 candidates. Two active: `charge`, `charged`; both have POS metadata. No metadata-only candidates. Report records Old French chargier/Latin carricare history, chargeable and charger, and charging-device compounds. No production changes.

## 2026-12-12: cost-family lexical and POS audit

Added `docs/COST_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 111 candidates. Four active: `cost`, `costs`, `costing`, `costly`; all have POS metadata. No metadata-only candidates. Report records Old French/Latin constare origin, costly/costliness and costless branches, and cost-benefit/effective compounds. No production changes.

## 2026-12-12: price-family lexical and POS audit

Added `docs/PRICE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 125 candidates. Two active: `price`, `pricing`; both have POS metadata. No metadata-only candidates. Report records Old French/Latin pretium origin, noun-to-verb development, priceless/pricey and compounds, with praise/prize as related doublets. No production changes.


## 2026-12-12: save-family lexical and POS audit

Added `docs/SAVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 127 candidates. Four active: `save`, `saved`, `saving`, `savings`; all have POS metadata. Report distinguishes save (rescue/keep) from save (except), records Old French sauver/Latin salvus, saver and savings branches, and excludes safeguard from direct derivation. No production changes.

## 2026-12-12: waste-family lexical and POS audit

Added `docs/WASTE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 112 candidates. Only `waste` is active and has POS metadata. No metadata-only candidates. Report records Anglo-French/Latin vastare origin, wasteful/wastage/wastrel derivations and compounds. No production changes.

## 2026-12-12: spare-family lexical and POS audit

Added `docs/SPARE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 92 candidates. Only `spare` is active and has POS metadata. No metadata-only candidates. Report records Old English sparian, sparing/sparingly/unsparing branches, and spare noun/compound forms. No production changes.


## 2026-12-12: clean-family lexical and POS audit

Added `docs/CLEAN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 116 candidates. Four active: `clean`, `cleaning`, `cleaner`, `cleanliness`; all have POS metadata. Report distinguishes clean adjective as historical head, later verb conversion, cleaner agent noun, and cleanliness via cleanly + -ness; cleanse is a related but separate verb. No production changes.

## 2026-12-12: clear-family lexical and POS audit

Added `docs/CLEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 129 candidates. Six active: `clear`, `cleared`, `clearing`, `unclear`, `clearly`, `clearance`; all have POS metadata. Report records Old French/Latin clarus, adjective-to-verb conversion, and -ly/-ance derivatives. No production changes.

## 2026-12-12: dirty-family lexical and POS audit

Added `docs/DIRTY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 137 candidates. Only `dirty` is active and has POS metadata. No metadata-only candidates. Report records dirty as dirt + -y adjective, later verb conversion, dirtiness, and phrase compounds. No production changes.


## 2026-12-12: hard-family lexical and POS audit

Added `docs/HARD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 118 candidates. Only `hard` is active and has POS metadata. No metadata-only candidates. Report records Old English heard/Proto-Germanic hardu, harden/hardness/hardship, and compound formations. No production changes.

## 2026-12-12: soft-family lexical and POS audit

Added `docs/SOFT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 116 candidates. Two active: `soft`, `softly`; both have POS metadata. No metadata-only candidates. Report records Old English softe, softness, soften/softener, and compounds. No production changes.

## 2026-12-12: strong-family lexical and POS audit

Added `docs/STRONG_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 98 candidates. Five active: `strong`, `strongly`, `strength`, `strengthen`, `strengthening`; all have POS metadata. Report distinguishes inherited strength with -itho from modern strong + -ly, and strengthen from strength + -en. No production changes.


## 2026-12-12: weak-family lexical and POS audit

Added `docs/WEAK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 64 candidates. Three active: `weak`, `weakness`, `weakened`; all have POS metadata. Report records the Old Norse veikr origin, weakness suffixation, weaken formation and compounds. No production changes.

## 2026-12-12: light-family lexical and POS audit

Added `docs/LIGHT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 136 candidates. Five active: `light`, `lighting`, `lighter`, `lightly`, `lighten`; all have POS metadata. Report distinguishes light (weight) from light (illumination), lighter homographs, and two separate lighten branches. No production changes.

## 2026-12-12: dark-family lexical and POS audit

Added `docs/DARK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 114 candidates. Three active: `dark`, `darkness`, `darkened`; all have POS metadata. Report records Old English deorc, darkness/darkly/darken derivation and darkling's historical morphology. No production changes.


## 2026-12-12: hot-family lexical and POS audit

Added `docs/HOT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 137 candidates. Only `hot` is active and has POS metadata. No metadata-only candidates. Report records Old English hāt, hotness/hotly as absent derivatives, and compounds including hothead/hotshot/hotspot. No production changes.

## 2026-12-12: cold-family lexical and POS audit

Added `docs/COLD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 168 candidates. Only `cold` is active and has POS metadata. No metadata-only candidates. Report records Old English cald/ceald, PIE gel-, coldness/coldly as absent derivatives, and compounds. No production changes.

## 2026-12-12: warm-family lexical and POS audit

Added `docs/WARM_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 101 candidates. Three active: `warm`, `warmth`, `warming`; all have POS metadata. Report distinguishes Old English wearm, warmth's inherited -th formation, warm/war ming verb, and compounds. No production changes.


## 2026-12-12: start-family lexical and POS audit

Added `docs/START_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 111 candidates. Three active: `start`, `starting`, `startled`; all have POS metadata. No metadata-only candidates. Report records Old English/Proto-Germanic leap sense, startup from start up, and startle as a frequentative branch. No production changes.

## 2026-12-12: stop-family lexical and POS audit

Added `docs/STOP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 105 candidates. Three active: `stop`, `stopped`, `stopping`; all have POS metadata. No metadata-only candidates. Report records West Germanic/possible Vulgar Latin origin, stopper as absent agent noun, stopover phrase noun and compounds. No production changes.

## 2026-12-12: continue-family lexical and POS audit

Added `docs/CONTINUE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 88 candidates. Seven active: `continue`, `continued`, `continuing`, `continuously`, `continuous`, `continuity`, `continuance`; all have POS metadata. No metadata-only candidates. Report distinguishes Latin continuare/continuus and French/Latin noun/adjective borrowings from productive suffixation. No production changes.


## 2026-12-12: carry-family lexical and POS audit

Added `docs/CARRY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 106 candidates. Two active: `carry`, `carrier`; both have POS metadata. No metadata-only candidates. Report records Anglo-French/Latin carricare route, carrier agent noun, and carry-on/carryover phrase compounds. No production changes.

## 2026-12-12: hold-family lexical and POS audit

Added `docs/HOLD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 118 candidates. Three active: `hold`, `held`, `holder`; all have POS metadata. No metadata-only candidates. Report records Old English haldan, held replacing older forms, holder agent noun, and ship's hold as a false-positive homograph. No production changes.

## 2026-12-12: keep-family lexical and POS audit

Added `docs/KEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 139 candidates. Four active: `keep`, `keeping`, `keeper`, `housekeeper`; all have POS metadata. No metadata-only candidates. Report records Old English cepan, keeper agent noun, housekeeper/bookkeeper compounds and back-formations, and fortified keep as a separate lexical branch. No production changes.


## 2026-12-12: build-family lexical and POS audit

Added `docs/BUILD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 75 candidates. Five active: `build`, `built`, `building`, `builder`, `buildup`; all have POS metadata. Report records Old English byldan from bold “house,” built's -t past participle, builder agent noun, and buildup from build up. No production changes.

## 2026-12-12: break-family lexical and POS audit

Added `docs/BREAK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 151 candidates. Six active: `break`, `broke`, `broken`, `breakthrough`, `breakdown`, `breakfast`; all have POS metadata. Report records Old English brecan, strong paradigm, breakfast as break + fast, and breakthrough/breakdown from phrasal verbs. No production changes.

## 2026-12-12: grow-family lexical and POS audit

Added `docs/GROW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 119 candidates. Three active: `grow`, `growing`, `growth`; all have POS metadata. Report records Old English growan, grow/grew/grown, growth + -th, and grower as a missing agent noun. No production changes.


## 2026-12-12: fall-family lexical and POS audit

Added `docs/FALL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 156 candidates. Five active: `fall`, `falls`, `fell`, `fallen`, `falling`; all have POS metadata. Report records Old English feallan, fall/fell/fallen, the multiple unrelated fell homographs, and fall-out/fall-through phrase nouns. No production changes.

## 2026-12-12: fly-family lexical and POS audit

Added `docs/FLY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 173 candidates. Three active: `fly`, `flies`, `flying`; all have POS metadata. Report distinguishes the flight verb, insect noun, flap noun and slang adjective, with flyer/flier agent noun and compound branches; fly and flee are not cognate. No production changes.


## 2026-12-12: eat-family lexical and POS audit

Added `docs/EAT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 93 candidates. Three active: `eat`, `ate`, `eating`; all have POS metadata. Report records Old English etan, eat/ate/eaten, eater agent noun, eatable and eatery formations, and idiomatic phrases. No production changes.

## 2026-12-12: drink-family lexical and POS audit

Added `docs/DRINK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 110 candidates. Four active: `drink`, `drunk`, `drinking`, `drunkenness`; all have POS metadata. Report records Old English drincan, drank/drunk, drunken/ness layered derivation, drinker as absent agent noun and compounds. No production changes.

## 2026-12-12: cook-family lexical and POS audit

Added `docs/COOK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 116 candidates. Three active: `cook`, `cooked`, `cooking`; all have POS metadata. No metadata-only candidates. Report records Latin coquus origin, noun-to-verb development, cooker as absent agent/instrument noun, cookery and compounds. No production changes.


## 2026-12-12: sleep-family lexical and POS audit

Added `docs/SLEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 112 candidates. Three active: `sleep`, `sleeping`, `sleepy`; all have POS metadata. Report records Old English slæpan/slæp, slept paradigm, sleeper agent noun, sleepy/sleepless branches and compounds. No production changes.

## 2026-12-12: wake-family lexical and POS audit

Added `docs/WAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 102 candidates. Two active: `wake`, `waking`; both have POS metadata. Report distinguishes the Old English verb merger, woke/woken forms, wakeful branch, and ship's wake as a separate borrowing. No production changes.

## 2026-12-12: dream-family lexical and POS audit

Added `docs/DREAM_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 120 candidates. Three active: `dream`, `dreamed`, `dreamer`; all have POS metadata. Report records the Old English dream “joy/music” sense and Middle English sleep-vision shift, dream/dreamt variants, dreamer agent noun, and compound branches. No production changes.


## 2026-12-12: teach-family lexical and POS audit

Added `docs/TEACH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 105 candidates. Three active: `teach`, `teaching`, `teacher`; all have POS metadata. Report records Old English tæcan “show/point out,” taught irregular inflection, teacher agent noun, teachable/teachability, and distinction from learn/læran. No production changes.

## 2026-12-12: learn-family lexical and POS audit

Added `docs/LEARN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 125 candidates. Three active: `learn`, `learning`, `learner`; all have POS metadata. Report records Old English leornian, learned/learnt variants, learning verbal noun, learner agent noun, unlearn, and distinction from teach. No production changes.

## 2026-12-12: study-family lexical and POS audit

Added `docs/STUDY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 148 candidates. Two active: `study`, `studied`; both have POS metadata. No metadata-only candidates. Report records Old French/Latin studium route, studious branch, student as a separate borrowing, and study compounds. No production changes.


## 2026-12-12: love-family lexical and POS audit

Added `docs/LOVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 108 candidates. Four active: `love`, `loving`, `lover`, `lovely`; all have POS metadata. Report records Old English lufu/lufian, lover agent noun, lovely from love + -ly, loveliness from lovely + -ness, and loveless branch. No production changes.

## 2026-12-12: hate-family lexical and POS audit

Added `docs/HATE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 108 candidates. Only `hate` is active and has POS metadata. No metadata-only candidates. Report records Old English hatian/hete, hateful/hater/hatred branches and hate mail/crime/speech compounds. No production changes.

## 2026-12-12: fear-family lexical and POS audit

Added `docs/FEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 80 candidates. Two active: `fear`, `fearful`; both have POS metadata. No metadata-only candidates. Report distinguishes noun/verb histories, fearful/fearless/fearsome branches, and afraid as an unrelated French/Vulgar Latin-derived adjective. No production changes.


## 2026-12-12: happy-family lexical and POS audit

Added `docs/HAPPY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 102 candidates. Six active: `happy`, `happily`, `happiness`, `happen`, `happening`, `unhappy`; all have POS metadata. Report distinguishes happy = hap + -y from happen/happening, which share older hap history but are not direct derivatives of happy. No production changes.

## 2026-12-12: sad-family lexical and POS audit

Added `docs/SAD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 94 candidates. Three active: `sad`, `sadly`, `sadness`; all have POS metadata. Report records Old English sæd “sated/full,” the semantic shift to sorrow, -ly/-ness forms and sadden as a missing candidate. No production changes.

## 2026-12-12: joy-family lexical and POS audit

Added `docs/JOY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 88 candidates. Only `joy` is active and has POS metadata. No metadata-only candidates. Report records Old French joie/Latin gaudere origin, joy verb, joyful/joyless/joyous derivatives and joyride compound. No production changes.


## 2026-12-12: angry-family lexical and POS audit

Added `docs/ANGRY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 94 candidates. Three active: `angry`, `anger`, `angered`; all have POS metadata. Report confirms anger → angry (-y), angry → angrily (-ly), and Old Norse angr origin. No production changes.

## 2026-12-12: anger-family lexical and POS audit

Added `docs/ANGER_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 101 candidates. Two active: `anger`, `angered`; both have POS metadata. Report records Old Norse angra/angr origin, anger's noun/verb branches and compounds. No production changes.

## 2026-12-12: calm-family lexical and POS audit

Added `docs/CALM_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 94 candidates. Two active: `calm`, `calmly`; both have POS metadata. No metadata-only candidates. Report records the Old French/Italian/Greek cauma path, calm noun/verb conversion, calmly/calmness and becalm/calmative. No production changes.


## 2026-12-12: brave-family lexical and POS audit

Added `docs/BRAVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 75 candidates. Only `brave` is active and has POS metadata. No metadata-only candidates. Report records French/Italian borrowing, adjective-to-noun/verb conversion, bravely and bravery as distinct branches. No production changes.

## 2026-12-12: bold-family lexical and POS audit

Added `docs/BOLD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 96 candidates. Two active: `bold`, `boldly`; both have POS metadata. No metadata-only candidates. Report records Old English beald, noun conversion, boldness/bolden as missing candidates and boldface compounds. No production changes.

## 2026-12-12: kind-family lexical and POS audit

Added `docs/KIND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 84 candidates. Three active: `kind`, `kindly`, `kindness`; all have POS metadata. No metadata-only candidates. Report distinguishes noun/adjective etymologies and identifies kindred (kin + -rede) and kindergarten (German Kind + Garten) as false positives. No production changes.


## 2026-12-12: gentle-family lexical and POS audit

Added `docs/GENTLE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Three active: `gentle`, `gently`, `gentleman`; all have POS metadata. Report records Old French/Latin gentilis origin, gentle + -ly/-ness, gentleman/gentlewoman compounds and gentlewoman/gentry branches. No production changes.

## 2026-12-12: polite-family lexical and POS audit

Added `docs/POLITE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 74 candidates. Only `polite` is active and has POS metadata. No metadata-only candidates. Report records Latin politus/polire origin, polite + -ly/-ness, impolite and politesse as a later French borrowing. No production changes.

## 2026-12-12: rude-family lexical and POS audit

Added `docs/RUDE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. No active vocabulary entries; `rude` exists in metadata only with adjective POS. Report records Old French/Latin rudis origin, rudely/rudeness, and rudiment/erudite as related but separate branches. Flagged for metadata/vocabulary reconciliation review. No production changes.


## 2026-12-12: rich-family lexical and POS audit

Added `docs/RICH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 90 candidates. Two active: `rich`, `enrich`; both have POS metadata. Report records Old English rīce, Celtic/Germanic power/rule origin, enrich from Old French enrichir, and riches as a separate French noun borrowing. No production changes.

## 2026-12-12: poor-family lexical and POS audit

Added `docs/POOR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 114 candidates. Only `poor` is active and has POS metadata. No metadata-only candidates. Report records Old French povre/Latin pauper, poorly/poorness and separate poverty/impoverish branches. No production changes.

## 2026-12-12: wealth-family lexical and POS audit

Added `docs/WEALTH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 132 candidates. Only `wealth` is active and has POS metadata. No metadata-only candidates. Report records weal + -th origin, wealthy derivatives, and wealth compounds; distinguishes wealth from rich etymologically. No production changes.


## 2026-12-12: good-family lexical and POS audit

Added `docs/GOOD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 116 candidates. Three active: `good`, `better`, `best`; all have POS metadata. Report records Old English gōd, suppletive comparative/superlative from a distinct Germanic root, goodness/goodly, and betterment from the verb. No production changes.

## 2026-12-12: bad-family lexical and POS audit

Added `docs/BAD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 100 candidates. Four active: `bad`, `worse`, `worst`, `badly`; all have POS metadata. Report records uncertain bad origin and the historical suppletive worse/worst forms from the old evil/ill paradigm, plus badly/badness. No production changes.

## 2026-12-12: better-family lexical and POS audit

Added `docs/BETTER_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 82 candidates. Only `better` is active and has POS metadata. Report records the *bat- comparative/verb branch, betterment, and bettor as a separate homograph. No production changes.


## 2026-12-12: old-family lexical and POS audit

Added `docs/OLD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 109 candidates. Only `old` is active and has POS metadata. No metadata-only candidates. Report records Old English ald/eald, oldness, olden, old-fashioned and elder/eldest comparison forms. No production changes.

## 2026-12-12: new-family lexical and POS audit

Added `docs/NEW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 135 candidates. Five active: `new`, `newly`, `renewed`, `newborn`, `newspaper`; all have POS metadata. `renew` is metadata-only (verb). Report distinguishes new + -ly, re- + new, new + born, and newspaper = news + paper. No production changes.

## 2026-12-12: young-family lexical and POS audit

Added `docs/YOUNG_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 105 candidates. Two active: `young`, `younger`; both have POS metadata. No metadata-only candidates. Report records Old English geong, youngling/youngster, and compound expressions; young and old are separate roots. No production changes.


## 2026-12-12: near-family lexical and POS audit

Added `docs/NEAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 97 candidates. Four active: `near`, `nearer`, `nearest`, `nearby`; all have POS metadata. Report records near's original comparative status, later positive use, nearly/nearness, and nearby = near + by. No production changes.

## 2026-12-12: far-family lexical and POS audit

Added `docs/FAR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 114 candidates. Eight active: `far`, `farther`, `farthest`, `further`, `farmland`, `farmer`, `farming`, `farm`; all have POS metadata. Report distinguishes the far/further comparative forms from the unrelated farm/farmer/farmland substring controls. No production changes.

## 2026-12-12: high-family lexical and POS audit

Added `docs/HIGH_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 162 candidates. Four active: `high`, `higher`, `highly`, `highness`; all have POS metadata. Report records Old English heah, comparative, -ly/-ness branches, and compound families. No production changes.

## 2026-12-12: low-family lexical and POS audit

Added `docs/LOW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 139 candidates. Three active: `low`, `lower`, `lowest`; all have POS metadata. Report records probable Old Norse lagr origin, lowly/lowness derivatives, comparative forms and compounds. No production changes.


## 2026-12-12: big-family lexical and POS audit

Added `docs/BIG_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 121 candidates. Two active: `big`, `bigger`; both have POS metadata. Report records obscure possibly Scandinavian origin, bigger/biggest inflections, bigly/bigness, and compounds. No production changes.

## 2026-12-12: small-family lexical and POS audit

Added `docs/SMALL_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 113 candidates. Two active: `small`, `smaller`; both have POS metadata. Report records Old English smæl “thin, slender, narrow,” comparative/superlative and smallness, plus compound expressions. No production changes.

## 2026-12-12: large-family lexical and POS audit

Added `docs/LARGE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 106 candidates. Five active: `large`, `largely`, `enlarge`, `enlarged`, `enlargement`; all have POS metadata. Report records Old French/Latin largus, obsolete large verb, enlarge from Old French en + large, and enlargement from enlarge + -ment. No production changes.

## 2026-12-12: little-family lexical and POS audit

Added `docs/LITTLE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 86 candidates. Only `little` is active and has POS metadata. No metadata-only candidates. Report records Old English lytel, less/least comparison, littleness, verb little, and compound expressions. No production changes.


## 2026-12-12: quick-family lexical and POS audit

Added `docs/QUICK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 121 candidates. Three active: `quick`, `quicker`, `quickly`; all have POS metadata. Report records Old English cwic “alive,” semantic development to speed, quickness/quicken as missing candidates and compounds. No production changes.

## 2026-12-12: slow-family lexical and POS audit

Added `docs/SLOW_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 109 candidates. Three active: `slow`, `slower`, `slowly`; all have POS metadata. Report records Old English slaw, later verb re-formation, slowly/slowness and slow-down phrase noun. No production changes.

## 2026-12-12: early-family lexical and POS audit

Added `docs/EARLY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 77 candidates. Two active: `early`, `earlier`; both have POS metadata. Report records Old English ærlice/ærlic, ær + -lice, and earliest as absent. No production changes.

## 2026-12-12: late-family lexical and POS audit

Added `docs/LATE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 87 candidates. Three active: `late`, `later`, `latest`; all have POS metadata. Report records Old English læt, original slow/sluggish sense, comparison paradigm and lately/lateness branches. No production changes.


## 2026-12-12: easy-family lexical and POS audit

Added `docs/EASY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 100 candidates. Three active: `easy`, `easily`, `uneasy`; all have POS metadata. Report records Old French aisie, easy/easily, uneasy and compounds; ease is the historical source, not a derivative of easy. No production changes.

## 2026-12-12: difficult-family lexical and POS audit

Added `docs/DIFFICULT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 74 candidates. Two active: `difficult`, `difficulty`; both have POS metadata. Report confirms difficulty is historically earlier and difficult is an apparent back-formation; both derive from Latin difficilis. No production changes.

## 2026-12-12: simple-family lexical and POS audit

Added `docs/SIMPLE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 94 candidates. Four active: `simple`, `simply`, `simplicity`, `simplified`; all have POS metadata. `simplify` is metadata-only (verb). Report records Old French/Latin simplex, simplify from French/Medieval Latin, simplicity as borrowed noun, and simplification branch. No production changes.

## 2026-12-12: complex-family lexical and POS audit

Added `docs/COMPLEX_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md`. Checked 93 candidates. Two active: `complex`, `complexity`; both have POS metadata. Report records French/Latin complexus, complexity + -ity, complexify/complexification as absent candidates and technical compounds. No production changes.


## 2026-12-12: Put-family lexical and POS audit

Verified `docs/PUT_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` on the research branch. The report audits 86 candidates and records active entries with POS metadata, including `put`, `putative`, `input`, `output`, `reputation`, `disreputable`, `computer`, `impute`, and `deputy`. It distinguishes inflectional forms, lexicalized input/output formations, and spelling-based false positives. Research-only; no production or `main` changes.


## 2026-12-12: named-family graph-gap and participle-boundary follow-up

Added `docs/NAMED_FAMILY_GRAPH_GAPS_AND_PARTICIPLE_BOUNDARIES_2026-12-12.md` from the successful run #1291 audit. The 31 named families contain 332 expected spellings; 328 occur in the exploratory graph. The four absent forms are `disorganized`, `underdeveloped`, `redeveloped`, and `mismanaged`; exact Boku coverage shows all four absent from active vocabulary and POS metadata. Oxford/Cambridge evidence identifies the first two as lexical adjectives and the latter two as inflected participle forms. The `necessary`, `form`, and `develop` families span multiple exploratory clusters and remain separate pending review. No production changes.


## 2026-12-12: Research direction changed to dataset integration

The active priority has changed from manual word-family investigations to systematic integration research over the three resources supplied in the Boku project: MorphyNet, Fixie English Morpheme Segmentation Lexicon, and MorphoSeg English. Earlier family research, source notes, evidence ledgers, graph outputs, and human decisions are preserved; this change does not discard or supersede their evidentiary value.

- Added [DATASET_INTEGRATION_AUDIT_AND_PLAN_2026-12-12.md](docs/DATASET_INTEGRATION_AUDIT_AND_PLAN_2026-12-12.md).
- Added [DATASET_INTEGRATION_PROGRESS_2026-12-12.md](docs/DATASET_INTEGRATION_PROGRESS_2026-12-12.md).
- Added [dataset_source_manifest_2026-12-12.json](data/research/dataset_source_manifest_2026-12-12.json) with upload hashes, declared licence, lineage, and split metadata.
- MorphyNet's uploaded English TSV contains 225,131 rows. A case-insensitive exact join against current Boku vocabulary found 10,294 of 10,865 Boku words among MorphyNet base/derived forms; 3,441 directed rows have both endpoints in Boku vocabulary. These remain candidates, not approved edges.
- Fixie's 8,740 segmentation records and 171 affix sense/class records were inspected. Fixie explicitly derives its segmentation data from MorphyNet; it must not count as independent confirmation of those relationships.
- MorphoSeg's current dataset metadata declares 364,153 rows, but its README prose still describes an older 275,836-row version. The upload contains an extra unlisted `val` Parquet file. The Parquet files have been checksummed, but row-level parsing remains blocked until a compatible reader is available.
- All three datasets declare CC BY-SA 3.0. The audit records required attribution and share-alike handling and flags the separate unresolved question of Boku's combined dataset licensing.
- The legacy word-family workflow's automatic push trigger was paused by switching it to manual dispatch only. Run #1298 was already in progress and could not be cancelled through the available GitHub connection. No new manual family runs will be started.
- No vocabulary, metadata, family memberships, learner-facing UI, production graph, or `main` data were changed.
- Current overall dataset-integration progress: 27%. See the progress tracker for task-by-task status and blockers.

- Added a row-preserving MorphyNet-to-Boku candidate edge sidecar containing 3,441 raw rows (3,214 normalized word pairs); 215 pair groups preserve multiple recorded analyses. Every row is unreviewed.
- Added a separate coverage gap sidecar listing 571 Boku vocabulary words not found as MorphyNet base/derived forms. Absence is not an import/rejection decision.
- The 3,441 candidate rows include 207 rows joining two curated family members across any groups, of which 132 connect members of the same curated group. No edge was approved.
- Updated overall dataset-integration progress to 35%. No production data or `main` changed.

- Extended the MorphyNet-to-Boku candidate sidecar with explicit flags for multiple analyses, self-edges, unknown POS, reverse-pair collisions, and same-curated-family membership.
- Added `data/research/morphynet_boku_conflict_review_queue_2026-12-12.json` with 234 flagged normalized pair groups; this includes 215 multiple-analysis groups, 1 self-edge group, 26 unknown-POS groups, and 5 reverse-pair groups (categories may overlap). All records remain unreviewed.
- Cross-checked Fixie against Boku's two existing verified morphology annotations: beautiful and beautifully have matching layered segmentations. Recorded the separate/separation synchronic-segmentation versus historical-borrowing conflict; the direct modern derivation remains pending.
- Overall dataset-integration progress is now 41%. No vocabulary, metadata, family membership, production graph, or `main` changed.

- Added `data/research/dataset_integration_case_studies_2026-12-12.json` with source-row-linked examples for beautiful/beautifully agreement, the separation segmentation-versus-etymology conflict, and derivation/inflection/spelling-alternation boundaries.
- Added `schemas/dataset-morphology-source-assertion.schema.json`, a research-only draft schema for source-attributed directed relations, segmentations, and affix glosses. It requires source hashes, record IDs, licence, lineage, and explicit review state.
- Overall dataset-integration progress is now 42%. No production data or `main` changed.

- Fixie-to-Boku targeted family overlap: 5 of 30 separate-family forms occur in the segmentation CSV (separated, separates, separating, separately, separation). Three are inflectional; separately is a derivational adverb; separation remains a historical/synchronic conflict.
- The Fixie compact lexicon has 3,769 root entries and 171 affix sense records; its segmented word map plus known-no-complex-analysis and withheld-analysis lists cover 29,215 distinct spellings. Segmented words include 8,740 root tokens, 904 prefix tokens, 3,309 derivational suffix tokens, and 6,014 inflectional suffix tokens.
- Marked the Dec 9 MorphyNet pilot's 9,614-word Boku baseline as historical; current comparison uses the 10,865-word snapshot. Earlier pilot coverage percentages must be recomputed before reuse.
- Overall dataset-integration progress is now 43%.

- MorphoSeg's three current Parquet splits were verified against the upstream v7 LFS hashes and the declared 9,340,203-byte download size. The archive's extra `val` file remains unlisted and excluded.
- MorphoSeg viewer inspection confirms `segment_roles` is null, `segment_pos` carries segment-role labels, and the data includes single-base records, compounds, interfixes, technical/etymological analyses, and incomplete role annotations. The dataset card explicitly warns about stripped sense context, homograph ambiguity, historical analyses, and inconsistent affix notation.
- Added the separate upstream MorphyNet English inflectional file to the manifest as available but not uploaded; current work still uses only the user's derivational TSV.
- Overall dataset-integration progress is now 49%.

- Completed per-dataset attribution strings and CC BY-SA 3.0 licence URIs in `data/research/dataset_source_manifest_2026-12-12.json`.
- Overall dataset-integration progress is now 50%. MorphoSeg row-level parsing and complete Fixie/MorphoSeg-to-Boku joins remain outstanding.


## 2026-12-14: MorphoSeg pinned Parquet audit pipeline

Prepared the first executable MorphoSeg-to-Boku row-level audit. Pinned the dataset to Hugging Face commit `b09130939d0e3fa453e50e80617f9383a0e6fd29`; schema and three declared split hashes are checked before parsing. Added a research-only script, unit tests, and a separate GitHub Actions workflow. The audit preserves original segmentation records and exports Boku-matched rows plus competing analyses without inferring derivational parentage. The extra unlisted `val` split is excluded. CI execution and generated metrics are pending; no production data or `main` changes.

## 2026-12-14: MorphoSeg full row-level integration milestone

Completed a reproducible v7 parse of all 364,153 declared MorphoSeg rows. All three pinned Parquet hashes and row counts passed. 8,687/10,865 Boku vocabulary forms matched across 9,440 source rows; 155/188 active curated-family forms matched, with 33 gaps saved separately. Case-only variants were separated from structural ambiguity: zero structurally distinct alternatives remain among matched Boku forms, while 683 capitalization-only groups and 11 exact duplicate rows are recorded. Source quality: segment_roles is null throughout; segment_pos holds segment-role labels; 20 segment_pos length mismatches and 969 original_segments length mismatches occur dataset-wide (one each in Boku-matched rows). Exported 9,440 source-attributed segmentation assertions passed the existing JSON Schema. CI run 49215357358 succeeded; artifact 16717624782. All assertions remain unreviewed, unresolved and research-only. No production data or main changes.

## 2026-12-14: Fixie–MorphoSeg cross-source comparison milestone

Pinned Fixie v1.0 to Hugging Face revision `fd619a80317b66db947ca4a2b86b62dcb657c1ea`. The 8,740-row public CSV passed exact SHA-256 comparison against the uploaded source manifest. MorphoSeg v7 and Fixie share Wiktionary-derived lineage through different processing paths, so their agreement is correlated rather than independent. Cross-source comparison found 7,566 overlapping word forms (86.57%) and 1,174 Fixie forms absent from MorphoSeg. Of overlapping forms, 5,832 matched both underlying morpheme sequence and roles; 796 had role agreement only; 36 underlying agreement with role disagreement/unknown; 900 neither; 2 incomplete. Among Boku words present in all three sources, 1,834/2,412 matched both dimensions and 578 were queued. Among 107 active curated-family forms present in Fixie, 73 both matched and 34 entered the curated conflict queue. CI run 49216074065 succeeded; artifact 16718417662. All comparisons remain research-only.

## 2026-12-14: Curated-family cross-source conflict triage

Added provisional cause-based triage for all 34 Fixie/MorphoSeg curated-family conflicts: 10 coverage gaps, 8 orthographic/allomorphic differences, 8 base-versus-affix boundary differences, 4 prefix/root reanalyses, 2 boundary-encoding/atomic-base cases, 1 suffix decomposition difference, and 1 prefix-versus-atomic-base case. Each record retains both source sequences and remains `needs_review`; no source is preferred and no production edge is approved. Triage file: `data/research/fixie_morphoseg_curated_family_conflict_triage_2026-12-14.json`. Overall dataset-integration progress: 60%.

## 2026-12-14: Independent evidence added to priority conflict triage

Added external spelling/lexical references to 8 priority curated-family differences. Cambridge spelling guidance supports the final-e + -d surface spelling for activated, educated and moved; NSW/OCR guidance supports the -sion form in decision; Etymonline/Wiktionary derive employment from employ + -ment and Etymonline derives strengthen from strength + -en. The MorphoSeg employe and strong_th forms remain flagged for source-level review. No automatic corrections or approvals.

## 2026-12-14: External evidence for remaining curated-family conflicts

Added external evidence for dependent/different (-ent), impossible (assimilated in-/im-), possibility (-ity), training (verbal noun from train), known (irregular participle), varied (regular -ed inflection with y→i), information/informed (immediate inform base vs deeper in- + form analysis), and irresponsible/responsibility (immediate responsible base vs deeper response + -ible analysis). Usage and variation remain unresolved as direct English derivations. No source rows or edges were changed; all review records remain unapproved.

## 2026-12-14: MorphoSeg underscore-encoding audit

Added a source-wide audit of underscore-bearing `original_segments` and a regression test ensuring they remain opaque. 7,448 source rows contain such tokens; 209 Boku-matched forms are affected. Common tokens include `gen_ese_is`, `act_ion`, `see_th`, `strong_th`, `ad_opt`, `ad_rest`, and `grow_th`. The public dataset card does not define underscore semantics. All source tokens are preserved; no hidden sub-boundary is inferred. CI run 49216691217 passed with artifact 16718827931.

## 2026-12-14: Boku three-source metadata-gap separation

Refined the 578-row Fixie/MorphoSeg Boku queue into 563 substantive conflicts and 15 role-metadata gaps (14 partial labels, one no usable labels). The latter are no longer counted as linguistic disagreements. Dataset-wide, 5,560 segment_pos elements are null across 4,554 rows; Boku-matched MorphoSeg rows contain 91 null elements across 78 rows. All 578 queue rows are wiki_morph with no subcategory override. CI run 49217081582 passed with artifact 16718439448.

## 2026-12-14: Automated Boku conflict-cause classification

Automated provisional routing of the 578-row Boku queue: 163 suffix-form/allomorph, 41 underscore encoding, 12 root-form/allomorph, 9 mixed token, 1 hyphen-marker-only, 308 segmentation-depth, 29 same-count structural, and 15 role-metadata gaps. The 34 curated-family conflicts classify as 10 coverage gaps, 14 segmentation-depth, 4 suffix-form/allomorph, 2 root-form/allomorph, and 4 underscore-encoding. All queue records are wiki_morph with no subcategory override. CI run 49217572874 passed; artifact 16719776476.

## 2026-12-14: Evidence-based dispositions for curated-family conflicts

Added per-word provisional dispositions for all 34 curated-family conflicts. The categories are 10 coverage gaps, 4 likely surface/allomorph conventions, 2 likely source-form anomalies (employment/unemployment), 4 unresolved underscore encodings, and 14 segmentation-depth/prefix/inflection cases. External references support multiple compatible analysis levels; known and varied are inflectional, while usage and variation remain uncertain as immediate English derivations. Persistent file: data/research/fixie_morphoseg_curated_family_review_dispositions_2026-12-14.json. All records remain unreviewed and no edges are approved.

## 2026-12-14: Independent evidence for root and mixed-token conflicts

Reviewed 21 root/mixed Boku disagreements. Seven analyses were better supported by MorphoSeg, seven by Fixie, two (broker/brokerage) were suspect in both sources, four were compatible prefix allomorphs, and one (designation) remained unresolved. Independent sources identify broker as a borrowing from Anglo-French brocour and brokerage as broker + -age; they also support employ + -ment, bureau + -cracy, handle + -ing, and wrestle + -ing. Full review notes and sources: data/research/fixie_morphoseg_boku_root_mixed_review_2026-12-14.json. No production decisions made.

## 2026-12-14: Suffix-form conflict review

Reviewed all 163 suffix-form differences: 148 -ed/-d final-e spellings, 9 -ion/-sion nominalizer forms, 3 plural -s/-ies spellings, and 3 other cases (consumption, factual, reflection). The first 160 are standard spelling/allomorph differences; external sources support MorphoSeg -tion in consumption, Fixie -ual in factual, and MorphoSeg -ion in reflection. Full evidence: data/research/fixie_morphoseg_suffix_difference_review_2026-12-14.json.

## 2026-12-14: Segmentation-depth review checkpoint

Analyzed the 344 structural Boku cross-source cases: 7 underscore-encoding, 29 same-segment-count boundary/role differences, and 308 segment-count differences. Of the 308, 163 are Fixie multi-morpheme vs MorphoSeg single Base, 91 have more MorphoSeg segments, and 54 have fewer MorphoSeg segments but more than one. Detailed count pairs and examples: data/research/fixie_morphoseg_boku_segmentation_depth_review_2026-12-14.json. These are review-routing patterns, not correctness judgments.

## 2026-12-14: Review-queue terminology refinement

Changed the 563 non-metadata items from "true conflicts" to "non-metadata review cases" because the set includes spelling/allomorph conventions and compatible analysis-depth differences. 15 records are pure role-metadata gaps; accused and democracy have partial role labels alongside sequence/boundary differences. Updated summary field names and tests.

## 2026-12-14: Same-count structural review checkpoint

Triaged all 29 same-count structural differences into 12 compound/prefix boundary cases, 10 Greek combining-form/deeper-analysis cases, 3 -man compound/suffix cases, 3 trans- prefix role cases, and one partial-role metadata plus -ed/-d allomorph case (accused). Details: data/research/fixie_morphoseg_boku_same_count_review_2026-12-14.json. No source annotation or edge approved.