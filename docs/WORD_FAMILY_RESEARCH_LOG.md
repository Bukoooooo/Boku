# Word-family research log

## 2026-12-09: Generator v1
- Inspected the Boku vocabulary, metadata, and curated family schema on the research branch.
- Selected MorphyNet English derivational TSV as the first large-scale relationship source. Upstream reports 225,131 English derivational instances and CC BY-SA 3.0.
- Kept inflectional morphology out of the family graph.
- Added a standard-library-only generator that writes separate review artifacts and never edits live application data.
- Existing curated family membership remains a distinct seed relationship type.
- New forms are source-attested candidates, not automatically accepted dictionary entries.
- POS evidence is retained from source/target annotations and supplemented only by existing Boku metadata.
- Next: run against a pinned source snapshot, add lexical validation (Open English WordNet or compatible headword lists), inspect false merges, then review licensing before importing.


## 2026-12-09: Prefix validation correction and graph audit v1

- Reviewed the 272 edges quarantined by the first graph partition.
- Found a false-positive pattern: the validator required a prefix-derived target to end with the source base. This incorrectly flagged forms where the base remains inside a target that also adds a suffix, such as `account -> unaccountable`.
- Changed the screen to flag only when the source base is not present anywhere in the target. This is still only a surface-form diagnostic; it does not prove a relation is correct or incorrect.
- Added regression coverage for `account -> unaccountable` (base retained), `accelerate -> decelerate` (non-contiguous base, keep for review), and a generic placeholder edge `prefix -> petrodollar` (quarantine).
- Corrected full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48263277305.
- Latest artifact ID: `16264011056`.
- Updated graph counts: 6,027 exploratory clusters, 146 split source components, 202 quarantined cross-cluster edges, 136 clusters over 100 members, and 1,779 clusters with multiple Boku base candidates.
- 70 previously quarantined edges are now retained in graph connectivity because their source base occurs within the target. All 202 remaining quarantined edges are preserved as cross-cluster review links; none are deleted.
- No production files or the `main` branch were modified.
- Next: review the 202 remaining links and define a directed, evidence-preserving morphology graph. Connected components must remain an organizational aid, not the definition of a word family.


## 2026-12-09: Directed graph schema design

- Added `docs/DIRECTED_WORD_FAMILY_SCHEMA.md` as a research-only proposed data model.
- Chose a directed evidence-preserving graph rather than a flat connected-component family list.
- Nodes are lexical items keyed by normalized lemma + POS so identical spellings with different grammatical roles are not collapsed.
- Edges preserve source/target direction, POS, affix, dataset/version, source row, validation warnings, and review status.
- Family boundaries are explicit reviewed records, separate from exploratory connected components.
- Multiple parents and alternate derivational paths are allowed. Cycles are detected and reviewed, not silently deleted.
- The `necessary` / `necessity` example remains deliberately unresolved across two exploratory clusters: MorphyNet supplies `necessary -> necessarily`, `necessary -> unnecessary`, `unnecessary -> unnecessarily`, and `necessity -> necessitate`, but no direct edge connecting `necessary` with `necessity`.
- Next: implement a deterministic review-only graph exporter and test multi-POS nodes, multiple incoming edges, cycle detection, missing endpoints, and source provenance.


## 2026-12-09: Directed graph exporter v1

- Added `scripts/export_directed_word_family_graph.py` and `tests/test_export_directed_word_family_graph.py`.
- Added the exporter to the CI workflow and research artifact.
- Export uses POS-specific node IDs (`lemma#pos`), directed edges, stable IDs, original source rows, validation evidence, pinned source hash/license metadata, exploratory cluster membership, and preserved cross-cluster links.
- Ambiguous POS endpoints remain explicit `unknown` placeholder nodes with candidate POS values rather than being silently assigned to one POS.
- Curated Boku seed relationships retain their own attribution and are not incorrectly assigned MorphyNet's license or source hash.
- Multiple incoming edges are retained and counted; cycle edges are reported rather than removed.
- Added string-only surface triage to the 202 quarantined prefix edges. Counts: 16 generic placeholder sources, 35 near-base edit-distance-1, 43 near-base edit-distance-2, 96 distant stems, and 12 with no obvious surface alignment. These labels only prioritize review and are not morphological proof.
- Successful full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48266164256.
- Artifact ID: `16265955171`.
- Export counts: 138,385 nodes, 129,735 directed relationships, 6,027 exploratory clusters, 3,240 nodes with multiple incoming edges, six cycle edges, 163 unresolved-POS placeholders, and 202 cross-cluster review edges.
- Preliminary review of the three reciprocal loops is documented in `docs/WORD_FAMILY_CYCLE_REVIEW.md`.
- No production data or `main` changes.
- Next: manually review the 202 cross-cluster links and prioritize multiple-parent nodes before defining explicit family-boundary records.


## 2026-12-09: Categorized prefix review queue

- Added a separate `build/word-family-prefix-review.md` artifact containing every cross-cluster edge, grouped by a non-authoritative surface-form triage label.
- Each row includes source and target lemmas/POS, affix, MorphyNet source row, original component and cluster IDs, edit-distance hint, and validation warnings.
- Latest successful CI run with the review report: https://github.com/Bukoooooo/Boku/actions/runs/48266778308.
- Latest artifact ID: `16266545521`.
- Triage counts remain: 16 generic placeholder sources, 35 near-base edit-distance-1 candidates, 43 near-base edit-distance-2 candidates, 96 distant stems, and 12 with no obvious surface alignment.
- These labels are intended only to order manual review. They do not approve, reject, or rewrite any source relationship.
- No production files or `main` changes.


## 2026-12-09: Multiple-parent relationship review

- Added `build/word-family-multiple-parent-review.md` to the research artifact.
- The report lists all 73 nodes with three or more incoming edges and summarizes the 3,167 nodes with exactly two incoming edges.
- Current graph count: 3,240 nodes with multiple incoming edges; 614 nodes have multiple edge records from a parent already represented (617 additional records). These may be alternate affix analyses or repeated source evidence, not automatically duplicates or errors.
- Examples such as `beautification` can have legitimate paths from both `beauty` and `beautify`; the graph preserves both.
- Exported edges now preserve original POS annotations separately from the POS used to resolve the lexical node. An unknown source annotation is not silently rewritten.
- Latest successful CI run: https://github.com/Bukoooooo/Boku/actions/runs/48268260769.
- Latest artifact ID: `16265809278`.
- Next: review large clusters and multiple Boku anchors to define explicit family boundaries without collapsing legitimate alternate derivations.


## 2026-12-09: Anchor-separating and multi-parent bridge review

- Added articulation-point analysis to the directed graph export. It examines the undirected connectivity view only as a structural review aid.
- Added anchor-separating bridge analysis: remove a bridge node, inspect the remaining connected components, and record which Boku anchor lemmas fall on each side.
- Added a balance score for how many anchor lemmas are separated across the resulting components.
- Added a dedicated multi-parent bridge list for nodes that both separate Boku anchors and have multiple incoming source parents.
- Latest successful full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48271639625.
- Latest artifact ID: `16266039870`.
- Current structural review counts: 1,788 reviewed clusters contain articulation nodes; 15,608 potential bridge-node occurrences; 1,449 clusters contain anchor-separating bridges; 10,924 anchor-separating bridge-node occurrences; 423 clusters contain multi-parent anchor bridges (653 bridge-node occurrences).
- Case study: `cluster:2293:0` combines magnetic/electromagnetic and logic/logical anchors. `magnetologic#adjective` has two incoming paths, from `logic#adjective` via `magneto-` and from `magnetology#noun` via `-ic`. This is a candidate shared derivative / combining-form bridge, not permission to merge both entire families.
- Added `docs/WORD_FAMILY_BRIDGE_CASE_STUDY.md` with source rows and data-model implications.
- Next: research a source-backed inventory of English combining forms and compound-forming elements, then classify prefix-labelled edges without rewriting original source annotations.


## 2026-12-09: Combining-form candidate inventory and edge matching

- Added `data/research/combining_forms_candidates.json`, a 31-record research-only subset of LexiRoot's MIT-licensed morpheme inventory. The records include initial/final combining-form candidates, ambiguous prefix candidates, a bound-root candidate, and a free/clipped-base candidate.
- Preserved the LexiRoot source blob SHA and original positions/meanings/examples. Added `data/research/COMBINING_FORM_THIRD_PARTY_NOTICES.md` with LexiRoot and upstream MIT notices.
- Added `docs/COMBINING_FORM_RESEARCH.md`, documenting the distinction between ordinary affixes, bound roots, combining forms, and neoclassical compounds, plus license and source-quality limitations.
- Extended the directed graph exporter to annotate prefix-labelled edges whose morpheme matches a candidate form. The original MorphyNet `type` and `morpheme` remain unchanged; candidate labels are unreviewed and do not approve edges. Report terminology was clarified to 'morpheme-classification candidates' because not every inventory entry is a combining form.
- Initial match: 7,549 prefix edge records across 28 of the 31 candidate forms. Highest counts include `micro` (1,192), `bio` (919), `photo` (626), `neuro` (516), and `auto` (506).
- The match report is a triage queue, not 7,549 accepted relationships. The inventory itself does not create word-family edges.
- A first CI run passed tests and generated the report, but the artifact path was missing. The workflow was corrected to include the report, candidate JSON, and third-party notices in the artifact. The corrected run passed.
- Next: review the matched candidate forms and distinguish ordinary prefixes from combining forms on a per-morpheme basis. Do not apply a bulk reclassification.


- Corrected full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48274114746.
- Latest artifact ID: `16268217882`. Verified that it contains the 7,549-edge morpheme-classification review, candidate JSON, third-party notices, prefix review, cluster review, multiple-parent review, and WordNet sense reports.


## 2026-12-09: Explicit family-boundary review and learner graph projection

- Added `scripts/build_family_boundary_review.py`, a deterministic diagnostic queue builder using the existing exploratory cluster, anchor, articulation/bridge, and cross-cluster edge records.
- The queue covers all 6,027 clusters, all 146 split source components, and all 202 cross-cluster relationships. It preserves cluster/member/edge IDs, source rows, POS, affix annotations, and validation warnings.
- Triage priority is only a review-order aid. It does not accept, reject, merge, or split any lexical relationship or family.
- Added the empty human decision ledger `data/research/family_boundary_decisions.json`. It requires explicit family membership, one or more anchors, and individually accepted edge IDs. No automatic decisions are seeded.
- Added `scripts/build_word_family_trees.py`. It compiles only explicitly approved families, validates nodes and edge endpoints, excludes inflectional edges, blocks cycles, and preserves multiple incoming derivational paths.
- The initial learner-facing projection correctly contains zero families because no human-approved boundary decisions exist yet.
- Added tests for diagnostic-only queue behavior, empty-ledger safety, multi-parent preservation, and cycle blocking.
- Added both generators and their outputs to the research-only GitHub Actions workflow and artifact.
- Local validation: all three new unit tests passed; both new scripts passed Python bytecode compilation; both generators ran against the latest 138,401-node / 129,735-edge graph artifact. The review queue reports 6,027 clusters, 146 split source components, 202 cross-cluster edges, 1,449 clusters with anchor-separating bridges, and 423 with multi-parent anchor bridges.
- No production application data, app code, offline assets, or `main` branch were modified.
- Next: run the full repository test suite and CI workflow, then improve the learner graph schema and review experience based on the generated outputs.


## 2026-12-09: Boundary pipeline CI verification and artifact manifest correction

- Full research workflow run #571 succeeded: https://github.com/Bukoooooo/Boku/actions/runs/48318190411.
- The repository test suite, syntax checks, full source download/validation pipeline, boundary queue generator, learner graph compiler, and existing affix review steps all completed successfully.
- Artifact ID: `16293166378`.
- Post-run inspection caught a packaging omission: the workflow generated the boundary queue and learner graph successfully, but the upload-artifact path list did not yet include those five new outputs/ledger. The next workflow patch adds them explicitly so downloadable artifacts contain the new review work.
- The learner graph compiler is being hardened to emit complete lexical node records and use iterative cycle detection, avoiding recursion-depth failure for large reviewed families.
- `main` and production application files remain untouched.


## 2026-12-09: Boundary diagnostics artifact verified

- Corrected the workflow artifact manifest and completed full research workflow run #572 successfully: https://github.com/Bukoooooo/Boku/actions/runs/48318716896.
- Verified artifact ID `16292074592` contains the boundary-review JSON, boundary-review Markdown, learner graph JSON/Markdown, and the empty family-boundary decision ledger.
- Verified boundary queue output: 6,027 clusters prioritized, 146 split source components, 202 cross-cluster edges, 1,449 clusters with anchor-separating bridges, and 423 clusters with multi-parent anchor bridges.
- The learner graph output correctly contains zero approved families and zero emitted edges while the human decision ledger is empty.
- Hardened tree compilation with iterative cycle detection, complete lexical node records, anchor validation, duplicate edge-ID checks, and a regression test for a 1,305-node acyclic family.
- The research branch is 580 commits ahead of `main`, zero behind; `main` remains at its prior commit. No production files were changed.
- Next: make the boundary queue more useful for expert review by surfacing the actual separated anchor groups alongside each structural bridge hint. These remain diagnostic signals, not approval decisions.


## 2026-12-09: POS-specific anchor-group correction

- Run #573 completed successfully: https://github.com/Bukoooooo/Boku/actions/runs/48319480290.
- Verified the boundary review artifact includes bridge-node details and separated anchor groups for the 1,449 clusters with anchor-separating bridge hints.
- During inspection, found that the original bridge report reduced anchors to spelling lemmas. Since the graph deliberately distinguishes POS-specific nodes, identical spellings such as `act#noun` and `act#verb` could appear as repeated indistinguishable labels across separated components.
- Corrected anchor-group reporting to preserve exact POS-specific node IDs and added a separate count of separated anchor nodes alongside distinct lemmas.
- Added a regression test where the same spelling appears as both noun and adjective on different sides of a bridge.
- No family decisions or relationships were approved, rejected, or rewritten by this diagnostic correction.


## 2026-12-09: POS-aware bridge diagnostics verified

- Full workflow run #574 succeeded: https://github.com/Bukoooooo/Boku/actions/runs/48320195087.
- Artifact ID: `16294646144`.
- Verified that anchor groups now preserve POS-specific node IDs. For example, the `act` cluster distinguishes `act#noun` from `act#verb`, and the boundary report no longer conflates same-spelling anchors across parts of speech.
- The updated graph reports 1,466 clusters with anchor-separating bridge hints and 427 with multi-parent anchor bridges. These counts differ from the earlier lemma-collapsed view because POS-specific anchor nodes are now retained.
- Structural balance analysis shows 1,430 of the 1,466 clusters have a maximum anchor-balance score of 1; only 36 have a score of 2 or 3. This suggests that raw articulation-point counts alone are a weak priority signal.
- Updated boundary queue scoring to prioritize stronger anchor-balanced splits and multi-parent balanced bridges rather than rewarding only the number of bridge nodes. This remains triage-only.


## 2026-12-09: Balanced-bridge prioritization test correction

- The first CI attempt after changing the priority formula failed one synthetic review-queue test because its bridge fixture omitted the new `anchor_balance_score` field.
- The production graph exporter already supplies this field. The failure was confined to the test fixture; no graph data or approval state was changed.
- Added the missing fixture value and will rerun the full workflow before accepting the scoring change.


## 2026-12-09: Balanced bridge prioritization and evidence-linked case studies

- Full workflow run #576 succeeded: https://github.com/Bukoooooo/Boku/actions/runs/48320994470.
- Artifact ID: `16293863608`.
- The corrected priority ranking now places clusters with stronger balanced POS-specific anchor separation above clusters whose many articulation points only isolate single anchors.
- The top structural review candidates include `cluster:2293:0` (electromagnetic / logic / magnetic), `cluster:778:0` (chemical forms), `cluster:4460:0` (produce / product / reproduction), `cluster:1474:0` (concept / conceive), and `cluster:1878:0` (generate / degeneration).
- Added `scripts/build_word_family_boundary_case_studies.py` to package the strongest balanced bridge cases with their POS-specific anchor groups and incident source edges, including source rows and validation warnings.
- Local artifact test emitted 36 case studies, 161 bridge cases, and 1,047 incident source-edge records. No relationships or family boundaries were approved, rejected, or rewritten.


## 2026-12-09: POS evidence added to boundary case-study dossiers

- Extended balanced-bridge case studies with lexical profiles for every Boku anchor and selected bridge node.
- Profiles retain assigned POS, WordNet POS coverage, MorphyNet POS assignments, Boku status, validation status, review reasons, and WordNet sense evidence.
- Flags where an anchor's assigned POS is absent from its WordNet POS evidence are review signals, not automatic rejections; WordNet coverage is incomplete.
- The prior artifact contains 195 anchor-node appearances across 36 cases. An initial audit found 16 POS assignments not represented in the associated WordNet POS evidence, including logic#adjective and chemically#adjective. These need source-level inspection, not automatic deletion.
- Added same-lemma/multiple-POS anchor reporting to distinguish POS ambiguity from lexical family boundaries.
- No relationship, family membership, or approval state is changed by this diagnostic extension.


## 2026-12-09: Full-graph POS and inflection evidence audit added

- Added a full-graph audit that keeps POS annotation review separate from family-boundary decisions.
- The preceding graph artifact contains 138,401 lexical nodes and 129,735 directed relationships.
- Initial whole-graph inspection found 2,762 node/POS assignments not represented in available WordNet POS evidence, 12,458 nodes with multiple MorphyNet POS assignments, and 163 unknown-POS nodes with MorphyNet POS evidence. These categories overlap and are not automatic errors.
- Edge validation currently flags 5,143 relationships for edge POS evidence, 53,278 for endpoint POS evidence review, and 4,961 for potentially inflectional/comparative suffix review. These warning categories overlap.
- The possible inflection-sensitive suffix warnings include 1,809 -ing edges, 1,392 -ed edges, 1,422 -est edges, 327 -s edges, and 11 -es edges. They remain review candidates; no automatic conversion or removal occurs.
- The new audit preserves edge IDs and complete source provenance and is integrated into the research workflow artifact only.


## 2026-12-09: POS and inflection review queues prioritized

- Added deterministic review-order scores to the full-graph POS/inflection audit.
- Priority combines the type of evidence warning, whether a node is already in Boku's vocabulary, endpoint Boku status, and graph degree. It does not change candidate status or make linguistic decisions.
- Reports now show high-priority Boku anchor nodes and edges touching existing Boku vocabulary first, while the JSON retains the complete review queues and source provenance.
- Added tests for score calculation, ordering inputs, and the invariant that all records remain unapproved.


## 2026-12-09: Review-priority test fixture correction

- The first run of the new priority-scoring tests caught two incorrect expected values in the synthetic fixture. The implementation's scores correctly reflected the fixture's Boku-anchor status and absence of endpoint degree.
- Corrected the expected scores to 9 for the POS-flagged node and 7 for the inflection-sensitive edge. No production graph data or review decisions were affected.
- The full workflow is being rerun before accepting the priority-scoring refinement.


## 2026-12-09: Unknown-POS evidence classification correction

- The first prioritized audit run exposed an issue in the diagnostic rule: nodes explicitly marked POS=unknown were also being counted as WordNet POS mismatches.
- Corrected the audit so unknown-POS nodes are reported under the dedicated unknown-POS evidence flag, not as a known-POS mismatch.
- Added a regression test for an unknown-POS node that has WordNet and MorphyNet POS evidence.
- The previous run's 2,762 mismatch count included unknown-POS records; the next successful artifact will provide the corrected count. No lexical relationships or approvals were changed.


## 2026-12-09: Corrected POS evidence counts and named-family audit

- Corrected the POS audit so POS=unknown is not mislabeled as a known-POS WordNet mismatch. Full workflow run #583 succeeded: https://github.com/Bukoooooo/Boku/actions/runs/48328287066.
- Corrected full-graph counts: 12,958 flagged nodes; 2,600 known-POS assignments absent from WordNet POS evidence; 12,458 multi-POS MorphyNet nodes; and 163 unknown-POS nodes with MorphyNet POS evidence. Categories overlap.
- Added a priority ranking that favors evidence warnings on existing Boku vocabulary nodes and higher-degree nodes/edges. The score is only a review-order hint.
- Added a named-family audit for separate, necessary, beauty, act, and produce. It reports missing expected forms, multiple exploratory clusters, POS variants, and source-backed relationships without creating or approving edges.
- Initial inspection shows the necessary/necessarily/unnecessary group in cluster 3995, while necessity/necessitate/necessitous/necessitously are in cluster 3996. This is a high-value manual boundary case, not an automatic instruction to merge.
- No production data or main-branch files are modified.


## 2026-12-09: Named-family audit results and report correction

- Full workflow run #584 succeeded: https://github.com/Bukoooooo/Boku/actions/runs/48329076215.
- The five named-family audits found all 40 expected lemmas in the graph. No expected form was missing.
- Four tested families are represented within one exploratory cluster each: separate (76 members), beauty (35), act (565), and produce (137).
- The necessary test family is split across cluster 3995 (necessary / necessarily / unnecessary branch) and cluster 3996 (necessity / necessitate / necessitous branch). The graph has source-backed relationships inside both branches but no connecting relationship between the branches. This remains a manual review candidate.
- The first generated report displayed zero edges in its cluster summary because the graph schema stores edge IDs rather than an edge_count field on exploratory cluster records. The JSON edge extraction and total family edge counts were correct; corrected the display to count the cluster's edge_ids and added a regression assertion.
- All 40 forms and all relationships remain exploratory and unapproved.


## 2026-12-09: External etymology evidence for named-family research

- Added source-linked etymology notes for all five targeted families. The notes distinguish shared historical roots from direct modern English derivational edges.
- For necessary, Online Etymology Dictionary and Oxford Learner's Dictionaries trace necessary, necessity, and necessitate through distinct Latin forms to Latin necesse. This supports a multi-anchor historical-root family review, not a direct edge between necessary and necessity.
- For separate, the sources trace separate, separation, and separable to Latin separare.
- For beauty, the sources trace beauty through Old French and Vulgar Latin to Latin bellus and identify several modern English formations from beauty.
- For act, the sources trace act, action, and active to Latin agere/actus; activate is formed from active plus -ate.
- For produce, the sources trace produce, product, and production to Latin producere through distinct Latin forms.
- External etymology remains supporting evidence only. All five family decisions remain pending, and no graph edge is created or approved by this note.


## 2026-12-09: Explicit shared-etymological-base family support

- Extended the learner-facing family schema to distinguish a normal derivational network from a shared historical-root family or mixed family.
- Shared-root and mixed families must provide a historical form, language, and source evidence for the etymological base. Incomplete evidence blocks projection.
- The approved-tree exporter now preserves the family membership basis and etymological base metadata. It still requires explicit family approval and individually accepted edges; root evidence does not auto-accept direct edges.
- Added regression tests for multi-anchor shared-root projection and rejection when source evidence is missing.
- This schema supports cases such as necessary / necessity / necessitate, where historical evidence supports a common Latin base but the English words form separate derivational branches.


## 2026-12-09: Named-family etymology source coverage expanded

- Added direct Etymonline entries for beautify and beautician to the beauty evidence note.
- Added the action entry to the act evidence note, directly supporting its derivation from Latin actio and agere.
- These additions strengthen source coverage for the stated family interpretations; they do not change any family or edge decision.


## 2026-12-10: Separate true boundary proposals from intra-cluster quarantined links

- Inspected the latest complete research workflow, run #677, artifact 16339810632.
- The graph audit still contains 5,841 source components, 6,027 exploratory clusters, 146 split source components, and 202 connectivity-excluded relationships.
- Corrected the directed exporter to classify those 202 links by their endpoint cluster assignments: 188 true cross-cluster links, 14 intra-cluster quarantined links, and 0 unresolved cluster assignments.
- The 188 true cross-cluster links form 188 pending, provenance-complete boundary proposals. All 146 split source components are covered; none is missing a proposal. The 14 intra-cluster links remain in their own review queue and are not mislabeled as family-boundary proposals.
- All quarantined links remain preserved with their source rows, POS annotations, validation warnings, and surface-triage notes. No edge is automatically approved or rejected.
- The compact POS-aware lookup index contains 138,385 lexical nodes, 16,059 candidate neighborhoods, and 129,157 candidate edges. All candidate edge records resolve to graph edges and retain source provenance; 0 neighborhoods and 0 edges are approved.
- The affix alignment audit covers 1,762 labels; 1,190 labels and 3,993 edge records remain unclassified. Surface alignment is diagnostic only.
- The named-family audit finds all 40 expected forms across five diagnostic families. The necessary family remains split into two exploratory clusters, supporting a pending shared-root review under Latin necesse with multiple English anchors and no invented direct necessary -> necessity edge.
- The directed family compiler emits 0 approved families because data/research/family_boundary_decisions.json remains empty. This is the expected safe result.
- Workflow tests, syntax checks, and all research artifact generation passed. No production vocabulary, metadata, app code, offline assets, or main branch was changed.


## 2026-12-11: Syllabification source semantics and reuse audit

- Added `docs/SYLLABIFICATION_SOURCE_SEMANTICS_AND_REUSE_AUDIT.md`.
- Separated syllable count, orthographic syllable division, phonetic syllabification, and learner-facing visual spelling chunks as distinct data concepts.
- Evaluated Wolfram's paired written/phonetic syllable dataset (>74,000 words). Its resource page does not state a separate reuse licence, and Wolfram's general terms prohibit systematic extraction/bulk downloading and use with AI-powered tools without separate licensing. It is not approved for Boku ingestion.
- Evaluated RhymeNet (201,000 words; 134,303 phonetic divisions; 91,057 written divisions; 24,360 overlap). Its author describes subjective phonetic boundary choices, and the inspected public repository has no explicit licence. No redistribution without author permission and upstream-rights review.
- Confirmed CMUdict/pysyllables are count/pronunciation evidence, not orthographic syllable-boundary data. Keep pronunciation variants and count conflicts explicit.
- The existing 10,865-word coverage audit remains unchanged: 9,698 have counts, 983 missing words have unambiguous count candidates, 8 require pronunciation-variant review, and 176 require manual pronunciation research.
- No syllable values, production metadata, approvals, or application files were changed. No changes to `main`.


## 2026-12-11: Syllabification algorithm and orthographic-pattern review

- Extended `docs/SYLLABIFICATION_SOURCE_SEMANTICS_AND_REUSE_AUDIT.md` with Syllabificator, NLTK's Legality Principle, and Hunspell US English hyphenation patterns.
- Syllabificator reports English word error rates of 3.64% for its CRF and 1.21% for its neural model on its own stated split, but its task is phonetic syllabification rather than written dictionary division. The code is GPL-3.0; model-weight licensing and full training-data lineage are not separately established in the README. Keep it as a benchmark only.
- Do not infer that the English model was trained on CELEX merely because the repository contains a CELEX-named file and lists CELEX among Dutch evaluation datasets.
- Hunspell US English hyphenation patterns are BSD-style licensed, but line-breaking hyphenation is not automatically equivalent to phonetic syllabification or learner-facing spelling chunks. It is a possible orthographic baseline only after semantic validation.
- No third-party code, model weights, data, syllable values, production metadata, or approvals were imported or changed.


## 2026-12-11: IPA pronunciation source lineage review

- Added an IPA-dict assessment to `docs/SYLLABIFICATION_SOURCE_SEMANTICS_AND_REUSE_AUDIT.md`.
- IPA-dict provides separate en_US (General American) and en_UK (Received Pronunciation) IPA wordlists and may be useful as a dialect-aware pronunciation reference.
- The en_US data is derived from CMUdict through a CMUdict-to-IPA conversion and is not independent corroboration of CMUdict. The en_UK data is derived from ipacards, identified by IPA-dict as GPL-3.0; the repository-wide MIT licence does not override third-party dataset licences.
- IPA-dict supplies pronunciation transcriptions, not orthographic syllable boundaries. It is not a replacement for a syllabification dataset.
- No pronunciation data was imported; no Boku vocabulary, production metadata, or application files changed.


## 2026-12-11: Syllable audit artifact wiring correction

- The successful workflow #1144 ran the syllable coverage audit, but its JSON/Markdown outputs were missing from the uploaded artifact file list.
- Updated `.github/workflows/word-family-generator.yml` to include `build/boku-syllable-coverage-audit.json` and `build/boku-syllable-coverage-audit.md` in the research artifact.
- This is an artifact-publication correction only. It does not change the syllable audit logic, production metadata, or any approvals.


## 2026-12-11: Full research workflow #1144 completed successfully

- Workflow #1144 completed successfully on research-branch commit `1f34c81ed6aac71f6d5a90e4a5c1872c0e5774d1`; all substantive build/review stages and post-job cleanup passed.
- The MorphyNet candidate graph contains 135,682 directed relationship records across 145,309 POS-specific nodes and 6,936 exploratory clusters. The graph audit retained 209 connectivity-excluded review edges, including 195 cross-cluster and 14 intra-cluster quarantined edges. These are review partitions, not deleted source records.
- Lexical validation classified 13,245 relationship records as lexically supported candidates and 122,437 as review-required. POS review flagged 13,370 nodes and 56,134 edges; no edge was approved by these diagnostics.
- Unanchored-source audit found 30,853 components containing 117,792 words and 88,005 MorphyNet derivational edges outside the current Boku-anchored components. It also found 16,992 SCOWL-attested and 21,210 OEWN-attested unanchored words. This is a substantial discovery pool, not an import list.
- The pinned OEWN 2025 audit parsed 135,969 lexical entries, 185,129 senses, 120,254 sense relations, and 234,810 synset relations. Exact directed lemma/POS overlap with MorphyNet was 6,204 unique pairs; unmatched MorphyNet derivation records were not rejected.
- Linguabase core-family audit retained 4,251,838 source membership rows as 3,884,862 unique undirected pairs. The pair-level OEWN join found 17,415 exact sense-relation pair matches, including 12,090 pairs with OEWN derivation evidence. Absence of an OEWN match is explicitly not negative evidence, and Linguabase memberships remain undirected.
- Linguabase vocabulary review identified 1,031,408 unique single-word candidates not already in Boku after duplicate filtering. A 5,000-word top-core sample was generated; 2,337 had direct MorphyNet/WordNet POS evidence and 2,663 did not. Safety labels remain screening evidence only; 444,419 full candidate records lacked an exact content-label match.
- The boundary queue contains 195 proposals, all with linked research notes and complete source provenance. All 195 remain pending. The sidecar carries 71 provisional preassessments; it created zero human adjudications and zero production edges.
- The approved-family compiler emitted zero families because the human boundary ledger is intentionally empty. The combining-form queue contains 330 pending edges; the classified-affix queue contains 12,693 pending edges. Both have zero edge approvals.
- Artifact #1144: `boku-word-family-research`, artifact ID `16524266077`, 507,989,071 bytes. A follow-up workflow #1145 was started to add the syllable coverage JSON/Markdown outputs that were omitted from #1144's artifact path list.
- No production vocabulary, learner-facing family graph, or `main` branch was changed. At this checkpoint `main` remained at `7239046037bab9d05d838acbf42cbcee409306c9`.


### Workflow #1144 additional structural-review counts

- Named-family audit: 31 named families, 332 expected lemmas, 328 found, 4 missing; 3 families span multiple exploratory clusters. All 31 have external evidence notes.
- Anchor-centred index: 15,444 Boku-anchor neighborhoods; 122,392 unique candidate members reachable from anchors; 25,821 candidate members are reachable from multiple Boku anchors. These are candidate paths, not approved memberships.
- Anchor-overlap audit: 3,635 anchor pairs share candidate members; 3,169 have one-way reachability and one has mutual reachability. All 3,635 remain pending.
- Named-family edge-cut audit examined 715 anchor pairs. It found 206 one-edge cuts, 181 two-edge cuts, and 78 three-edge cuts at or below the configured threshold; 119 cases involve placeholder cut endpoints. These structural cuts prioritize review but do not prove a linguistic family boundary.
- Quarantined-edge alternate-path audit reviewed 14 edges: 6 have 8 alternative directed paths, while 8 have none. No quarantined edge was promoted.
- MorphyNet source-base anomaly audit found 35 candidates: 19 concatenation-like source anomalies and 16 generic prefix placeholders. Thirty candidate bases are OEWN-attested, five are not; all 35 remain pending.


## 2026-12-11: ViC/Buckeye phonetic syllabification benchmark review

- Added a ViC syllabified-dictionary assessment to `docs/SYLLABIFICATION_SOURCE_SEMANTICS_AND_REUSE_AUDIT.md`.
- A published dissertation reports a 10,444-word phonetic syllabification dictionary based on Fisher/Kahn onset-maximization principles, attested consonant clusters, and no ambisyllabicity, with some manual corrections.
- The underlying Buckeye Corpus is publisher-designated noncommercial, requires registration, and cannot be hosted for unrestricted public access. Do not import ViC/Buckeye-derived records into Boku's public or potentially commercial dataset without separate permission.
- The method remains a useful literature reference for a phonetic syllabification candidate algorithm; it is not a written syllable division source.


## 2026-12-11: Follow-up source checks for P2 acceptance-review candidates

- Extended `docs/P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md` with independent-source follow-up for selected current candidates.
- Scholarly linguistic discussion supports `decruit/recruit` as a contrastive `de-` formation. Specialist audiology literature independently confirms a separate technical `decruitment` sense contrasted with loudness recruitment; keep this separate from the business workforce-reduction sense.
- Found a distinct acronym use of `adspection` meaning “advice and inspection.” This is not evidence for the separate rare lexical analysis `ad-` + `inspection`; that formation still lacks independent corroboration and remains E2/pending.
- For `retrodict` and `chronoportation`, published examples support attested usage, but explicit etymological segmentation remains primarily community-dictionary sourced. Keep register and coinage context and do not promote these edges automatically.
- No preassessment, decision ledger, family boundary, production edge, or vocabulary record was approved or changed.


## 2026-12-11: Midibus formation-shape clarification

- Added independent academic context to `docs/P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md`.
- The evidence describes *midibus* as wordplay on *minibus* and the idea of *midway*, naming a bus class between a minibus and a full-size bus. This supports a model-word/contrastive relation but does not establish a routine additive `mid-` + `minibus` morpheme boundary.
- The candidate should be reviewed as analogical/contrastive rather than assumed direct affixation. No approval or ledger change was made.


## 2026-12-11: Midibus preassessment refined

- Updated the research-only `minibus#noun → midibus#noun` preassessment from `DIRECT_AFFIXATION` to `ANALOGICAL_OR_CONTRASTIVE`, based on the independent academic formation-shape evidence.
- The record remains E3 and `candidate_for_acceptance_review`; it is not an approval. The unresolved question now explicitly asks whether the relation should be represented as a model-word/contrastive coinage rather than a direct derivational edge.
- No human decision or production edge was created.


## 2026-12-11: P1/P2 boundary preassessment consistency and etymology refinements

- Added the missing `proposal_tier: P1` field to 30 P1 preassessment records so tier statistics no longer omit the entire P1 group.
- Reclassified `inspection → adspection` from direct affixation to a shared-etymological-base candidate. Latin dictionaries attest parallel `adspectio` from `adspicio` and `inspectio` from `inspicio`, both sharing `specio`; the English veterinary borrowing route remains unresolved. The exact direct English edge is no longer recommended.
- Changed the exact `recruit#noun → decruit#verb` proposal to a POS-mismatch review. Independent linguistic discussion supports the verb pair `recruit → decruit`, not the annotated noun-to-verb edge.
- Changed the flattened `capsule → encapsulation` and `accompany → unaccompanied` proposals to rejection-review recommendations for the direct edges, while retaining their documented layered paths as possible family structures.
- Downgraded `retrodict` and `chronoportation` to E2/insufficient evidence pending independent formation or coinage corroboration.
- Refined `multiversity`'s next action to preserve its analogical/contrastive analysis and uncertainty about first-use attribution.
- All changes are provisional research preassessments only. No human decision, approval, or production edge was created.


## 2026-12-11: Decruitment business-sense corroboration

- Added independent HRM textbook and literature-review sources to the P2 research note.
- The workforce-reduction sense of `decruitment` is used as the organizational counterpart to recruitment in management textbooks and a 2017 succession-planning literature review. This strengthens the business-sense formation analysis.
- The audiology use remains a separate technical sense with independent specialist history. The updated preassessment explicitly requires separate sense metadata and remains pending for human review.


## 2026-12-11: Midibus excluded from derivational-family recommendation

- Refined the `minibus → midibus` preassessment recommendation to `candidate_for_non_derivational_relation`.
- The independent evidence supports a wordplay/model-word relationship, not a settled productive morpheme boundary. Keep it as a related-term candidate and out of the derivational family graph unless Boku later adopts a distinct analogical-relation type.
- No decision or approval was made.


## 2026-12-11: Linguabase multiword-family routing gate

- Added full-core pair metrics and WordCard routing guidance to `docs/LINGUABASE_WORD_FAMILY_SEMANTICS_AND_REUSE_GATE.md`.
- 2,449,912 of 3,884,862 unique Linguabase family pairs (63.1%) contain at least one multiword endpoint. These are not ordinary one-word WordCard family candidates.
- 2,632 pairs have an affix-like endpoint; 1,789 source self-memberships and 366,976 duplicate membership rows also require explicit handling.
- Recommendation: preserve all rows for research, but later partition single-word pairs from phrase/compound, affix-like, self-membership, duplicate, and unresolved/quarantined cases before any learner-facing export.
- No source memberships were deleted, approved, or imported.


## 2026-12-11: Linguabase Boku-anchor priority counts

- Added priority-tier counts to `docs/LINGUABASE_WORD_FAMILY_SEMANTICS_AND_REUSE_GATE.md`.
- The queue contains 39,007 P1 source rows with both endpoints in Boku and 40,077 P2 rows with one Boku endpoint plus active MorphyNet pair corroboration. The remaining 4.17 million rows are lower-priority discovery strata.
- These are source-row counts, not distinct approved edges. P1/P2 still require sense, relation-type, multiword, affix-like, and provenance checks. Cross-source matches are not human approval or assumed independent evidence.


## 2026-12-11: Clean Linguabase P1/P2 anchor batch quantified

- Scanned the #1144 priority queue and deduplicated P1/P2 by sorted casefolded endpoint pair.
- 79,084 P1/P2 source rows reduce to 47,543 unique pairs: 25,313 P1 and 22,230 P2.
- All P1/P2 rows have zero multiword-endpoint and zero affix-like-endpoint flags. The first-review set is therefore word-level at the endpoint-shape level.
- The set still requires sense and relation-type adjudication; no pair was approved.


### Linguabase P1/P2 evidence-stratum distribution

- The 47,543 unique P1/P2 pairs comprise 22,104 P1 pairs with no MorphyNet match, 3,204 P1 pairs with active MorphyNet corroboration, 5 P1 pairs with quarantined-only matches, and 22,230 P2 pairs with active corroboration.
- There are no mixed-evidence P1/P2 pairs in this audit. A 50-per-stratum deterministic sample will therefore contain 155 pairs, including all five quarantined-only P1 cases.


## 2026-12-11: Workflow #1145 completed successfully; syllable artifact verified

- Workflow #1145 completed successfully. Its artifact now includes both `build/boku-syllable-coverage-audit.json` and `build/boku-syllable-coverage-audit.md`.
- The 10,865-word audit confirms 9,698 existing syllable values, 9,649 exact source matches, 1,167 missing values, 983 unambiguous source candidates, 8 pronunciation-variant reviews, and 176 manual pronunciation reviews.
- It also surfaced 45 existing estimated counts without source, two estimated overrides that disagree with source counts (`entrepreneurialism` 7 vs 8; `separatism` 4 vs 5), and two alternative-pronunciation values (`our`, `ours`). No current value was changed.
- The eight variant-review words are `conciliatory`, `dour`, `forte`, `maverick`, `oeuvre`, `quandary`, `retiring`, and `segue`.
- Artifact ID: `16526005595`. Full interpretation and decision gate are in `docs/SYLLABIFICATION_SOURCE_SEMANTICS_AND_REUSE_AUDIT.md`.


### Self-membership exclusion from P1/P2 sample

- The 47,543 P1/P2 pairs include 526 self-membership pairs, all in P1/no-MorphyNet. Excluding them leaves 47,017 eligible WordCard review pairs.
- The four sample strata are 21,578 P1/no-MorphyNet, 3,204 P1/active, 5 P1/quarantined-only, and 22,230 P2/active. The 155-pair sample remains 50 + 50 + 5 + 50.
- Self-memberships remain preserved in the full research audit but are excluded from the WordCard review sample.


### Linguabase sample spot-check caveats

- The deterministic sample includes active MorphyNet matches such as `great ↔ greater` (adjective comparative ambiguity) and `bite ↔ biting` (possible participial/inflectional ambiguity). These require exact POS/sense review despite active pair corroboration.
- The five P1/quarantined-only pairs are `till/until`, `butt/abut`, `gather/together`, `afford/forth`, and `internet/network`; their MorphyNet records remain quarantined.
- These are individual sample observations, not dataset-wide error estimates. They reinforce the no-auto-approval and inflection-separation rules.


### Quarantined network/internet pair: layered historical formation

- Follow-up research found a documented historical relation: *internet* is a shortening of *internetwork/inter-network*, formed from `inter-` + `network`, with early technical use from the 1970s.
- This supports a possible `network → internetwork → internet` path, not necessarily the direct `network → internet` edge currently quarantined.
- Keep the MorphyNet edge quarantined pending human review of the intermediate form and relation type; do not promote it automatically.


### Historical source checks for quarantined Linguabase pairs

- `till/until`: historical compound with Old Norse `und` (“up to/as far as”) + till; not the negative English `un-` prefix. The MorphyNet source POS is also unsuitable.
- `butt/abut`: parallel historical forms from related Old French/Germanic roots; not a direct English noun-to-verb derivation.
- `gather/together`: Old English `tōgædere` is `to` + a form related to `geador` and the gather root; historical kinship, not a routine modern derivation.
- `forth/afford`: afford descends from OE `geforðian` (`ge-` + `forðian`, from `forð`); later spelling changes produced modern `afford`. The quarantined `a-` + `forth` analysis and adjective POS are misleading.
- These pairs should remain quarantined as direct derivation edges but may be represented in a separate historical/etymological relation layer after sense/POS review.


### Linguabase false-similarity case confirmed

- The sampled pair `inveterate ↔ venerate` is not a word family: *inveterate* comes from Latin `inveteratus` / `vetus` (“old”), while *venerate* comes from Latin `venerari` / `venus` (“revere, love, desire”).
- This is an orthographic resemblance, not shared derivation or etymology. The example is recorded in the Linguabase semantics gate as a concrete no-auto-surfacing case.


### Linguabase shared-root case: solid/solidarity

- The sampled pair `solid/solidarity` is historically related through Latin `solidus`, but *solidarity* entered English from French `solidarité` via `solidaire` and `solide`.
- This is a shared etymological base, not a direct English `solid → solidarity` derivation. Keep it out of the direct derivational graph unless a separate historical/cognate relation type is supported.


## 2026-12-11: CMUdict-derived syllable-count licensing clarified

- Confirmed the `pysyllables` package code is MIT, but its count table is derived from CMUdict by counting lexical stress markers.
- CMUdict's data has its own BSD-2-Clause-style notice and disclaimer; CMU states commercial and research use are unrestricted and requests acknowledgement.
- If Boku redistributes derived counts, preserve the CMU copyright/license notice and disclaimer and acknowledge Carnegie Mellon University. Do not treat the pysyllables MIT code license as replacing the underlying data terms.
- Added the distinction to `docs/SYLLABIFICATION_SOURCE_SEMANTICS_AND_REUSE_AUDIT.md`. No count data was imported or changed.


### P2 sample POS/inflection spot-check

- Active MorphyNet pairs in the deterministic sample include clear inflectional cases: `clean → cleanest`, `comply → complying`, and `chant → chanting`.
- Other pairs are layered or sense-sensitive: `father#noun → fathered#verb`, `bite#noun → biting#verb`, and `James#noun → Jameson#noun`.
- The sample also includes a plausible historical derivation `hand → handsome` and a historical/orthographic pair `dower → dowry`.
- These are sample-specific observations. They confirm that active MorphyNet corroboration cannot replace POS, sense, inflection, and relation-type adjudication.


### MorphyNet POS enrichment added to anchor review sample

- The deterministic P1/P2 sample now joins selected pairs to the directed MorphyNet graph.
- Each sampled row carries exact source/target lemma and POS, original POS annotation/resolution, morpheme type/label, graph partition/reason, validation review reasons, MorphyNet source row IDs, source checksum, and approval state.
- The sample summary records the directed-graph checksum and selected-pair edge coverage. This makes POS and inflection review practical without treating Linguabase's undirected membership as directional.


### Syllable source revisions pinned

- #1145 used `voberoi/pysyllables` commit `e1950ac306975f5d197bca7ad5ed9b0c680b0fb2` and CMUdict `cmudict-0.7b` commit `042e84a2afdae37ab91723dd552dc52aa5616a28`.
- The pysyllables table uses the first pronunciation only; the Boku audit separately evaluates all CMUdict pronunciation variants and flags count differences for review.


### OEWN exact-sense evidence added to anchor review sample

- Moved the sample step after the exact Linguabase/OEWN pair join.
- Sample rows now retain OEWN derivation, pertainym, participle, and other relation counts, A→B/B→A derivation diagnostics, and source/target sense-ID pairs.
- The sample builder validates relation-count/provenance reconciliation and requires OEWN decisions to remain pending and unapproved.
- OEWN direction remains a source diagnostic only; it does not make Linguabase membership directional or approved.


## 2026-12-11: Full MorphyNet / OEWN cross-source graph audit

- Workflow #1165 completed successfully with **61/61 steps**. Its artifact is run [#1165](https://github.com/Bukoooooo/Boku/actions/runs/48791014585). The previously failing boundary-preassessment application step passed.
- The boundary interpretation sidecar linked research notes to **195/195 proposals**. **71** structured preassessments were applied; **0** human adjudications and **0** production edges were created. The remaining proposals stay unresolved/review-only.
- The Boku-anchored graph contains **135,468** MorphyNet derivation edges. The exact directed lemma/POS overlap with OEWN 2025 contains **6,302 edges**, **6,204 unique directed lemma/POS pairs**, and **11,944 OEWN relation records**. This is a cross-source candidate signal, not an approval rate or proof of base-to-derived direction.
- All **11,944** OEWN relation records attached to exact matches had resolved target senses. Of the 6,302 matching MorphyNet edges, **6,287** had source-annotated POS at both endpoints; **15** used a single-member POS fallback. This provenance is now retained in the review queue.
- **1,826** exact-match edges still carried validation review requirements. Overlapping reasons included **1,796** endpoint POS evidence flags, **132** possible inflection/participle flags, and **1** WordNet POS support mismatch. Exact cross-source matches therefore remain review candidates, not automatic acceptances.
- The near-match audit found **1,998** MorphyNet edges whose lemma pair appeared in OEWN with a POS mismatch, including reverse-orientation diagnostics; it found no reverse-orientation exact swapped-POS matches. **126,551** edges had no matching lemma pair in either orientation. Absence is not negative evidence because source coverage and relation scope differ.
- The MorphyNet/OEWN overlap is strongly suffix-biased. **6,301 of 6,302** exact matches are suffix edges; the only prefix match is `climate → acclimate` with candidate morpheme `ac`. All **1,998** POS near-matches are also suffix edges. Of **65,660** prefix edges in the full graph, only that one has an exact OEWN pair match; the remaining prefix edges have no pair match in either orientation. The full graph also contains **69,808 suffix** edges. OEWN overlap is therefore not a meaningful coverage test for prefix relations. Missing OEWN matches must not count against prefixes; prefix candidates need their own etymology/dictionary review path. The lone `ac` analysis needs historical-morpheme review rather than automatic treatment as a productive English prefix.
- OEWN sense context is valuable but often ambiguous: among the 6,302 exact MorphyNet/OEWN edges, **3,249** had one source and one target sense, **1,446** had multiple senses on both endpoints, and **1,607** had multiple senses on one endpoint. **3,053** edges had more than one sense pair. Example coverage was both endpoints **1,824**, source only **2,677**, target only **750**, neither **1,051**. This makes sense-level adjudication necessary even for exact lemma/POS matches.
- The T1/T2/T3 review queue covers all **135,468** Boku-anchored MorphyNet derivation edges: **6,302** exact lemma/POS matches, **128,549** without an exact match, and **617** with unresolved endpoints. OEWN derivational relatedness is symmetric and does not establish base-to-derived direction. No queue record is approved.
- The 155-pair Linguabase anchor sample spot-checks are documented in [LINGUABASE_ANCHOR_PAIR_SAMPLE_SPOT_CHECKS.md](LINGUABASE_ANCHOR_PAIR_SAMPLE_SPOT_CHECKS.md). The examples show inflection, POS mismatch, compounds, sibling derivations, shared historical roots, proper names, and false similarities.
- A separate purposive spot-check of six exact MorphyNet/OEWN candidates is documented in [MORPHYNET_OEWN_HIGH_PRIORITY_SPOT_CHECKS.md](MORPHYNET_OEWN_HIGH_PRIORITY_SPOT_CHECKS.md). It includes a response/responsive sense-family ambiguity, historical-root cases (bile/bilious and sympathy/sympathetic), a direct -ic derivation (antagonist/antagonistic), and competing lawyer suffix segmentations. These examples confirm that even the cleanest exact-overlap subset still requires relation-kind and sense review.
- OEWN 2025 also provides a strong candidate source for the future, separate word-relations database: the audit found **7,988 antonym sense relations**, **88,075 hypernym and 88,075 hyponym synset relations**, **23,176 similar synset relations**, **7,372 pertainym relations**, and **73 participial relations**. These are sense/synset-level semantic or lexical relations, not derivational family edges. They have not been imported or approved; the OEWN license and source notice must remain attached.
- Linguabase vocabulary safety and core-word review results: **1,031,408** vocabulary candidates had **586,989** exact score/label matches and **444,419** unmatched candidates. Matched ratings were G **525,841**, PG **40,248**, PG-13 **9,780**, R **4,536**, X **716**, and rating-missing **5,868**. In the ranked 5,000-word core sample, ratings were G **4,667**, PG **310**, PG-13 **21**, and missing **2**; no R/X entries appeared in this top sample. **4,897** were SCOWL-attested, **2,337** had direct POS evidence, **2,663** lacked direct POS evidence, **3,463** carried possible-inflection review flags, **19** capitalization/proper-name flags, and **62** possible-contraction flags. These remain review queues: human safety approvals and learner-facing approvals are both **0**.
- The validator now flags same-POS adjective `-er` edges as possible comparative inflections, while avoiding automatic flagging of agent nouns such as `walk → walker`. This adds a targeted review rule motivated by the `great → greater` sample case.
- The full affix inventory contains **1,256 prefix labels** across **65,660 edges** and **530 suffix labels** across **69,808 edges**. **381** prefix labels and **241** suffix labels have provisional classifications, covering **63,028** prefix edges and **68,771** suffix edges; **1,164** labels remain unclassified. Importantly, all **1,786** affix-label records still report `human_review_status=pending` and `production_approved=false`. Provisional classification is not human approval.


## 2026-12-11: Linguabase anchor sample and POS-safe candidate index verified

- Workflow [#1190](https://github.com/Bukoooooo/Boku/actions/runs/48794850410) completed successfully.
- The corrected 155-pair sample excludes **526** self-membership pairs from the eligible P1/P2 pool. It selected **105 P1** pairs (50 active MorphyNet corroboration, 50 no MorphyNet pair match, 5 quarantined-only) and **50 P2** pairs (active MorphyNet corroboration). The P1/P2 eligible pools were **24,787** and **22,230** pairs respectively.
- **44/155** sampled pairs had an exact OEWN relation match: **33** had derivation evidence, **11** pertainym evidence, **0** participle evidence, and **20** other sense-relation evidence. These relation-type counts overlap. All 155 sample pairs had zero MorphyNet graph-status mismatches. Human approvals and production approvals remain **0**.
- The 20 other sense-relation cases include four clear antonym pairs: `disobedience/obedience`, `capable/incapable`, `glorious/inglorious`, and `detected/undetected`. The sample also includes pertainym-only pairs such as `formal/formally`, `precise/precisely`, `technical/technology`, and `friction/frictionless`. These confirm that Linguabase family membership can mix semantic opposites and lexical/pertainym relations into the same relatives list; such records must route to the separate word-relations layer, not the derivational graph.
- The POS-preserving candidate lookup index contains **145,293** lexical nodes, **138,396** unique lemmas, and **5,944** lemmas with multiple POS nodes. It organizes **17,503** pending candidate neighborhoods and indexes **135,094** candidate edges; all indexed edges are present in the graph and preserve source provenance. **36,615** nodes appear in multiple candidate neighborhoods, **15,444** Boku anchors have neighborhoods, **0** Boku anchors lack neighborhoods, **144** Boku ambiguous-POS placeholders remain explicit, and only **2** source candidates are uncovered.
- This index is suitable as a POS-safe research lookup foundation for WordCard development, but it is not an approved family database. All **17,503** neighborhoods and all candidate edges remain pending; no production approvals were created.
- The index also resolves the earlier `Beautifully` navigation issue structurally: `beautifully#adverb` belongs to the `beautiful`, `beautifully`, and `beauty` neighborhoods. The direct candidate edge is `beautiful#adjective → beautifully#adverb` via `-ly`; the `beauty → beautifully` curated-seed edge is still pending review and must not be presented as a confirmed direct derivation. The `beautifully` anchor neighborhood itself is empty, so WordCard must look up all `candidate_neighborhood_ids` for the clicked node, not only neighborhoods anchored at that node. See [WORDCARD_CANDIDATE_INDEX_HANDOFF.md](WORDCARD_CANDIDATE_INDEX_HANDOFF.md).
- The separate full-source unanchored audit found **30,853** MorphyNet components with **117,792** words and **88,005** edges that do not currently connect to a Boku anchor. Of those words, **25,490** have lexical support, **16,992** are SCOWL-attested, and **21,210** are OEWN-attested (including **19,641** with exact POS and **1,543** POS conflicts). The pilot-affix subset contains **11,690** edges and **11,652** target words across `dis-`, `pre-`, `re-`, `un-`, `-able`, `-ful`, `-less`, `-ment`, `-ness`, and `-tion`. The unanchored review queue has **720 P1** compact/high-coverage components, **7,136 P2** compact/moderate-coverage components, **784 P3** large/POS-conflict components, and **22,213 P4** low-coverage/insufficient neighborhoods. This is a separate vocabulary-expansion track; it has **0** human decisions and **0** production approvals.
- Important distinction: unanchored P1-P4 are evidence-coverage/structure bands, not learner-frequency or learner-value rankings. The P1 preview includes specialist or rare forms such as `blastocoel`, `abulia`, and `complect` alongside more familiar forms. A separate F1-F4 overlay is being added using Linguabase familiarity rank and core membership; it remains a prioritization signal, not CEFR, lexical validity, or approval.
- The #1190 MorphyNet/OEWN queue covered **135,468** graph edges: **6,302** exact lemma/POS matches, **128,549** without exact matches, and **617** unresolved endpoints. **122,223** edges still required validation review; **13,245** were classified as lexically supported candidates. The queue recorded **0** human decisions and **0** production approvals. These figures predate the follow-up POS-provenance and adjective `-er` review-rule patch, which is being verified in the next workflow run.


## 2026-12-12: Corrected full research pipeline passes; review-only boundaries reaffirmed

- Corrected workflow [#1195](https://github.com/Bukoooooo/Boku/actions/runs/48880602307) completed successfully on commit `62971bc6f75903e9f6122c5b644c619d9aee42cb`. All **61 workflow steps** passed, including classified-affix preassessment and decision-ledger validation/compilation. The previous run's step-57 failure is resolved without weakening validation.
- The run produced artifact `boku-word-family-research` (artifact ID `16574488433`, approximately **508.6 MB**). The archive is retained by GitHub Actions until **2027-01-10**.
- The final validation snapshot contains **6,743** Boku-anchored candidate groups, **138,396** unique candidate words, and **135,682** relationship records. Of those edges, **13,240** are lexically supported candidates and **122,442** remain review-required. Candidate graph membership is not family approval.
- The directed graph audit partitions the source into **6,936** exploratory clusters. It identifies **153** split source components and preserves **209** quarantined prefix edges as reviewable cross-cluster links. It explicitly does not approve final families.
- The clean classified-affix review queue contains **12,688** edges. Automated preliminary triage is: **8,185** likely valid derivational formations, **2,626** needing sense review, **1,863** pending, **13** likely inflectional/non-derivational, and **1** likely wrong analysis. Crucially, **all 12,688 human decisions remain pending**, with **0 edge approvals** and **0 production approvals**. Automated preassessment is not human adjudication.
- The Linguabase full-vocabulary audit covers **1,983,183 rows** and **1,927,742 unique casefolded words**. It identifies **153,922** single-word core rows not currently in Boku, but most candidates lack direct lexical POS evidence; this is a prioritization/review corpus, not an import list. The vocabulary safety join remains a separate gate.
- The Linguabase family audit covers **4,251,838 memberships** across **358,708 family rows**. Its relatives lists are undirected and relation-type-unspecified, with duplicates, multiword items, capitalization, self-memberships, and possible inflections. Only **59,811** memberships match active MorphyNet pairs and **50** match quarantined pairs; none are approved.
- The OEWN 2025 audit contains **73,540** derivation sense relations, but sense-level relatedness does not itself establish directed parent-to-derived relationships. Pertainyms, participles, semantic relations, and inflected/variant forms remain separate categories.
- The named-family audit checks **31** test families and finds **328/332** expected lemmas. Three families span multiple exploratory clusters and three have missing expected forms. These are diagnostic gaps, not automatic merge or rejection decisions.
- The five comparative-form ledger entries previously excluded from the clean queue remain preserved in `data/research/classified_affix_edge_decisions_archived.json`; the active ledger contains only records belonging to the clean queue. No human decisions were altered, and no approvals were added.
- **Next research priorities:** (1) independently adjudicate high-value named-family boundary cases and missing forms; (2) review the 12,688 classified-affix edges in bounded, evidence-rich batches, starting with the highest-confidence derivational candidates while keeping automated assessments distinct from human decisions; (3) improve vocabulary prioritization using lexical POS evidence, core/familiarity signals, and the separate safety labels; (4) preserve the separate unanchored-component expansion track; and (5) maintain WordCard's POS-safe, multi-neighborhood lookup behavior. Do not publish exploratory clusters or unreviewed edges as confirmed families.
- All work remains on `research/word-family-expansion-2026-12-09`. `main` was not modified.


## 2026-12-12: Named-family follow-up distinguishes derivation, inflection, and shared roots

- Added [NAMED_FAMILY_BOUNDARY_FOLLOWUP_2026-12-12.md](NAMED_FAMILY_BOUNDARY_FOLLOWUP_2026-12-12.md) after inspecting the full named-family audit output and checking independent etymological references.
- The `necessary` seed family spans two clusters because `necessary / necessarily / unnecessary` and `necessity / necessitate / necessitous` follow related but distinct borrowing and formation histories. The broad Latin-root connection should not be encoded as a fabricated direct English derivation edge.
- The `form` seed spans five clusters. A common Latin `forma/formare` history supports a broad etymological grouping, but does not justify flattening all prefixed verbs into direct derivatives of English `form`.
- Four expected forms absent from the derivational graph are participial forms (`disorganized`, `underdeveloped`, `redeveloped`, `mismanaged`) rather than obvious missing derivational lemmas. This reveals that future seed data should distinguish lemmas, inflected forms, and lexicalized participle candidates.
- Proposed keeping derivation, inflection, shared etymological root, and semantic/lexical relatedness in separate relation layers. No edges or families were approved, rejected, or changed.


## 2026-12-12: Classified-affix automated triage spot-check

- Added [CLASSIFIED_AFFIX_TRIAGE_SPOT_CHECK_2026-12-12.md](CLASSIFIED_AFFIX_TRIAGE_SPOT_CHECK_2026-12-12.md) documenting the generated 12,688-edge queue and review priorities.
- Inspected all 13 records triaged as likely inflectional/non-derivational: one irregular participle (`forgive → forgiven`), ten negative contractions with `-n't`, one historical irregular/lexicalized modal relation (`owe → ought`), and one archaic person/number inflection (`shall → shalt`). They remain pending human review.
- Inspected the sole likely-wrong-analysis case: `abduce → abduct` with proposed `-t`. The cited etymology suggests `abduct` is probably a back-formation from `abduction`; historical relatedness does not support the proposed directed suffix analysis.
- The 8,185 likely-formation and 2,626 sense-review labels remain automated triage only. All 12,688 human decisions remain pending; no approvals or production data changed.


## 2026-12-12: Beauty and happy morphology case studies

- Added [WORD_FAMILY_MORPHOLOGY_CASE_STUDIES_2026-12-12.md](WORD_FAMILY_MORPHOLOGY_CASE_STUDIES_2026-12-12.md), independently checking two seed families against Etymonline and Wiktionary.
- For `beauty`, direct formations include `beautiful`, `beautify`, and `beauteous`; POS-changing adverbs should be attached to their immediate adjectives. `beautification` has competing immediate-base analyses (beauty + -fication vs beautify + -ication), so the parent edge is left unresolved.
- For `happy`, `happy → unhappy`, `happy → happily`, and `happy → happiness` are distinct patterns. Etymonline explicitly allows two analyses for `unhappily` (un- + happily or unhappy + -ly), so the immediate base remains ambiguous.
- No edge or family decisions were made. The cases reinforce explicit relation typing, POS preservation, and non-automatic handling of competing segmentations.


## 2026-12-12: Separate / separable / inseparable family boundary case study

- Added `docs/SEPARATE_FAMILY_BOUNDARY_CASE_STUDY_2026-12-12.md`.
- Audited the eight expected forms in the named-family seed: separate, separately, separation, separable, inseparable, inseparably, separability, and inseparability.
- Distinguished English derivation candidates (`separate#adjective → separately#adverb`, `inseparable#adjective → inseparably#adverb`) from forms whose recorded history is borrowing from Latin or Old French (`separation`, `separable`, `inseparable`, `inseparability`).
- Kept the immediate parent of `separability` unresolved because the consulted source only lists it as a related form and does not establish its precise formation pathway.
- Documented why present-day segmentability (`in- + separable`, `separable + -ity`) must not silently overwrite historical borrowing evidence.
- This is research interpretation only. No graph edges, seed forms, human decisions, approvals, or production data were changed.
- Sources: Online Etymology Dictionary entries for separate, separation, separable, inseparable, and inseparability (accessed 2026-12-12).


## 2026-12-12: Act / produce / connect named-family case studies

- Added `docs/ACT_PRODUCE_CONNECT_FAMILY_CASE_STUDIES_2026-12-12.md`, covering all 8 expected forms in `act`, all 9 in `produce`, and all 11 in `connect`.
- `act`: distinguished Latin/French borrowing histories (`action`, `active`, `activity`, `actor`) from English derivation candidates (`active → actively`, `active → activate → activation`).
- `produce`: documented why `product`, `production`, and `productive` reflect Latin/Medieval Latin formations and borrowing, while `producer`, `productivity`, and `reproduce` have clearer English derivational pathways. Left `reproduction` and `reproducible` pending exact lexical-source checks.
- `connect`: documented that `connection` is a borrowing predating the English verb in its recorded history; `disconnect` may be a back-formation from `disconnection`; and `connective → connectivity`, `connector`, and `reconnect` have clearer English formation histories.
- All interpretations are research-only. No named-family seed, graph edge, review ledger, POS record, or production data was changed or approved.
- Sources: Online Etymology Dictionary entries linked in the case-study note (accessed 2026-12-12).


## 2026-12-12: Create / creation / creative family case study

- Added [CREATE_CREATION_CREATIVE_FAMILY_CASE_STUDY_2026-12-12.md](CREATE_CREATION_CREATIVE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished the clearest English derivations (`create → creative → creativity`, plus candidate `creative → creatively`) from historical borrowings (`creation`, `creator`, `creature`) sharing Latin `creare/creatus` material.
- Separated the two verb senses of `recreate` (“create anew” vs “refresh/restore”) and the related noun senses of `recreation` (“leisure/refreshment” vs “re-creation”). Their spelling overlap must not collapse distinct lexical senses.
- Left `procreate` direction unresolved because the source describes it as a possible back-formation from `procreation` or a borrowing from Latin; `procreative` is a clearer English `-ive` candidate.
- Preserved POS and sense distinctions throughout. This is research-only: no named-family seeds, graph edges, human decisions, approvals, or production data were changed.
- Sources: Online Etymology Dictionary entries for create, creation, creative, creator, creature, recreate, recreation, procreate, procreation, and procreative; cross-check against Skeat's etymological dictionary as surfaced in the research search (accessed 2026-12-12).


## 2026-12-12: Educate / education family case study

- Added [EDUCATE_EDUCATION_FAMILY_CASE_STUDY_2026-12-12.md](EDUCATE_EDUCATION_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished the historical French/Latin borrowing of `education` and Latin borrowing of `educator` from later English formations; spelling alone does not establish modern English `-ation` or `-or` derivation.
- Identified clear English formation candidates: `educate → re-educate`, `educate → miseducate`, `education → educational`, and `educational → educationally` (the last pending lexical-row verification).
- Kept `educative` stem-based (Latin participial stem + English `-ive`), `educable` as a French borrowing, and `uneducated` as a typed prefix-plus-participle analysis.
- Kept `educe` in a shared Latin etymological layer, not as a child of English `educate`.
- This is research-only. No graph edges, named-family seeds, human decisions, approvals, or production data were changed.
- Sources: Online Etymology Dictionary entries for educate, education, educated, educator, educative, educational, re-educate, uneducated, and miseducate (accessed 2026-12-12).


## 2026-12-12: Differ / different / differentiate family case study

- Added [DIFFER_DIFFERENT_DIFFERENTIATE_FAMILY_CASE_STUDY_2026-12-12.md](DIFFER_DIFFERENT_DIFFERENTIATE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *different* and *difference* as historical French/Latin borrowings from later English derivation; their spelling relationship to *differ* does not establish modern English suffixation.
- Documented *differentiate* as Medieval Latin-derived and *differentiation* as a noun of action from *differentiate*. Kept *differently* as a candidate adjective-to-adverb formation pending lexical-row verification.
- Kept *differential* and *indifferent* in historical/etymological relations unless further evidence supports English derivation. Participial forms remain typed separately from lexicalized adjectives.
- Research-only. No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for differ, different, difference, differentiate, differentiation, differential, and indifferent; Skeat cross-check (accessed 2026-12-12).

## 2026-12-12: Value / valuable / evaluate family case study

- Added [VALUE_VALUABLE_EVALUATE_FAMILY_CASE_STUDY_2026-12-12.md](VALUE_VALUABLE_EVALUATE_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *value → valuable*, *evaluate → evaluative*, and *evaluate → re-evaluate* as the clearest English formation candidates.
- Documented that *evaluation* predates English *evaluate* and entered through French; *evaluate* may be a back-formation from *evaluation* or from French *évaluer*. Likewise, *valuation* is a French borrowing and predates English *evaluate*.
- Kept *devaluation* and *revaluation* as candidate prefixal formations from *valuation*, and left the noun-to-verb history of *value* unresolved between conversion and Anglo-French borrowing.
- Research-only. No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for value, valuable, valuation, evaluate, evaluation, devaluation, and revaluation (accessed 2026-12-12).


## 2026-12-12: Possible / possibility / impossible family case study

- Added [POSSIBLE_POSSIBILITY_IMPOSSIBLE_FAMILY_CASE_STUDY_2026-12-12.md](POSSIBLE_POSSIBILITY_IMPOSSIBLE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished the French/Latin borrowing histories of *possible*, *possibility*, and *impossible* from the clear English adverb formation *possible → possibly*.
- Preserved the source's alternative for *impossibility* (English *impossible + -ity* versus a French model), and kept *potential* in a shared Latin-root layer rather than making it a derivative of *possible*.
- Research-only. No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for possible, possibly, possibility, impossible, impossibility, potential, and potentially (accessed 2026-12-12).

## 2026-12-12: Employ / employment / employee family case study

- Added [EMPLOY_EMPLOYMENT_EMPLOYEE_FAMILY_CASE_STUDY_2026-12-12.md](EMPLOY_EMPLOYMENT_EMPLOYEE_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *employment* as an English *employ + -ment* formation and *employer* as an agent noun from *employ*.
- Distinguished English *employee* (formed on the model of French *employé*) from the French-borrowed *employé* itself.
- Documented *unemployed* as un- plus the past participle, with no assumed intermediate verb *unemploy*; *unemployment*, *underemployment*, and *misemployment* are noun-based prefixal formations from *employment*.
- Research-only. No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for employ, employment, employer, employee, employé, unemployed, unemployment, underemployment, and misemployment (accessed 2026-12-12).


## 2026-12-12: Move / movement / movable family case study

- Added [MOVE_MOVEMENT_MOVABLE_FAMILY_CASE_STUDY_2026-12-12.md](MOVE_MOVEMENT_MOVABLE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *movement* and *movable* as historical French/Medieval Latin borrowings from later English formations; do not infer simple *move + -ment* or *move + -able* histories from spelling.
- Documented *remove* as Latin *re- + movere* via French, not a modern English derivative of *move*; *removable* is a clear English *remove + -able* candidate.
- Kept *immovable* and *immovability* as typed prefixal/suffixal candidates and distinguished participial forms from lexicalized adjectives.
- Research-only. No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for move, movement, moving, movable, immovable, remove, and removable (accessed 2026-12-12).

## 2026-12-12: Use / useful / useless family case study

- Added [USE_USEFUL_USELESS_FAMILY_CASE_STUDY_2026-12-12.md](USE_USEFUL_USELESS_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *use#noun → useful* and *use#noun → useless* alongside *use#verb → user*, preserving distinct POS nodes.
- Distinguished *usage* as a French borrowing; *usable* as an early borrowing with a probable later English re-formation; and *utilize/utility* as French/Italian/Latin-derived forms rather than straightforward English children of *use*.
- Documented the mixed English/French history of *misuse* and the noun-based prefixal formation of *reusable* from *usable*.
- Research-only. No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for use, useful, useless, usable, usage, user, misuse, utilize, utilization, and utility (accessed 2026-12-12).


## 2026-12-12: Care / careful / careless family case study

- Added [CARE_CAREFUL_CARELESS_FAMILY_CASE_STUDY_2026-12-12.md](CARE_CAREFUL_CARELESS_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *care#noun* from *care#verb*: *careful* and *careless* are noun-based, while *caring* as a verbal noun/adjective derives from the verb.
- Recorded the historical sense change in *careless* (originally “free from anxiety”) and the compound structures of *caretaker* and *caregiver*.
- Kept *carer* pending a direct lexical source check. Research-only; no graph edges or approvals changed.
- Sources: Online Etymology Dictionary entries for care, careful, carefully, carefulness, careless, caring, caretaker, and caregiver (accessed 2026-12-12).

## 2026-12-12: Help / helpful / helpless family case study

- Added [HELP_HELPFUL_HELPLESS_FAMILY_CASE_STUDY_2026-12-12.md](HELP_HELPFUL_HELPLESS_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *helper* and *helping* from verb *help* versus *helpful* and *helpless* from noun *help*.
- Documented *unhelpful* as an explicit un- + helpful formation and retained its related adverb/noun derivatives as candidates pending lexical/POS row checks.
- Kept *self-help* as a compound and *helpmeet* for separate historical research.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for help, helper, helpful, helpless, and unhelpful (accessed 2026-12-12).


## 2026-12-12: Govern / government / governance family case study

- Added [GOVERN_GOVERNMENT_GOVERNANCE_FAMILY_CASE_STUDY_2026-12-12.md](GOVERN_GOVERNMENT_GOVERNANCE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *government*, *governance*, and *governor* as Old French/Latin borrowings from the explicit English formations *governable* and *ungovernable*.
- Documented *governmental* as based on the noun *government* and *misgovernance* as based on *governance*, not automatically on the verb *misgovern*.
- Kept *misgovern* pending direct entry and sense verification. Research-only; no graph edges or approvals changed.
- Sources: Online Etymology Dictionary entries for govern, governable, governance, governmental, governor, and misgovernance (accessed 2026-12-12).

## 2026-12-12: Organize / organization / reorganize family case study

- Added [ORGANIZE_ORGANIZATION_REORGANIZE_FAMILY_CASE_STUDY_2026-12-12.md](ORGANIZE_ORGANIZATION_REORGANIZE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *organization* as a Medieval Latin borrowing from *organize*, and *disorganize* as a French borrowing, while retaining their modern morphological relationships as separate possible analyses.
- Identified *organizer* and *reorganize* as clear English formations; preserved competing French/native pathways for *reorganization*.
- Kept participial *organized/disorganized* forms separate from lexicalized adjectives and inflectional data.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for organize, organization, organized, organizer, reorganize, reorganization, disorganize, and disorganization (accessed 2026-12-12).


## 2026-12-12: Communicate / communication family case study

- Added [COMMUNICATE_COMMUNICATION_FAMILY_CASE_STUDY_2026-12-12.md](COMMUNICATE_COMMUNICATION_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *communication* as a French/Latin borrowing older in English than *communicate*, and *communicative* as a French/Latin borrowing rather than an automatic English -ive derivative.
- Identified *miscommunication* as explicitly mis- + *communication*. Kept communicator, communicatively, and tele-forms pending direct lexical/POS verification.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for communicate, communication, communicative, miscommunication, and communiqué (accessed 2026-12-12).

## 2026-12-12: Develop / development / redevelop family case study

- Added [DEVELOP_DEVELOPMENT_REDEVELOP_FAMILY_CASE_STUDY_2026-12-12.md](DEVELOP_DEVELOPMENT_REDEVELOP_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *development* and *developer* as direct English derivatives of *develop*, and *developmental* as based on the noun *development*.
- Distinguished *redevelopment* (re- + development) from *redevelop* (re- + develop); the noun is attested earlier than the verb.
- Documented *underdeveloped* as under- + past participle, and kept *undeveloped* unresolved pending exact prefix/sense verification.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for develop, development, developer, developmental, redevelop, redevelopment, and underdeveloped (accessed 2026-12-12).

## 2026-12-12: Manage / management / manager family case study

- Added [MANAGE_MANAGEMENT_MANAGER_FAMILY_CASE_STUDY_2026-12-12.md](MANAGE_MANAGEMENT_MANAGER_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *management* and *manager* as direct derivatives of *manage*, *managerial* as based on *manager*, and *manageability* as based on *manageable*.
- Documented that *mismanagement* is mis- + *management* and predates *mismanage*, preventing an assumed verb-first chain.
- Kept participial *mismanaged* distinct from lexicalized adjective senses. Research-only; no graph edges or approvals changed.
- Sources: Online Etymology Dictionary entries for manage, management, manager, managerial, manageable, manageability, mismanage, and mismanagement (accessed 2026-12-12).


## 2026-12-12: Play / playful / replay family case study

- Added [PLAY_PLAYFUL_REPLAY_FAMILY_CASE_STUDY_2026-12-12.md](PLAY_PLAYFUL_REPLAY_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished noun-based *playful* from verb-based *playable* and *replay*. Recorded the obsolete early sense of *playable* and its later modern sense.
- Kept *playmate* as a compound, *replay* noun as later conversion, and player/replayable/adverbial and nominal derivatives pending direct lexical-row checks.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for play, playful, playable, replay, and playmate (accessed 2026-12-12).

## 2026-12-12: Work / worker / workable family case study

- Added [WORK_WORKER_WORKABLE_FAMILY_CASE_STUDY_2026-12-12.md](WORK_WORKER_WORKABLE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *worker* and *workable* as verb-based formations, *working* as participial/adjectival, and *workaholic* as a blend modeled on *alcoholic*.
- Documented *unworkable* as un- + *workable* and *overwork* as a prefixal verb with later noun use. Kept compound and uncertain seed forms pending.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for work, worker, workable, overwork, and workaholic (accessed 2026-12-12).

## 2026-12-12: Run / runner / rerun family case study

- Added [RUN_RUNNER_RERUN_FAMILY_CASE_STUDY_2026-12-12.md](RUN_RUNNER_RERUN_FAMILY_CASE_STUDY_2026-12-12.md).
- Documented the historical merger of related Old English verbs behind modern *run*, and separated inflectional *ran/running* from derivational forms.
- Identified *rerun*, *overrun*, and *outrun* as prefixal formations while keeping runner, runny, and underrun pending direct lexical/POS verification.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for run, rerun, overrun, and outrun (accessed 2026-12-12).


## 2026-12-12: Read / readable / reread family case study

- Added [READ_READABLE_READER_FAMILY_CASE_STUDY_2026-12-12.md](READ_READABLE_READER_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *readable* as read + -able, *readability* as readable + -ity, and *unreadable* as un- + readable.
- Distinguished verbal-noun *reading*, later noun *read*, and irregular past-tense *read* from derivational forms. Documented *reread* and *misread* as prefixal verbs with historical sense shifts.
- Kept reader and unread pending direct lexical/POS verification. Research-only; no graph edges or approvals changed.
- Sources: Online Etymology Dictionary entries for read, readable, readability, reading, reread, misread, and unreadable (accessed 2026-12-12).

## 2026-12-12: Write / writer / rewrite family case study

- Added [WRITE_WRITER_REWRITE_FAMILY_CASE_STUDY_2026-12-12.md](WRITE_WRITER_REWRITE_FAMILY_CASE_STUDY_2026-12-12.md).
- Documented the irregular *write/wrote/written* paradigm and distinguished inflectional/participial forms from derivation.
- Identified *overwrite* as a clear over- + write formation and *unwritten* as un- + past participle; treated handwritten as a compound participial form.
- Kept writer, writable, rewrite, underwrite, writerly, and underwriting pending direct lexical/POS checks where this pass lacked exact source entries.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for write and unwritten (accessed 2026-12-12).

## 2026-12-12: Learn / learner / learning family case study

- Added [LEARN_LEARNER_LEARNING_FAMILY_CASE_STUDY_2026-12-12.md](LEARN_LEARNER_LEARNING_FAMILY_CASE_STUDY_2026-12-12.md).
- Identified *learning* as a verbal noun, *learned* as a lexicalized past-participial adjective, *learnable* as learn + -able, and *unlearn* as a reversative un- formation.
- Preserved the historical ambiguity of *unlearned*, including older forms related to the separate verb *lere* “teach.”
- Kept learner and relearn pending direct source/POS checks and unlearnt in the inflectional layer.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for learn, learning, learned, learnable, unlearn, unlearned, and learnt (accessed 2026-12-12).


## 2026-12-12: Nation / national / international family case study

- Added [NATION_NATIONAL_INTERNATIONAL_FAMILY_CASE_STUDY_2026-12-12.md](NATION_NATIONAL_INTERNATIONAL_FAMILY_CASE_STUDY_2026-12-12.md).
- Preserved the dual French-borrowing and English nation + -al account for *national*.
- Identified *nationalize → nationalization*, *national → international*, and *national → multinational* as supported branches; left -ism/-ist/-istic and denationalize forms pending direct source checks.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for nationalize, nationalization, national, international, and multinational (accessed 2026-12-12).

## 2026-12-12: Decide / decision / decisive family case study

- Added [DECIDE_DECISION_DECISIVE_FAMILY_CASE_STUDY_2026-12-12.md](DECIDE_DECISION_DECISIVE_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished *decision* as an older French/Latin borrowing from *decide* and *decisive* as a Medieval Latin-derived adjective.
- Documented *indecisive* as in- + decisive, *indecision* as in- + decision with a French-model alternative, and *undecided* as un- + past participle.
- Kept adjective/participle POS distinctions and candidate adverb/noun derivatives pending exact lexical-row checks.
- Research-only; no graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for decide, decision, decisive, indecisive, undecided, indecision, and undecisive (accessed 2026-12-12).

## 2026-12-12: Form / formal / formation family case study

- Added [FORM_FORMAL_FORMATION_FAMILY_CASE_STUDY_2026-12-12.md](FORM_FORMAL_FORMATION_FAMILY_CASE_STUDY_2026-12-12.md).
- Distinguished French/Latin borrowing histories for *form*, *formal*, *formation*, *formative*, *reformation*, *transform*, and *transformation* from English formations such as *formal → formally* and *formal → formalize*.
- Flagged the broad *form/conform/inform/transform* seed cluster as a false-edge risk: shared spelling and Latin roots do not prove direct modern English derivation.
- Left multiple seed forms pending exact source/POS/sense checks; no graph edges or approvals changed.
- Sources: Online Etymology Dictionary entries for form, formal, formally, formalize, formation, formative, reformation, and transform (accessed 2026-12-12).


## 2026-12-12: Exact-source reconciliation for named-family case studies

- Rechecked previously unresolved seed forms against their individual Etymonline entries and corrected seven case studies.
- `communicator` is a Late Latin agent-noun borrowing from *communicare*, while `telecommunication` is a French borrowing from tele- + *communication*; neither is treated as a fresh English suffixal derivative of the verb.
- Confirmed `player` as an Old English agent noun from *play* and `runner` as an agent noun from *run*.
- Confirmed `workman` as an Old English compound of *work* + *man*.
- Confirmed `writer` as an Old English agent noun, `rewrite` as re- + *write*, and `underwrite` as an Old English under- + *write* loan-translation of Latin *subscribere*.
- Confirmed `undeveloped` as un- + past participle of *develop*, distinct from `underdeveloped` (under- + past participle).
- Added source support for `mover`, `unmoved`, and `removal`, clarifying that removal is remove + -al and unmoved is un- + past participle.
- These are research-note corrections only. No seed membership, graph edge, human decision, approval, or production data changed.
- Sources: Online Etymology Dictionary entries for communicator, telecommunication, player, runner, workman, writer, rewrite, underwrite, underwriter, undeveloped, mover, unmoved, and removal (accessed 2026-12-12).


## 2026-12-12: Additional source verification for care and govern families

- Confirmed *uncaring* is un- + *caring* and clarified that *carelessness* has an Old English formation, while its modern negligence sense may be a fresh formation.
- Confirmed *misgovern* is mis- + *govern* and *ungovernable* is un- + *governable*. Kept *misgovernance* as a separate noun-based branch from *governance*.
- Updated the care and govern case studies with exact entries. No graph edges or approvals changed.
- Sources: Online Etymology Dictionary entries for uncaring, caring, carelessness, governable, misgovern, ungovernable, and misgovernance (accessed 2026-12-12).

## 2026-12-12: Necessary-family direction correction

- Corrected [NAMED_FAMILY_BOUNDARY_FOLLOWUP_2026-12-12.md](NAMED_FAMILY_BOUNDARY_FOLLOWUP_2026-12-12.md): *necessitate* is traced to Medieval Latin *necessitatus* from *necessitare*, from Latin *necessitas*. This does not establish an English directed edge *necessity → necessitate*.
- Retained *necessary → necessarily* and *necessary → unnecessary* as English derivational candidates; kept the shared Latin *necessitas* ancestry in the historical relation layer.
- No human decision or graph edge was changed or approved.
- Sources: Online Etymology Dictionary entries for necessary, necessity, necessarily, unnecessary, necessitate, and necessitation (accessed 2026-12-12).

## 2026-12-12: Expanded value-family source audit

- Expanded [VALUE_VALUABLE_EVALUATE_FAMILY_CASE_STUDY_2026-12-12.md](VALUE_VALUABLE_EVALUATE_FAMILY_CASE_STUDY_2026-12-12.md) with *invaluable*, *valueless*, *overvalue*, *undervalue*, and *devalue*.
- Recorded the two distinct sense histories of *invaluable*: the older “too valuable to estimate” formation from value + -able with in-, and a later “worthless” sense from in- + valuable.
- Corrected *devalue* as a back-formation from *devaluation*, not a simple de- + value verb.
- No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for invaluable, valueless, overvalue, undervalue, devaluation, and devalue (accessed 2026-12-12).

## 2026-12-12: Expanded nation-family source audit

- Expanded [NATION_NATIONAL_INTERNATIONAL_FAMILY_CASE_STUDY_2026-12-12.md](NATION_NATIONAL_INTERNATIONAL_FAMILY_CASE_STUDY_2026-12-12.md) with source-verified *nation*, *nationalist*, *nationalism*, *nationality*, *internationalism*, *internationalize*, *internationalization*, and *denationalize*.
- Confirmed *nationalist → nationalism*, *international → internationalism*, *international → internationalize*, and *international → internationalization*. The source explicitly analyzes *internationalization* as international + -ization, not necessarily as a derivative of *internationalize*.
- Kept *denationalize*'s French borrowing pathway distinct from its transparent de- + nationalize structure.
- No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for nation, national, nationalist, nationalism, nationality, international, internationalism, internationalize, internationalization, and denationalize (accessed 2026-12-12).


## 2026-12-12: Expanded primary named-family source evidence ledger

- Updated `data/research/named_family_external_evidence.json` with individually verified lexical source records for the necessary, value, nation, care, govern, play, run, work, write, develop, move, communicate, and employ families.
- Added direct entry provenance for previously unresolved forms including *player*, *runner*, *workman*, *writer*, *rewrite*, *underwrite*, *underwriter*, *undeveloped*, *underdeveloped*, *mover*, *unmoved*, *removal*, *communicator*, *telecommunication*, *misgovern*, *uncaring*, *carelessness*, and several nation/value/employ derivatives.
- Corrected the necessary-family interpretation to explicitly reject an unsupported direct English *necessity → necessitate* edge, and corrected the move-family note to treat *movement* as an Old French/Medieval Latin borrowing rather than a straightforward English *move + -ment* coinage.
- Preserved all 31 `human_decision` fields as `pending`. No edge approvals, graph changes, seed changes, or production data were made.
- The evidence ledger remains a source-backed research aid, not a human decision or approval file.


## 2026-12-12: Refined differentiate and educate source coverage

- Confirmed *undifferentiated* is un- + the past participle of *differentiate*, so it belongs in a typed participial/prefix relation rather than an unresolved adjective derivation.
- Confirmed *educator* as a Latin agent noun from the past-participial stem of *educare*, *educative* as Latin participial stem + -ive, *educability* as *educable + -ity*, *uneducated* as un- + past participle, and *miseducate* as mis- + educate.
- Updated both case studies and the primary external-evidence ledger while keeping all human decisions pending.
- No graph edges, seeds, human decisions, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries for undifferentiated, differentiate, differentiation, educator, educative, educational, educability, uneducated, and miseducate (accessed 2026-12-12).


## 2026-12-12: Reconcile all named-family evidence interpretations

- Audited all 31 entries in `data/research/named_family_external_evidence.json` against the case-study findings and corrected overbroad or unsupported relationship claims.
- Corrected *creator* to a Latin agent-noun borrowing rather than a simple English *create + -or* derivative; corrected *possibility* to its Old French/Latin borrowing history rather than an assumed English *possible + -ity* formation.
- Corrected *movement* to its Old French/Medieval Latin borrowing history, and separated *care* noun and verb branches. Kept *carer*, *workless*, *underwork*, *underrun*, *reader*, *writable*, *writerly*, *learner*, and *relearn* pending direct lexical evidence.
- Clarified *disorganize* and *denationalize* as French entry histories with transparent modern prefix structure, and preserved distinct paths for *education*, *educator*, and participial forms.
- All 31 `human_decision` values remain `pending`. No graph edges or production data were modified.


## 2026-12-12: Wiktionary cross-checks for remaining named-family forms

- Added independently attributed Wiktionary evidence for *carer* (care + -er), *underwork* (under- + work), *runny* (run + -y), *underrun* (under- + run), *reader* (Old English agent noun), *writable* (write + -able), *writerly* (writer + -ly), *learner* (learn + -er), *relearn* (re- + learn), and *replayable* (replay + -able).
- Updated seven case studies and the primary external-evidence ledger. Etymonline and Wiktionary sources remain separately identified; no source claims were silently attributed to the wrong dictionary.
- Kept POS and sense distinctions, particularly the multiple verb/noun senses of *underwork* and *underrun*.
- All 31 family human decisions remain pending. No graph edges, seed memberships, approvals, or production data changed.


## 2026-12-12: Clarified ambiguous connect, happy, and employ pathways

- Corrected the primary evidence ledger to preserve Etymonline's warning that *disconnect* may be a back-formation from *disconnection*, rather than assuming a simple directed dis- + connect history.
- Preserved both source-supported analyses of *unhappily*: un- + happily, or unhappy + -ly.
- Distinguished English *employee* (employ + -ee, modeled on French employé) from the French-borrowed noun *employé*, and retained *employer* as a separate agent-noun branch.
- All affected human decisions remain pending; no graph edges or production data changed.


## 2026-12-12: Expanded form / conform / inform / reform source audit

- Reworked [FORM_FORMAL_FORMATION_FAMILY_CASE_STUDY_2026-12-12.md](FORM_FORMAL_FORMATION_FAMILY_CASE_STUDY_2026-12-12.md) with direct evidence for conform, conformity, conformable, conformist, conformism, conformation, reform, reformation, reformer, reformist, re-formation, inform, information, informative, informational, misinform, and misinformation.
- Distinguished French/Latin borrowing histories from English formations: *conformable*, *conformist*, *conformism*, *reformer*, *reformist*, *misinform*, *misinformation*, and *informational* have supported English formation paths; *conformity*, *conformation*, *information*, *reformation*, and *informative* have separate borrowing histories.
- Kept the hyphenated *re-formation* distinct from *reformation*. Updated the primary source-evidence ledger without changing human decisions.
- No graph edges, seeds, approvals, or production data changed.
- Sources: Online Etymology Dictionary entries linked in the updated form-family case study (accessed 2026-12-12).


## 2026-12-12: Exact pathway updates for act / produce / connect

- Updated the combined case study and primary evidence ledger with direct source checks.
- Added *acting* as a typed participial/gerund form and *actionable* as action + -able, based on the noun *action*, not the verb *act*.
- Confirmed *reproduction* from *reproduce*, *reproductive* from *reproduce + -ive*, and separated the distinct spellings/bases *reproducible* (Wiktionary: reproduce + -ible), *reproduceable* (Etymonline: reproduce + -able), and *reproductible* (Etymonline: reproduction + -able).
- Confirmed *reconnection* as re- + *connection*, not automatically from *reconnect*; *connectable* is connect + -able; *unconnected* is un- + the past participle of connect.
- All 31 human decisions remain pending. No graph edges, approvals, or production data changed.


## 2026-12-12: Named-family coverage index and next validation queue

- Added [NAMED_FAMILY_RESEARCH_COVERAGE_AND_NEXT_AUDIT_2026-12-12.md](NAMED_FAMILY_RESEARCH_COVERAGE_AND_NEXT_AUDIT_2026-12-12.md), mapping all 31 named-family seed groups to their case-study notes.
- The index explicitly distinguishes initial research coverage from full lexical-row validation and human adjudication.
- Added a prioritized queue of remaining POS, sense, immediate-base, and source checks, including ambiguous or source-conflicted forms.
- The evidence ledger remains at 31 pending human decisions; no edge approvals, graph changes, seed changes, or production data were made.


## 2026-12-12: Direct Boku named-family lexical/POS coverage audit

- Added [BOKU_NAMED_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md](BOKU_NAMED_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md), comparing all 332 unique expected lemmas across 31 named-family seeds with the active `vocabulary.json` and `word-metadata.json`.
- Found 148/332 expected lemmas present and 184 absent. All 148 present forms have non-empty POS metadata; only two (*beautiful*, *beautifully*) have morphology metadata explicitly marked verified.
- This is a read-only coverage diagnostic. Missing forms are not automatic import recommendations; each still requires lexical status, POS/sense, provenance, licensing, and relation-type review.
- Updated the named-family coverage index to include this distinction between research coverage and active Boku vocabulary coverage.
- No vocabulary, metadata, family seeds, graph edges, human decisions, or production data changed.


## 2026-12-12: Cross-check named-family gaps against curated family memberships

- Compared the 184 named-family seed lemmas absent from active `vocabulary.json` against all 40 groups in `word-families.json`.
- Found 28 missing active-vocabulary forms already present in curated family membership groups; 156 are absent from both active vocabulary and curated family membership.
- Added the overlap list to the Boku lexical/POS coverage audit and updated the coverage index. These overlaps are review candidates only, not approvals or import instructions.
- No vocabulary, family membership, metadata, graph, human decision, or production data changed.


## 2026-12-12: Curated-family missing-word review queue

- Added [BOKU_CURATED_FAMILY_MISSING_WORD_REVIEW_QUEUE_2026-12-12.md](BOKU_CURATED_FAMILY_MISSING_WORD_REVIEW_QUEUE_2026-12-12.md), isolating the 28 expected named-family forms that are absent from active vocabulary but already occur in curated family membership groups.
- Added expected POS and source/formation cautions for each word, including homograph splits, borrowing histories, ambiguous immediate bases, and noun-versus-verb nodes.
- The queue is for prioritized human lexical review only. No entries were added to `vocabulary.json`, `word-metadata.json`, or `word-families.json`; no graph edges or human decisions changed.


## 2026-12-12: Reconcile MorphyNet candidate direction for necessity → necessitate

- Clarified the named-family boundary note and directed graph schema: MorphyNet contains a candidate `necessity#noun → necessitate#verb` edge with an `-ate` analysis, but Etymonline traces English *necessitate* through Medieval Latin *necessitatus/necessitare* from Latin *necessitas*, while English *necessity* entered through Old French/Latin.
- The MorphyNet record is preserved as a source-attributed candidate and remains pending; it is not presented as an accepted English derivation. The relationship may reflect a Latin formation pathway.
- Clarified that the 148/332 active-vocabulary coverage figure is distinct from the earlier 328/332 exploratory-graph coverage figure. Graph presence does not imply dictionary inclusion or production approval.
- No source edge, graph record, human decision, or production data was removed or approved.


## 2026-12-12: Full curated-family vocabulary coverage audit

- Extended the Boku lexical/POS coverage report to all 40 curated `word-families.json` groups, not only the 31 named-family research seeds.
- Found 254 unique curated words: 188 present in active vocabulary and 66 absent. Five of the 66 absent words still have POS metadata (`differ`, `rely`, `wonderful`, `knowledge`, `knowledgeable`); 61 have no POS metadata.
- Added the full per-family list of 66 absent curated words. These remain integrity/review findings, not automatic import recommendations.
- No active vocabulary, metadata, curated family, graph, or human decision data changed.


## 2026-12-12: Metadata-only vocabulary integrity check

- Compared all keys in `word-metadata.json` with active `vocabulary.json`.
- Found 11,422 metadata records versus 10,865 active vocabulary rows. All active vocabulary words have metadata, but 557 metadata-only records are absent from active vocabulary.
- Five of the 66 curated-family missing words have POS metadata already (`differ`, `rely`, `wonderful`, `knowledge`, `knowledgeable`); 61 have neither vocabulary rows nor metadata.
- Documented this as a superset/integrity finding, not a deletion or import recommendation. No active data changed.


## 2026-12-12: Full morphology metadata coverage check

- Scanned all 11,422 entries in `word-metadata.json`; only two have a morphology object marked verified: `beautiful` and `beautifully`.
- Added the full-dataset statistic to the Boku lexical/POS coverage report and the named-family coverage index.
- This confirms that the source-backed family case studies are not yet represented as per-word verified morphology segments in the active metadata. No morphology metadata was generated or imported automatically.


## 2026-12-12: Curated-only family extension research

- Compared the 31 named-family audit seeds with the 40 curated `word-families.json` groups: 16 anchors overlap, leaving 24 curated-only families.
- Added [CURATED_FAMILY_EXTENSION_CASE_STUDIES_2026-12-12.md](CURATED_FAMILY_EXTENSION_CASE_STUDIES_2026-12-12.md) for five curated-only groups: entrepreneur, hope, kind, perform, and predict.
- Key findings include *entrepreneurial* as entrepreneur + -ial; *hopeful/hopefully* and *hopeless/hopelessly* as separate noun-based branches; POS-sensitive adjective/adverb histories for *kindly*; *performance* and *performer* as separate derivatives of perform; and *prediction* predating English *predict*, which may be a back-formation.
- Nineteen curated-only groups remain for source-led review. No curated memberships, active vocabulary, metadata, graph edges, human decisions, or production data changed.


## 2026-12-12: Second curated-only family extension batch

- Added [CURATED_FAMILY_EXTENSION_CASE_STUDIES_2_2026-12-12.md](CURATED_FAMILY_EXTENSION_CASE_STUDIES_2_2026-12-12.md) for rely, responsible, succeed, vary, and wonder.
- Key findings: *rely → reliable → reliability* with negative branch *unreliable*; *responsibility* from *responsible* and *irresponsible* as in- + responsible; *success* predates English *succeed* and is a Latin borrowing; *variety/various/variation/variable* have French/Latin borrowing histories; *wonderful* derives from wonder (noun) while *wonderment* derives from wonder (verb).
- Twelve of the 24 curated-only family anchors now have case-study coverage (including differ and inform already documented elsewhere); twelve remain.
- No curated membership, active vocabulary, metadata, graph edges, human decisions, or production data changed.


## 2026-12-12: Third curated-only family extension batch

- Added [CURATED_FAMILY_EXTENSION_CASE_STUDIES_3_2026-12-12.md](CURATED_FAMILY_EXTENSION_CASE_STUDIES_3_2026-12-12.md) for friend, comfort, depend, appear, accept, and apply.
- Key findings: *friendly* and *friendship* are separate derivatives of friend; *comfortable* and *acceptable* entered through French/Latin rather than simple modern English suffixation; *dependable* is depend + -able while *dependent/dependence* have borrowing histories; *appearance* is borrowed while *disappear → disappearance* is an English branch; *application/applicant* have Latin histories while *applicable → inapplicable* is a typed English branch.
- Eighteen of the 24 curated-only families now have source-led case-study coverage. Six remain: believe, explain, know, science, strong, and train.
- No curated membership, active vocabulary, metadata, graph edges, human decisions, or production data changed.


## 2026-12-12: Fourth curated-only family extension batch and coverage completion

- Added [CURATED_FAMILY_EXTENSION_CASE_STUDIES_4_2026-12-12.md](CURATED_FAMILY_EXTENSION_CASE_STUDIES_4_2026-12-12.md) for believe, explain, know, science, strong, and train.
- Key findings: *belief* has an older Germanic noun history and spelling shaped by analogy with *believe*; *explanation* and *explanatory* have Latin/French histories; *knowledge* has an obscure second element and should not be segmented as know + -ledge; *strength* is an inherited Germanic abstract noun; *scientist* is an English hybrid coinage from Latin scientia; *trainer* and *trainee* are distinct agent/recipient formations from train.
- All 24 curated-only family anchors now have source-led case-study coverage, either in the original named-family studies or the four extension batches.
- This completes initial research coverage of all 31 named-family seeds and all 40 curated family anchors. It does not complete individual lexical/POS validation or human adjudication. No curated membership, active vocabulary, metadata, graph edges, human decisions, approvals, or production data changed.


## 2026-12-12: Structured evidence ledger for curated-only families

- Added `data/research/curated_family_extension_evidence.json` with 24 family-specific evidence notes and 98 source records for the curated-only groups.
- The 24 notes cover entrepreneur, hope, kind, perform, predict, rely, responsible, succeed, vary, wonder, friend, comfort, depend, appear, accept, apply, believe, explain, know, science, strong, train, differ, and inform.
- All 24 `human_decision` fields are `pending`; the file explicitly states that it is research-only and not a production import or approval ledger.
- The combined named-family and curated-only research coverage now comprises 55 family-specific anchors, while individual lexical/POS validation and human adjudication remain open.
- No curated membership, active vocabulary, POS metadata, morphology metadata, graph edges, human decisions, approvals, or production data changed.


## 2026-12-12: Cross-ledger structural validation

- Reparsed both evidence JSON files and compared their family IDs with the seed and curated-family files.
- Confirmed 31 named-family seeds have 31 matching pending evidence notes, and all 24 curated-only groups have 24 matching pending extension notes.
- Confirmed no curated-only family is missing an extension evidence note, no extension note points outside the curated-only set, and all 55 notes contain at least one source record.
- Combined source-record count across both ledgers: 299. Every human decision remains pending.
- Confirmed all four curated-family extension case-study documents and the coverage/lexical audit documents exist on the research branch.
- No vocabulary, POS metadata, morphology metadata, family membership, graph edges, human decisions, approvals, or production data changed.


## 2026-12-12: Metadata-only curated-word review queue

- Added [BOKU_METADATA_ONLY_CURATED_WORD_REVIEW_QUEUE_2026-12-12.md](BOKU_METADATA_ONLY_CURATED_WORD_REVIEW_QUEUE_2026-12-12.md) for the five curated forms that have POS/syllable metadata but no active vocabulary row: differ, rely, wonderful, knowledge, and knowledgeable.
- Recorded their POS, syllable counts, family membership, and lexical-source cautions.
- Their presence in metadata does not prove accidental deletion. Repository history and vocabulary inclusion policy must be checked before any restoration. No active vocabulary or metadata changed.


## 2026-12-12: Git-history check for metadata-only curated words

- Checked historical `vocabulary.json` snapshots from the initial 5,000-word import through later expansion commits. `differ`, `rely`, `wonderful`, `knowledge`, and `knowledgeable` were already absent in the earliest checked snapshot and were not recently deleted.
- Identified the separate metadata expansion commit `745ae01e66` (“Expand dictionary word classes with WordNet lexical entries”), consistent with `word-metadata.json` being a WordNet-derived superset rather than a strict mirror of active vocabulary.
- Updated the metadata-only review queue to treat these as inclusion candidates, not recovery of deleted rows. No active vocabulary or metadata changed.


## 2026-12-12: Directed graph schema refinement from 55-family audit

- Extended [DIRECTED_WORD_FAMILY_SCHEMA.md](DIRECTED_WORD_FAMILY_SCHEMA.md) with proposed formation subtypes surfaced by the 55-family research: suffixation, prefixation, back-formation, conversion, agent/recipient noun, verbal noun, participial form, prefix-plus-participle, compound, blend, loan translation, and analogical formation.
- Added examples showing why historical borrowing must remain separate from productive English derivation and why exact immediate bases must be preserved rather than flattening every relationship to the family anchor.
- This is a schema-design recommendation only. No production schema, graph records, scripts, edges, or approvals changed.


## 2026-12-12: Full 30-form separate curated-group audit

- Expanded [SEPARATE_FAMILY_BOUNDARY_CASE_STUDY_2026-12-12.md](SEPARATE_FAMILY_BOUNDARY_CASE_STUDY_2026-12-12.md) beyond the original eight-form seed to cover all 30 entries in the current curated `separate` group.
- Classified the group into English derivatives, French/Latin borrowing histories, inflections/participles, rare/technical forms, and unresolved immediate-base cases.
- Added exact Wiktionary evidence for *separably*, *separableness*, *separatively*, *separatory*, *separatistic*, *separability*, and *separateness*, and Etymonline evidence for *separatism*, *separatist*, *separator*, *separatrix*, *separationist*, and *separationism*.
- Updated the primary named-family evidence ledger while preserving its human decision as pending. No curated membership or production data changed.


## 2026-12-12: Expanded act curated membership forms

- Added the remaining curated `act` group forms to the combined case study: `acted` is an inflectional past/participle form, while `reactivate` is re- + `activate`, not directly re- + `act`.
- Added source records to the named-family evidence ledger; all human decisions remain pending.
- No active vocabulary, POS/morphology metadata, curated membership, graph edges, approvals, or production data changed.


## 2026-12-12: Completed use curated-family member coverage

- Expanded the use-family case study with the curated forms `reuse`, `reusable`, and `reuseable`.
- Confirmed *reuse* is re- + use in both verb and noun uses; *reusable* is re- + usable; *reuseable* is an alternative spelling of *reusable*, not a separate derivational lemma.
- Updated the primary evidence ledger and kept all decisions pending. No vocabulary or graph data changed.


## 2026-12-12: Completed move curated-group form coverage

- Expanded the move-family case study to include the full curated group's remaining forms: *moved*, *remover*, and *unmoved*.
- Classified *moved* as an inflectional past/participle form, *unmoved* as un- + past participle, and *remover* as a candidate agent noun still requiring direct lexical/POS evidence.
- Updated the primary source ledger for the participial form; all human decisions remain pending. No active vocabulary or graph data changed.


## 2026-12-12: Completed govern curated-group form coverage

- Added *governing* to the govern-family case study and source ledger as a present participle/verbal noun, with lexicalized adjective uses kept POS/sense-specific.
- This completes the five curated `govern` group members without treating the participle as a new derivational lemma.
- All human decisions remain pending; no vocabulary, graph, or production data changed.


## 2026-12-12: Completed write curated-group form coverage

- Expanded the write-family case study with the curated forms *written* and *rewriting*.
- Classified *written* as the irregular past participle of write with lexicalized adjective uses, and *rewriting* as the present participle/verbal noun of rewrite.
- Updated the primary evidence ledger. All human decisions remain pending; no vocabulary or graph data changed.


## 2026-12-12: Curated family relation-type synthesis

- Added [CURATED_FAMILY_RELATION_TYPE_REVIEW_2026-12-12.md](CURATED_FAMILY_RELATION_TYPE_REVIEW_2026-12-12.md), synthesizing relation-boundary findings across all 40 curated groups.
- The synthesis recommends a layered WordCard display: direct English derivatives first; inflections/participles separately; historical borrowings/shared roots, compounds/blends, and rare/technical forms in labelled related-word sections.
- This is a design/research recommendation only. No curated family list or production UI was changed.


## 2026-12-12: Full act curated-group boundary review

- Completed the 14-member curated `act` group review, adding *actress*, *react*, *reaction*, and *reactive* alongside earlier *acted*, *acting*, *actionable*, and *reactivate*.
- Key boundary: *actress* is actor + -ess; *react* has distinct “respond” and “perform again” senses; *reaction* is re- + the noun *action* (modeled on French/Latin), not automatically react + -ion; *reactive* is react + -ive.
- Updated the case study and primary source ledger; all decisions remain pending. No active data changed.


## 2026-12-12: Completed nation curated-group adverb forms

- Confirmed *nationally* is national + -ly and *internationally* is international + -ly using Wiktionary's explicit etymology trees.
- Updated the nation case study and primary evidence ledger. These are adjective-based adverb branches, not direct derivatives of the noun *nation*.
- All decisions remain pending; no vocabulary or graph data changed.


## 2026-12-12: Completed differ and inform curated-group member checks

- Confirmed *differently* is different + -ly via Wiktionary and updated the differ/different case study and primary evidence ledger.
- Added *informed* as a past-participial adjective from inform and *uninformed* as un- + the past participle, completing the inform curated group.
- All human decisions remain pending; no active vocabulary or graph data changed.


## 2026-12-12: Exact-token coverage check of all curated family members

- Mapped every current curated group to its corresponding source-led case-study note and ran exact-token checks against the full member lists.
- Confirmed all 254 unique curated member words across all 40 groups are mentioned in their mapped research notes.
- This is documentation coverage only. Individual words may still be marked as borrowings, inflections, participles, rare/technical forms, or unresolved candidates; mention does not equal source adjudication or graph approval.
- No curated membership or production data changed.


## 2026-12-12: Full named-seed lemma documentation coverage and source count refresh

- Ran exact-token coverage checks across all 31 named-family case-study mappings: all 332 expected seed lemmas are now mentioned in their corresponding research notes.
- Revalidated both structured evidence ledgers: 31 named-family notes with 258 source records, plus 24 curated-only notes with 98 source records.
- Combined total: 55 family-specific notes and 356 source records. All 55 human decisions remain pending.
- The checks measure documentation/source coverage only; they do not establish that every form is a valid lemma, approve any edge, or authorize production import.


## 2026-12-12: Machine-readable lexical coverage snapshot

- Added `data/research/word_family_lexical_coverage_audit.json`, joining 483 unique words from the 31 named-family seed groups and 40 curated groups with active vocabulary presence, metadata presence, POS, morphology verification, family membership, and pending review status.
- Revalidated the snapshot: 332 named expected lemmas (148 active / 184 absent), 254 curated unique words (188 active / 66 absent), 10,865 vocabulary rows, 11,422 metadata entries, 557 metadata-only records, zero active vocabulary words missing metadata, and two verified morphology entries.
- All 483 records remain `human_decision: pending` and `review_status: not_adjudicated`. This is a read-only research snapshot, not an import or approval list.


## 2026-12-12: Completed necessary-family rare derivative checks

- Verified *necessitous* as necessity + -ous (after Middle French *nécessiteux*), *necessitously* as necessitous + -ly, and *unnecessariness* as unnecessary + -ness.
- These are rare/archaic or low-frequency forms; documented their POS and immediate bases and flagged them as low-priority learner-dictionary candidates.
- Updated the boundary follow-up and primary evidence ledger. The MorphyNet necessity → necessitate candidate remains pending; no edge was approved.


## 2026-12-12: Resolved value-family adverb and invaluable sense pathways

- Confirmed *valuably* is valuable + -ly via Wiktionary.
- Rechecked *invaluable*: Etymonline explicitly distinguishes the older “too valuable to estimate” formation (in- + value verb + -able) from the later “worthless” sense (in- + valuable). Wiktionary records the latter as a piecewise doublet/contranym with obsolete sense.
- Updated the value case study and structured evidence note; all human decisions remain pending.


## 2026-12-12: Resolved communicate-family pending forms

- Verified *communicatively* = communicative + -ly; *communicational* = communication + -al; *miscommunicate* = mis- + communicate; *telecommunicate* = tele- + communicate; and *telecommunicator* = tele- + communicator.
- Important correction: *telecommunicator* is not an agent noun formed from *telecommunicate* + -or. Wiktionary records emergency call-taker and science-fiction device senses.
- Updated the communicate case study and primary evidence ledger. All human decisions remain pending; no production data changed.


## 2026-12-12: Resolved develop/manage adverb and prefix forms

- Verified *developmentally* = developmental + -ly, *managerially* = managerial + -ly, and *unmanageable* = un- + manageable using Wiktionary's explicit etymology trees.
- Updated both family case studies and the primary evidence ledger. All decisions remain pending; no active vocabulary or graph data changed.


## 2026-12-12: Resolved play/work family segmentation and compound forms

- Verified *playfully* = playful + -ly, *playfulness* = playful + -ness, and *playmate* = play + mate (compound).
- Confirmed *playability* has two Wiktionary analyses: play + -ability or playable + -ity. Kept both rather than forcing one immediate base.
- Verified *workability* = work + -ability, *unworkability* = un- + workability, *workwoman* = work + -woman (compound), and *workless* = work + -less.
- Updated both case studies and the primary evidence ledger. No active data changed; all decisions remain pending.


## 2026-12-12: Employ / decide / move lexical and POS spot-check

- Added [EMPLOY_DECIDE_MOVE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md](EMPLOY_DECIDE_MOVE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md), checking forms previously marked for exact immediate-base/POS verification.
- Confirmed *employable* = employ + -able, *employability* = employable + -ity, and *reemployment* = re- + employment. Kept *unemployable* pending direct entry-level formation evidence.
- Confirmed *decisively* = decisive + -ly, *decisiveness* = decisive + -ness, and *indecisiveness* = indecisive + -ness. *Indecisively* is listed as a derived term but remains pending direct immediate-base verification; *decisional* remains unresolved.
- Confirmed *movability*'s modern analysis as move + -ability while preserving movable's Old French history; confirmed *immovably* = immovable + -ly, *immovability* = immovable + -ity, *unmovable* = un- + movable, and *unmovably* = unmovable + -ly. Kept *remover* pending.
- Added the direct source records to the primary named-family evidence ledger. All human decisions remain pending; no graph edges, seed memberships, or production data were changed.


## 2026-12-12: Completed read-family adverb and unread sense audit

- Confirmed *readably* = readable + -ly.
- Verified *unread* = un- + read and has three POS categories: adjective (“not having been read”), verb (“undo the process of reading”), and computing noun (an unread message).
- Updated the read-family case study and primary evidence ledger to preserve the distinct POS/sense records.
- All human decisions remain pending; no vocabulary or graph data changed.


## 2026-12-12: Care / help lexical and POS spot-check

- Added [CARE_HELP_LEXICAL_POS_SPOT_CHECK_2026-12-12.md](CARE_HELP_LEXICAL_POS_SPOT_CHECK_2026-12-12.md).
- Confirmed *carefully* = careful + -ly, *carefulness* = careful + -ness, *carelessly* = careless + -ly, and *caring* = care + -ing; preserved Old English antecedents and historical sense changes for carefully/carefulness/carelessness.
- Confirmed *uncaring* = un- + caring. Kept *carer* pending a direct lexical source check.
- Confirmed *helpfully* = helpful + -ly, *helpfulness* = helpful + -ness, *helplessly* = helpless + -ly, *helplessness* = helpless + -ness, and *unhelpful* = un- + helpful. Oxford confirms *unhelpfully* as an adverb; its exact immediate formation and *unhelpfulness*'s immediate-base line remain pending direct checks.
- Recorded the source rows in the primary named-family evidence ledger. All human decisions remain pending; no graph edges, seed memberships, or production data changed.


## 2026-12-12: Corrected learnability bracketing and verified learned derivatives

- Wiktionary explicitly analyzes *learnability* as learn + -ability, not learnable + -ity. Updated the immediate-base analysis accordingly.
- Verified *learnedness* = learned + -ness and *learnedly* = learned + -ly.
- Updated the learn-family case study and primary evidence ledger. All human decisions remain pending.


## 2026-12-12: Play / work lexical and POS spot-check

- Added [PLAY_WORK_LEXICAL_POS_SPOT_CHECK_2026-12-12.md](PLAY_WORK_LEXICAL_POS_SPOT_CHECK_2026-12-12.md).
- Confirmed *playfully* = playful + -ly and *playfulness* = playful + -ness. Preserved two Wiktionary analyses for *playability* (play + -ability or playable + -ity).
- Confirmed *workability* = work + -ability, *workableness* = workable + -ness, and *workably* = workable + -ly. Also confirmed *workwoman* = work + -woman, *workless* = work + -less, and *worklessness* = workless + -ness.
- Added source rows to the primary named-family evidence ledger. All human decisions remain pending; no graph edges, seed memberships, or production data changed.


## 2026-12-12: Added complex -ability bracketing guidance

- Updated the directed family schema to support complex suffixation and alternative bracketing for -ability formations.
- Source examples include *learnability* = learn + -ability, *workability* = work + -ability, *playability* = play + -ability or playable + -ity, and competing analyses for *usability*. *Unworkability* is un- + workability.
- This prevents automatic splitting of every -ability form into -able + -ity. Schema recommendation only; no code or production data changed.


## 2026-12-12: Use-family lexical and POS spot-check

- Added [USE_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md](USE_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md).
- Preserved the two competing analyses of *usability* (usable + -ity or use + -ability); confirmed *unusable* = un- + usable, *unusability* = un- + usability, *reusable* = reuse + -able, and *reusably* = reusable + -ly.
- Confirmed *reuse* has noun and verb uses, and kept the POS records separate. Confirmed the noun and verb histories of *disuse* differ: the noun is dis- + use, while the verb entered from or on analogy with Old French *desuser*.
- Added further source rows to the primary named-family evidence ledger. All human decisions remain pending; no graph edges, seed memberships, or production data changed.


## 2026-12-12: Evidence ledger count refresh

- Recounted structured source records after the additional immediate-base and POS checks: 31 named-family notes now contain 312 source records; 24 curated-only notes contain 98 source records.
- Combined total: 55 pending family notes and 410 source records. All human decisions remain pending.


## 2026-12-12: Govern / organize lexical and POS spot-check

- Added [GOVERN_ORGANIZE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md](GOVERN_ORGANIZE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md).
- Confirmed *governable* = govern + -able, *governability* = governable + -ity, *ungovernable* = un- + governable, and *governmental* = government + -al. Kept *ungovernability*, *ungovernableness*, *ungovernably*, and *governmentally* as candidates because this pass found them listed as derived terms but did not retrieve direct entry-level formation lines.
- Preserved *governmentality* as a specialist French-borrowed term, equivalent to governmental + -ity, with its domain/sense kept explicit.
- Confirmed *organizational* = organization + -al, *organizationally* = organizational + -ly, and *reorganizational* = reorganization + -al. Kept both the French-borrowing and native-formation histories of *reorganization*.
- Added source records to the primary named-family evidence ledger. All human decisions remain pending; no graph edges, seed memberships, or production data changed.


## 2026-12-12: Learn-family lexical and POS spot-check

- Added [LEARN_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md](LEARN_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md).
- Confirmed *learnability* = learn + -ability and *learnable* = learn + -able; the latter also has a noun use. Confirmed *learnedness* = learned + -ness.
- Preserved *learned* as a lexicalized adjective from the former transitive sense of learn (“teach”), separately from the current past-tense/past-participle verb form.
- Audited the distinct histories and POS/sense layers of *unlearned*: older “ignorant/not taught” adjective, later “not acquired by learning” participial adjective, and past-tense/past-participle verb form of *unlearn*.
- Added source rows to the primary named-family evidence ledger. All human decisions remain pending; no graph edges, seed memberships, or production data changed.


## 2026-12-12: Resolved decisional immediate base

- Wiktionary explicitly analyzes *decisional* as decision + -al. Its immediate base is the noun *decision*, not the verb *decide*.
- Updated the decide-family case study and primary evidence ledger; all human decisions remain pending.


## 2026-12-12: Verified carer as a regional agent noun

- Wiktionary explicitly analyzes *carer* as care + -er and records its noun sense as someone who regularly looks after another person, chiefly in UK, Ireland, and Commonwealth usage.
- Corrected the care-family follow-up note and added the direct source record to the primary evidence ledger.
- All human decisions remain pending; no active vocabulary or graph data changed.


## 2026-12-12: Verified unhelpfulness immediate base

- Wiktionary explicitly analyzes *unhelpfulness* as unhelpful + -ness, so its immediate base is the adjective *unhelpful*, not directly *help*.
- Added the source record to the help-family evidence ledger. All decisions remain pending.


## 2026-12-12: Resolved produce/connect immediate-base corrections

- Wiktionary confirms *reproduction* = re- + production (noun), not reproduce + -tion; *reproducible* = reproduce + -ible.
- *Reconnection* = re- + connection (noun), not reconnect + -ion; *connectable* = connect + -able; *unconnected* = un- + connected.
- Updated the combined produce/connect case study and primary evidence ledger. These corrections preserve immediate bases and distinguish participial forms from direct verb derivatives.
- All human decisions remain pending; no graph or vocabulary data changed.


## 2026-12-12: Evidence ledger count refresh after follow-up source checks

- Named-family evidence ledger now contains 331 source records across 31 pending notes.
- Curated-only evidence ledger remains at 98 source records across 24 pending notes.
- Combined total: 429 source records across 55 family-specific notes. No human decision was changed.


## 2026-12-12: Communicate tele- forms and adverb lexical/POS follow-up

- Added [COMMUNICATE_TELECOMMUNICATE_LEXICAL_POS_FOLLOWUP_2026-12-12.md](COMMUNICATE_TELECOMMUNICATE_LEXICAL_POS_FOLLOWUP_2026-12-12.md).
- Confirmed *communicatively* = communicative + -ly and verified adverb POS with Cambridge.
- Confirmed dictionary evidence for *telecommunicate* (verb) and *telecommunicator* (noun), while preserving the disagreement between a back-formation analysis from *telecommunications* and a transparent tele- + communicate analysis.
- Kept the French borrowing history of *telecommunication* separate from the verb. No graph edges, vocabulary rows, metadata, or human decisions were approved.

## 2026-12-12: Develop/manage adverb lexical/POS follow-up

- Added [DEVELOP_MANAGE_ADVERB_LEXICAL_POS_FOLLOWUP_2026-12-12.md](DEVELOP_MANAGE_ADVERB_LEXICAL_POS_FOLLOWUP_2026-12-12.md).
- Confirmed *developmentally* = developmental + -ly and *managerially* = managerial + -ly; both have dictionary-confirmed adverb POS.
- Preserved the immediate-base chains. In particular, *managerially* attaches to *managerial*, not directly to *manage* or *manager*.
- No graph edges, vocabulary rows, metadata, or human decisions were approved.

## 2026-12-12: Research-document workflow trigger coverage

- Expanded the research-branch workflow path filter to include `docs/**`, so future lexical/POS audit notes trigger the validation workflow instead of being committed without a corresponding run.
- This changes only the research workflow configuration; production files and `main` remain untouched.


## 2026-12-12: Use-family derivational branch POS follow-up

- Added [USE_FAMILY_DERIVATIONAL_BRANCH_POS_FOLLOWUP_2026-12-12.md](USE_FAMILY_DERIVATIONAL_BRANCH_POS_FOLLOWUP_2026-12-12.md).
- Separated adjective-based `-ly` and `-ness` branches for *useful* and *useless*; kept *useful* and *useless* as parallel formations rather than treating one as derived from the other.
- Preserved the mixed borrowing/re-formation history of *usable*, and the source-supported `re- + usable → reusable` path.
- Kept noun/verb distinctions and historical qualifications for *reuse*, *disuse*, and *misuse*.
- Research-only; no vocabulary, metadata, family membership, graph edge, human decision, or production data changed.


## 2026-12-12: Necessary-family missing derivatives POS follow-up

- Added [NECESSARY_FAMILY_MISSING_DERIVATIVES_POS_FOLLOWUP_2026-12-12.md](NECESSARY_FAMILY_MISSING_DERIVATIVES_POS_FOLLOWUP_2026-12-12.md).
- Verified *necessitate* as a historically borrowed verb, not a simple modern English *necessary + -ate* formation.
- Verified *necessitous* adjective and *necessitously* adverb, preserving the immediate-base chain *necessity → necessitous → necessitously* and French historical qualification.
- Recorded *unnecessariness* as a rare noun candidate from *unnecessary + -ness*.
- No vocabulary, POS metadata, family membership, graph edge, human decision, or production data changed.


## 2026-12-12: Beauty-family missing derivatives POS follow-up

- Added [BEAUTY_FAMILY_MISSING_DERIVATIVES_POS_FOLLOWUP_2026-12-12.md](BEAUTY_FAMILY_MISSING_DERIVATIVES_POS_FOLLOWUP_2026-12-12.md).
- Verified *beautify* as a verb from *beauty + -fy*, *beauteous* as a literary adjective from *beauty + -ous*, and *beautician* as a professional noun with a *technician*-modeled ending.
- Preserved competing source analyses for *beautification* rather than forcing a single immediate-base edge.
- No vocabulary, POS metadata, family membership, graph edge, human decision, or production data changed.


## 2026-12-12: Create-family recreate/procreate sense and direction follow-up

- Added [CREATE_RECREATE_PROCREATE_SENSE_DIRECTION_FOLLOWUP_2026-12-12.md](CREATE_RECREATE_PROCREATE_SENSE_DIRECTION_FOLLOWUP_2026-12-12.md).
- Separated the refresh/restore and create-anew senses of *recreate*, including the historical possibility of reanalysis, and distinguished the leisure/refreshment noun *recreation* from *re-creation* meaning a new creation.
- Confirmed *recreational* is based on the leisure/refreshment noun *recreation*, with *recreationally* as a related adverb candidate.
- Preserved the unresolved *procreate* pathway (possible back-formation from *procreation* or Latin-derived form); retained the supported *procreate → procreative* candidate.
- Research-only. No vocabulary, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.


## 2026-12-12: Depend-family lexical/POS and immediate-base audit

- Added [DEPEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md](DEPEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md).
- Reconciled all seven curated forms against the exact lexical coverage snapshot: all seven are active Boku entries with POS metadata.
- Preserved *depend*'s French/Latin borrowing history; *dependable = depend + -able*; *independent = in- + dependent*; *independence = independent + -ence*; and *independently = independent + -ly*.
- Kept *dependence* as a French/Medieval Latin borrowing, distinguished it from *dependency*, and documented dependent/dependant spelling and POS distinctions.
- Recorded *dependability*'s complex source segmentation and *dependably* as a separate adverb formation. All decisions remain pending; no vocabulary, metadata, family membership, graph edge, approval, or production data changed.


## 2026-12-12: Happy, run, and read lexical/POS coverage audit

- Added [HAPPY_RUN_READ_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md](HAPPY_RUN_READ_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md).
- Reconciled 24 named expected lemmas against active Boku vocabulary: 10 present with POS metadata, 14 absent (happy 2, run 5, read 7).
- Expanded external evidence with Oxford and Cambridge POS/word-family corroboration and Etymonline formation/history records.
- Preserved layered immediate bases, polysemy, lexicalized nouns, irregular inflection, and the two competing analyses for *unhappily*.
- No missing vocabulary entries imported; all human decisions remain pending; no graph edges or production data changed.


## 2026-12-12: Organize-family lexical/POS coverage audit

- Added [ORGANIZE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md](ORGANIZE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md).
- Reconciled all 10 expected forms: 5 active with POS metadata, 5 missing.
- Added Oxford POS/word-family corroboration for organize, organizer, organizational, organizationally, disorganization, reorganize, and organized.
- Preserved borrowing history for organization/disorganization/reorganization; separated organized adjective from verb inflection; documented organizationally's adjective base and competing reorganization pathways.
- No missing entries imported, no family edges approved, and no production data changed.


## 2026-12-12: Connect-family lexical/POS coverage audit

- Added [CONNECT_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md](CONNECT_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md).
- Reconciled 11 expected forms: 4 active in Boku with POS metadata, 7 absent.
- Added Oxford POS evidence for connector, disconnect, disconnection, reconnect, and connection, plus Longman word-family corroboration.
- Preserved historical borrowing for connection, connective → connectivity layering, re- + connection for reconnection, and un- + connected for unconnected.
- Kept disconnect/disconnection direction unresolved; no absent entries imported and no graph edges approved.


## 2026-12-12: Educate-family lexical/POS coverage audit

- Added [EDUCATE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md](EDUCATE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md).
- Reconciled 13 expected forms: 4 active with POS metadata, 9 missing.
- Added Oxford POS/definition corroboration for educate, education, educational, educationally, educative, and re-educate; expanded historical source records.
- Preserved Latin/French borrowing history for education, educator, educable, and educative; documented layered -al/-ly/-ity branches and participial uneducated.
- Kept miseducation and reeducation as noun-based prefixal branches; no missing words imported and no edges approved.


## 2026-12-12: Produce-family lexical/POS coverage audit

- Added [PRODUCE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md](PRODUCE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md).
- Reconciled all nine expected forms: eight active with POS metadata, one missing (*reproducible*).
- Added Oxford POS/definition evidence for reproducible, reproduce, reproduction, and productive; expanded Longman and Etymonline corroboration.
- Preserved Latin/French borrowing history for product, production, and productive; documented productivity's productive + -ity path.
- Kept reproduction's noun-based re- + production path distinct from its alternative historical noun-of-action account; distinguished reproducible/reproduceable/reproductible. No missing word imported or edge approved.


## 2026-12-12: Possible-family Oxford/Cambridge POS and sense corroboration

- Added [POSSIBLE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_CORROBORATION_2026-12-12.md](POSSIBLE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_CORROBORATION_2026-12-12.md).
- Added Oxford and Cambridge POS corroboration for *possible*, *possibly*, *possibility*, *impossible*, *the impossible*, and *impossibility* to the external evidence ledger.
- Distinguished the abstract noun *impossibility* from substantivized *the impossible*; preserved the historical French/Latin pathways and did not infer graph direction from word-family lists.
- Exact Boku snapshot confirms four core forms active with POS metadata and four other seed forms absent. No vocabulary, metadata, family membership, graph edge, approval, or production data changed.


## 2026-12-12: Nation-family Oxford POS and layered-derivation follow-up

- Added [NATION_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md](NATION_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md).
- Added Oxford POS evidence for nationalistic, internationalist (noun/adjective), internationalism, internationalize, internationalization, multinational (adjective/noun), denationalize, and denationalization.
- Preserved layered intermediate bases, denationalize's French borrowing history, multi-POS senses, and British -isation spelling variants.
- Reconfirmed five active seed forms with POS metadata and thirteen absent forms. Research-only; no vocabulary, metadata, membership, graph edge, or approval changed.


## 2026-12-12: Use-family Oxford POS and layered-derivation follow-up

- Added [USE_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md](USE_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for useful/usefully/usefulness, useless/uselessly/uselessness, usable/unusable, and usability.
- Preserved layered adjective bases, usable's borrowing/reanalysis, unusable's intermediate base, and competing usability segmentations.
- Reconfirmed five active seed forms with POS metadata and twelve absent forms. No vocabulary, metadata, membership, graph edge, or approval changed.


## 2026-12-12: Create-family Oxford POS and creative-branch follow-up

- Added [CREATE_FAMILY_OXFORD_POS_AND_CREATIVE_BRANCH_FOLLOWUP_2026-12-12.md](CREATE_FAMILY_OXFORD_POS_AND_CREATIVE_BRANCH_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS evidence for creative, creatively, creativity, creation, and uncreative.
- Preserved creative-based layered branches, historical borrowing for creation/creator, and recreate/recreation sense distinctions.
- Reconfirmed six active seed forms with POS metadata and nine absent forms. No vocabulary, metadata, membership, graph edge, or approval changed.


## 2026-12-12: Help-family Oxford POS and layered-derivation follow-up

- Added [HELP_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md](HELP_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md).
- Added Oxford POS corroboration for helpfully, helpfulness, helplessly, unhelpfully, and helpless, plus dictionary evidence for related forms.
- Preserved helpful/helpless sense distinctions and adjective-based adverb/noun layering.
- Reconfirmed three active seed forms with POS metadata and eight absent forms. No vocabulary, metadata, membership, graph edge, or approval changed.


## 2026-12-12: Entrepreneur-family lexical/POS audit

- Added [ENTREPRENEUR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md](ENTREPRENEUR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md).
- Reconciled all five curated forms: entrepreneur (noun), entrepreneurial (adjective), entrepreneurship (noun), entrepreneurially (adverb), and entrepreneurialism (noun). All five are active in Boku and have matching POS metadata.
- Added Oxford/Cambridge POS corroboration and source-backed immediate-base evidence for the `-ial`, `-ship`, `-ly`, and `-ism` branches.
- Preserved entrepreneur's French borrowing history and distinguished entrepreneurship from entrepreneurialism; the adverb and `-ism` noun attach to entrepreneurial, not directly to entrepreneur.
- All proposed relations remain pending human review. No vocabulary, metadata, family membership, approved graph edge, or production data changed.


## 2026-12-12: Hope, kind, and rely Oxford/Cambridge follow-ups

- Added `HOPE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md`, `KIND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HOMOGRAPH_FOLLOWUP_2026-12-12.md`, and `RELY_FAMILY_OXFORD_CAMBRIDGE_POS_AND_WORD_FAMILY_FOLLOWUP_2026-12-12.md`.
- Added Oxford/Cambridge POS corroboration for hopeful's adjective and later noun uses; kindly's adjective/adverb distinction; and the rely-family verb, adjective, adverb, and noun forms.
- Preserved the noun/adjective homograph distinction in kind, the distinct Old English histories of kindly's POS uses, and the adjective-based branches for kindness/unkindness.
- Preserved the layered rely → reliable → reliably/reliability and reliable → unreliable → unreliability paths. Oxford's additional reliance and reliant forms are recorded as review-only expansion candidates.
- Reconfirmed exact Boku coverage: hope 3/5 active, kind 3/4 active, and rely 1/6 active; rely has a metadata-only verb record but no active vocabulary row. No words, POS metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Wonder-family Oxford/Cambridge POS follow-up

- Added [WONDER_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IMMEDIATE_BASE_FOLLOWUP_2026-12-12.md](WONDER_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IMMEDIATE_BASE_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for wonder (noun/verb), wonderful (adjective), wonderfully (adverb), and wonderment (noun).
- Preserved the distinct immediate bases: noun wonder → wonderful → wonderfully; verb wonder → wonderment.
- Reconfirmed Boku coverage: wonder is active with noun/verb/adjective metadata; wonderful is metadata-only and not active; wonderfully and wonderment are absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Believe-family Oxford/Cambridge POS follow-up

- Added [BELIEVE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_DERIVATION_FOLLOWUP_2026-12-12.md](BELIEVE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_DERIVATION_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for believe (verb), belief (noun), believable (adjective), believably (adverb), and unbelievable (adjective).
- Preserved the historical relationship and spelling influence between believe and belief; kept the English adjective/adverb/negative branch layered through believable.
- Oxford's additional believer/disbelieve/unbeliever/disbelievingly forms are recorded as review-only candidates. Reconfirmed two of five curated forms active; no vocabulary, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Value-family Oxford/Cambridge POS follow-up

- Added [VALUE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_PATH_FOLLOWUP_2026-12-12.md](VALUE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_PATH_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for value (noun/verb), valuable (adjective), valuation/evaluation (nouns), evaluate/devalue/undervalue (verbs), evaluator (noun), invaluable and valueless (adjectives).
- Preserved French borrowing histories for valuation/evaluation, the possible back-formation direction of devalue from devaluation, and the distinct sense histories of invaluable versus valueless.
- Reconfirmed six of thirteen named-family forms active with POS metadata; seven remain absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Friend-family Oxford/Cambridge POS and compound-boundary follow-up

- Added [FRIEND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_COMPOUND_BOUNDARY_FOLLOWUP_2026-12-12.md](FRIEND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_COMPOUND_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for friend (noun), friendly (adjective plus separate sports-match noun use), friendliness (noun), and unfriendly (adjective).
- Recorded Cambridge's productive compound-forming suffix `-friendly` as distinct from the lexical adjective `friendly` formed from friend + -ly.
- Reconfirmed three of five curated forms active; friendliness and unfriendly remain absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Care-family Oxford/Cambridge POS follow-up

- Added [CARE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md](CARE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for care (noun/verb), careful/careless (adjectives), carefully/carelessly (adverbs), and carelessness (noun).
- Preserved separate positive and negative branches and the noun base selected for the suffixal adjective forms. Recorded the additional literary relaxed sense of carelessly.
- Reconfirmed four of six named-family forms active; carelessly and carelessness remain absent. The related form caring is active with adjective/noun/verb metadata but remains outside the six-form seed; carer is absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Science-family Oxford/Cambridge POS follow-up

- Added [SCIENCE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_FORMATION_FOLLOWUP_2026-12-12.md](SCIENCE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_FORMATION_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for science (noun), scientist (noun), scientific (adjective), and scientifically (adverb).
- Preserved the historical borrowing/coinage paths: scientist from Latin scientia by analogy with artist; scientific through French/Medieval Latin; scientifically from scientific + -ly.
- Reconfirmed three of four curated forms active; scientifically remains absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Know-family Oxford/Cambridge POS follow-up

- Added [KNOW_FAMILY_OXFORD_CAMBRIDGE_POS_AND_PARTICIPLE_BOUNDARY_FOLLOWUP_2026-12-12.md](KNOW_FAMILY_OXFORD_CAMBRIDGE_POS_AND_PARTICIPLE_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for know, known, knowledge, knowledgeable, unknowing, and unknowingly.
- Preserved known as participle plus lexicalized adjective, knowledge's opaque Old English second element, and the layered unknowing/unknowingly branch.
- Reconfirmed two of five curated spellings active, but known is inflectional/participial; knowledge and knowledgeable remain metadata-only and unknowingly is absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Perform-family Oxford/Cambridge POS follow-up

- Added [PERFORM_FAMILY_OXFORD_CAMBRIDGE_POS_AND_INFLECTION_BOUNDARY_FOLLOWUP_2026-12-12.md](PERFORM_FAMILY_OXFORD_CAMBRIDGE_POS_AND_INFLECTION_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for perform (verb), performance and performer (nouns), and performing (present participle/gerund).
- Reinforced the distinction between the derived noun performance, agent noun performer, and participial/gerund form performing.
- Reconfirmed two of four curated forms active; performer and performing remain absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Inform-family Oxford/Cambridge POS follow-up

- Added [INFORM_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_BRANCH_FOLLOWUP_2026-12-12.md](INFORM_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_BRANCH_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for inform (verb), information/misinformation (nouns), informative/informed/uninformed (adjectives), misinform (verb), and informing (present participle).
- Preserved the French/Latin borrowing history of information and informative; kept misinformation attached to information and uninformed attached to informed.
- Reconfirmed three of six curated forms active; informative, uninformed, and misinformation remain absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Responsible-family Oxford/Cambridge POS follow-up

- Added [RESPONSIBLE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md](RESPONSIBLE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for responsible/irresponsible (adjectives), responsibility/irresponsibility (nouns), and responsibly/irresponsibly (adverbs).
- Preserved the assimilated ir- prefix and layered adverb/noun bases; kept responsible's French/Latin borrowing distinct from a modern English re- + sponsible parse.
- Reconfirmed three of five curated forms active; responsibly and irresponsibly remain absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Predict-family Oxford/Cambridge POS follow-up

- Added [PREDICT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_ADVERB_FOLLOWUP_2026-12-12.md](PREDICT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_ADVERB_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for predict (verb), prediction (noun), predictable/unpredictable (adjectives), and predictably/unpredictably (adverbs).
- Preserved the earlier French/Medieval Latin borrowing of prediction and the back-formation alternative for predict; retained adjective-based adverb chains.
- Reconfirmed four of six curated forms active; predictably and unpredictably remain absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Act-family Oxford/Cambridge POS and sense-coverage follow-up

- Added [ACT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_COVERAGE_FOLLOWUP_2026-12-12.md](ACT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_COVERAGE_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for act, action, active, actively, activity, actor, activate, and activation.
- Preserved the historical borrowing distinctions and used Oxford's word-family grouping as corroboration only, not as directed-edge approval.
- Flagged the active Boku action gloss as potentially too narrow because Oxford also gives the broad process-of-doing sense. No gloss, vocabulary, metadata, membership, or graph edge changed.


## 2026-12-12: Vary-family Oxford/Cambridge POS and sense-boundary follow-up

- Added [VARY_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md](VARY_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford POS corroboration for varied, variable, variability, variation, variety, various, variably, and variously; Cambridge confirms vary and variation.
- Preserved the distinction between various (several different, usually before plural nouns) and varied (many types/changes), and the Latin varius + -ous history of various.
- Reconfirmed six of seven curated forms active; various remains absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Succeed-family Oxford/Cambridge POS and semantic-boundary follow-up

- Added [SUCCEED_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SEMANTIC_BOUNDARY_FOLLOWUP_2026-12-12.md](SUCCEED_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SEMANTIC_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for succeed (verb), success (noun), successful/unsuccessful (adjectives), and successfully/unsuccessfully (adverbs).
- Preserved the earlier success noun borrowing versus later succeed verb history and separated the achievement branch from succession/successive/successor.
- Reconfirmed six of seven curated forms active, including successor as a noun in the separate succession/sequence branch; unsuccessfully remains the only missing curated form. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Train-family Oxford/Cambridge POS follow-up

- Added [TRAIN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md](TRAIN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for train (verb and separate noun senses), trainer and trainee (nouns), training (uncountable noun), and trained (participle/adjective).
- Preserved agent versus recipient noun distinctions, training as a verbal noun, and trainer's separate British sports-shoe sense.
- Reconfirmed four of five curated forms active; trainee remains absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Explain-family Oxford/Cambridge POS follow-up

- Added [EXPLAIN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_INFLECTION_BOUNDARY_FOLLOWUP_2026-12-12.md](EXPLAIN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_INFLECTION_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for explain (verb), explanation (noun), explanatory (adjective), and explained (past simple/participle).
- Preserved the Latin/French histories of explanation and explanatory; kept explained as inflectional rather than derivational.
- Reconfirmed three of four curated spellings active; explained is absent but is not a derivational import candidate. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Appear-family Oxford/Cambridge POS and sense-boundary follow-up

- Added [APPEAR_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md](APPEAR_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md).
- Added Cambridge POS and sense corroboration for appear/disappear (verbs), appearance/disappearance (nouns), and the related reappear/reappearance forms.
- Preserved the multiple senses of appear and appearance; kept reappear/reappearance as review-only expansion candidates outside the four-form curated set.
- Reconfirmed all four curated forms active with matching POS metadata. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Accept/apply and employ Oxford/Cambridge POS follow-ups

- Added [ACCEPT_APPLY_AND_EMPLOY_OXFORD_CAMBRIDGE_POS_FOLLOWUP_2026-12-12.md](ACCEPT_APPLY_AND_EMPLOY_OXFORD_CAMBRIDGE_POS_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for accept/acceptance/acceptable/unacceptable/unacceptably and apply/application/applicant/applicable/inapplicable, plus the employ agent/recipient branches.
- Preserved applicant as application + -ant, applicable's Old French/Medieval Latin origin, the acceptability/unacceptably layers, and employer versus employee roles.
- Reconfirmed four of five accept forms and four of five apply forms active; unacceptably and inapplicable remain absent. Employ has six of fifteen active forms, but the core verb employ itself is absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Comfort-family Oxford/Cambridge POS follow-up

- Added [COMFORT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_ADVERB_FOLLOWUP_2026-12-12.md](COMFORT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_ADVERB_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for comfort (noun/verb), comfortable/uncomfortable (adjectives), and comfortably/uncomfortably (adverbs).
- Preserved comfortable's Anglo-French/Old French borrowing history and the layered uncomfortable → uncomfortably path.
- Reconfirmed four of five curated forms active; uncomfortably remains absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Depend-family Oxford/Cambridge POS and regional-spelling follow-up

- Added [DEPEND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_REGIONAL_SPELLING_FOLLOWUP_2026-12-12.md](DEPEND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_REGIONAL_SPELLING_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for depend, dependence, dependent, independent, independence, independently, and dependable.
- Preserved the British noun spelling dependant versus North American dependent and the distinction between dependence and dependency.
- Reconfirmed all seven curated forms active with matching POS metadata; dependant, dependency, and dependability remain review-only related forms outside the curated set. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Separate-family Oxford POS and borrowing-path follow-up

- Added [SEPARATE_FAMILY_OXFORD_POS_AND_BORROWING_PATH_FOLLOWUP_2026-12-12.md](SEPARATE_FAMILY_OXFORD_POS_AND_BORROWING_PATH_FOLLOWUP_2026-12-12.md).
- Added Oxford POS corroboration for separate (noun/verb/adjective), separated, separately, separation, separable, inseparable, separability, inseparability, inseparably, and separateness.
- Preserved separation's Old French/Latin borrowing path, separable's Latin formation, and the layered separable/inseparable abstract nouns.
- Reconfirmed all ten forms active with POS metadata; no graph edges approved and no vocabulary changed.


## 2026-12-12: Read-family Oxford/Cambridge POS and irregular-inflection follow-up

- Added [READ_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IRREGULAR_INFLECTION_FOLLOWUP_2026-12-12.md](READ_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IRREGULAR_INFLECTION_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for read (verb and informal noun), reader (noun), reading (gerund/noun), readable/unreadable (adjectives), readability (noun), readably (adverb), unread, reread, and misread.
- Preserved the read /riːd/ versus /rɛd/ homographic inflection, and the separate POS/sense branches for reading and unread.
- Reconfirmed three of ten direct family forms active; seven remain absent. Ready remains a false-positive control. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Write-family Oxford/Cambridge POS and spelling-variant follow-up

- Added [WRITE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SPELLING_VARIANT_FOLLOWUP_2026-12-12.md](WRITE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SPELLING_VARIANT_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for write, writer, writing, written, rewrite, writable, overwrite, and rewritable.
- Preserved written as inflectional participle/adjective, rewrite's verb/noun senses, and Cambridge's writable/writeable spelling variant.
- Reconfirmed four of five curated forms active; rewrite remains absent. Handwriting is an additional active compound outside the core set. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: Run-family Oxford/Cambridge POS and irregular-paradigm follow-up

- Added [RUN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IRREGULAR_PARADIGM_FOLLOWUP_2026-12-12.md](RUN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IRREGULAR_PARADIGM_FOLLOWUP_2026-12-12.md).
- Added Oxford/Cambridge POS corroboration for run (verb/noun), runner (noun), running (noun/adjective/verb/adverb), rerun (verb/noun), overrun (verb/noun), and outrun (verb); Etymonline confirms runny as an adjective.
- Preserved irregular paradigms, runner's distinct senses, runway as a compound, and the historical complexity of run.
- Reconfirmed four active entries including runway; the core run/runner/running forms are active, and the remaining candidate inventory is absent. No words, metadata, memberships, edges, approvals, or production data changed.


## 2026-12-12: named-family graph-gap and participle-boundary follow-up

- Added [NAMED_FAMILY_GRAPH_GAPS_AND_PARTICIPLE_BOUNDARIES_2026-12-12.md](NAMED_FAMILY_GRAPH_GAPS_AND_PARTICIPLE_BOUNDARIES_2026-12-12.md) using run #1291's completed named-family graph audit and independent Oxford/Cambridge lexical checks.
- Reconciled the four graph-absent expected forms: `disorganized`, `underdeveloped`, `redeveloped`, and `mismanaged`. All four are absent from active Boku vocabulary and POS metadata; two are dictionary-attested adjectives, while two are verb inflections/participles and should not be forced into the derivational lemma graph.
- Recorded that `necessary`, `form`, and `develop` span multiple exploratory clusters. Their clusters remain separate pending sense-aware review.
- No vocabulary, POS metadata, family memberships, graph edges, approvals, or `main` changes.
