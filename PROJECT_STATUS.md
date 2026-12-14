# Boku Project Checkpoint

Checkpoint date: 2026-12-09
Repository: https://github.com/Bukoooooo/Boku
Default branch: `main`
Checkpoint baseline commit: `3dd3d341b04ccee9c49d6d66a1f2ffdd42518c5c`
Recovery branch: `backup/pre-expansion-2026-12-09`

## Latest verified research checkpoint: workflow #1083 (2026-12-11)

- Latest successful research workflow: [#1083](https://github.com/Bukoooooo/Boku/actions/runs/48756297163), run ID `48756297163`, source commit `299043b7b8cb9b09808a3a47daf2075166b174d2`, artifact `16509815774`.
- Full artifact downloaded and inspected. All workflow steps completed successfully, including the named-family, anchor edge-cut, alternate-path, POS, and boundary interpretation audits.
- Current boundary proposal population is **195**, superseding the previous 188-proposal #887 snapshot. OEWN exact-POS profile: 30 both endpoints attested, 117 one endpoint, 48 neither. 19 contain placeholder endpoints. Exact directed OEWN derivation-pair matches: 0.
- Interpretation sidecar: 188/195 proposals have linked individual research notes; 7 are newly surfaced/unmatched and need dedicated notes. All 195 remain E0, pending; approvals 0, rejections 0, production edges 0.
- New seven-case queue and preliminary source leads: [post-run #1083 audit](docs/POST_RUN_1083_AUDIT_AND_NEW_BOUNDARY_PROPOSALS.md).
- Graph audit: 6,936 exploratory clusters, 153 components split, 209 quarantined prefix edges. POS review flags 13,370 nodes and 56,134 edges; these are review queues, not error counts.
- Named-family audit: 31 families, 332 expected lemmas, 328 found, 4 absent (`disorganized`, `underdeveloped`, `redeveloped`, `mismanaged`); 3 families span multiple exploratory clusters.
- Follow-up classification: `disorganized` exists in an unanchored `disorganize` component; `underdeveloped` is based on the participle `developed`; `redeveloped` and `mismanaged` are inflectional forms, not missing derivational edges. The `necessary` and `form` cluster splits reflect distinct historical borrowing paths; the `develop` split reflects an omitted inflectional bridge. See [named-family gap and cluster-boundary audit](docs/NAMED_FAMILY_GAPS_AND_CLUSTER_BOUNDARY_AUDIT.md).
- Curated seed audit: 214 existing family-list assertions are exported as `curated_seed` edges with unknown POS (not derivations); 119 anchor-cut cases involve 32 unique such edges. Keep these as separate membership candidates, not directed derivational proof. See [curated family seed edge and POS audit](docs/CURATED_FAMILY_SEED_EDGE_AND_POS_AUDIT.md).
- Anchor connectivity: 715 pairs examined, 214 disconnected, 465 have cuts of at most three edges; 119 cut cases include placeholder endpoints. Quarantined alternate paths: 6 of 14 reviewed edges have alternate paths. None of these structural diagnostics authorizes an edge.
- Approved learner-facing output remains empty: 0 approved families and 0 accepted edges. No production vocabulary, metadata, app runtime, curated family data, or `main` changes were made. Do not merge automatically.

## Historical research checkpoint: workflow #887 (2026-12-11)

Research branch: `research/word-family-expansion-2026-12-09`  
Latest recorded research-log entry: run #887 boundary-tier reconciliation and independent evidence coverage.  
Latest verified input: workflow #887, run ID `48585987610`, artifact `16426052095`, source commit `5f0fd7c16b2cdd0e494b9a66257637a02088a2ad`.

### Current boundary-review partition

| Tier | Proposals | Individual evidence-note status |
|---|---:|---|
| P1 | 30 | 30 / 30 independently spot-checked |
| P2 | 115 | 115 / 115 independently spot-checked |
| P3 | 14 | 14 / 14 independently spot-checked |
| P4 | 29 | 29 / 29 have current-tier diagnostic/source-resolution records |
| **Total** | **188** | **159 independent etymology notes; 29 P4 source-resolution records** |

P4 breakdown:
- 16 current P4 concatenated-source anomalies, each with an individual candidate-base case study; all 19 raw rows across P2/P4 retain POS `U/U`.
- 11 generic-prefix source placeholders, each with an individual target-structure case study.
- 2 `twain` source/POS cases with individual historical/POS notes.

### Source-row audit

- 150 exact six-field MorphyNet row matches.
- 4 normalized source-row matches.
- 18 POS-enrichment review cases.
- 16 generic-placeholder source rows. Their exact raw source token is `prefix` with POS `N`, not a lexical base.
- 19 concatenated-source anomaly rows have raw source/target POS `U/U`; 3 are in P2 and 16 remain in P4.
- All 14 P3 raw source rows have been checked against the pinned TSV; proper-name capitalization and POS codes are preserved.
- The two remaining P4 `twain` rows preserve raw POS `J/U`; target POS is unresolved in the source overlay.
- 0 source-row field mismatches.
- 0 unverified proposals.

### Decision and production safety

- All 188 proposals remain pending.
- Approved: 0. Rejected: 0.
- Exact directed OEWN derivation-pair corroborations: 0.
- No human decision ledger, source row, production family edge, learner-facing vocabulary, metadata, app file, or `main` branch was changed by the research work.
- The research branch is intentionally separate from `main`; do not merge or fast-forward automatically. Website implementation remains a separate workstream.

### Current research documents

- [P1 independent etymology spot-check](docs/P1_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md)
- [P2 independent etymology spot-check](docs/P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md)
- [P3 independent etymology spot-check](docs/P3_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md)
- [P3/P4 run #887 reconciliation](docs/P3_P4_RUN_887_RECONCILIATION.md)
- [P4 source-base case studies](docs/P4_SOURCE_BASE_CASE_STUDIES.md)
- [P4 generic-placeholder case studies](docs/P4_GENERIC_PLACEHOLDER_CASE_STUDIES.md)
- [P4 twain endpoint/POS case studies](docs/P4_TWAIN_POS_CASE_STUDIES.md)

### Latest source-annotation follow-up

- The run #887 artifact was reopened and all 188 structured source-row audit records were inspected.
- All 18 `pos_enrichment_review` statuses concern target-POS enrichment in the review overlay. Their raw MorphyNet rows remain `U/U`; the source POS is still unknown.
- The nineteenth concatenated-looking row, `roundaround → around` (row 2790), is also raw `U/U` but is not one of the 18 POS-enrichment statuses because neither POS field was enriched.
- The exact 18 cases, raw source strings, raw POS codes, overlay target POS, and handling rules are documented in [MorphyNet POS-enrichment audit](docs/MORPHYNET_POS_ENRICHMENT_AUDIT.md).
- POS enrichment is a source-annotation reconciliation status, not proof that an edge is linguistically valid. Raw TSV fields and overlay fields must remain separate.

### Latest review-protocol checkpoint

- Added [Cross-tier proposal adjudication framework](docs/CROSS_TIER_PROPOSAL_ADJUDICATION_FRAMEWORK.md).
- The protocol defines relationship interpretation classes, evidence levels E0-E4, a proposal dossier, source-priority guidance, and six sequential review gates.
- It explicitly separates source fidelity, lexical attestation, formation analysis, directed-edge adjudication, family-boundary review, and learner-facing compilation.
- Existing evidence-note coverage remains 188/188 documented (P1 30, P2 115, P3 14, P4 29). This is not approval coverage.
- No decisions were entered: 188 pending, 0 approved, 0 rejected.

### Latest implementation checkpoint: read-only interpretation sidecar

- Added `scripts/build_boundary_proposal_interpretation_sidecar.py` and focused unit tests.
- The sidecar joins proposal, raw MorphyNet source-row audit, and shape-diagnostic records by exact edge ID. It fails closed if IDs are missing, duplicated, or inconsistent.
- It preserves raw source-row snapshots and diagnostic provenance, but deliberately excludes all human-decision and approval fields from its output.
- Automated labels are only candidate review routes. Every proposal remains `E0_UNRESOLVED` until reliable formation evidence is attached; surface alignment, POS cross-checks, and local notes do not independently establish a directed derivational edge.
- Clear placeholder/source-integrity cases are routed as `SOURCE_ANOMALY`; all other proposals remain `UNRESOLVED` as the primary class. Candidate classes are explicitly non-decisional.
- Integrated the generator, syntax check, tests, and artifact output into the research-branch workflow. The latest code/test commit triggered workflow run #1010 (ID `48678814885`), which remains queued. Generated sidecar counts and tests are not yet verified.
- This implementation changes only research tooling and workflow configuration. No learner-facing data, source TSV, human decision ledger, production family edge, app runtime file, or `main` branch was changed.

### Proposal-level evidence-note linkage

- Extended the read-only interpretation sidecar to link the individual P1, P2, P3, and P4 research notes to proposals by the exact recorded source/target pair and POS.
- The linkage uses the raw source-row snapshot where available, including literal placeholder and unknown-POS strings. It does not rewrite malformed source lemmas or replace source POS with overlay values.
- Each linked note records its document and line, a short table-row summary, and URLs already present in that note. URLs are marked as recorded references, not independently verified by the linker.
- The sidecar keeps all proposals at E0 in this pass. A linked research note is not itself an automatic evidence-level upgrade or a human decision.
- Added a unit test for exact pair matching and preservation of unverified-source status.
- Research workflow now passes six note documents to the sidecar. Latest CI verification is pending.

### Next research priority

Build a read-only, deterministic proposal-level classification sidecar from the existing run #887 records and evidence notes. Preserve exact raw source data and keep interpretation hypotheses separate from human decision fields. Add tests proving the sidecar cannot mutate source rows, the human decision ledger, or production approvals. Report class/evidence counts only after every proposal has a grounded classification.
Prepare a decision-ready, evidence-linked review framework for the 188 pending boundary proposals. Separate direct derivation, historical/root connection, clipping, blending, calque, combining-form construction, inflection/POS mismatch, and unresolved source anomalies. Keep every original source row and POS value intact. The framework may recommend review categories and evidence gaps, but must not create approvals, rejections, or production family edges.

---

## Purpose

This file records the known-good project state before the next large vocabulary and word-family expansion. Update it whenever a major phase is completed so work can resume after a conversation or session interruption.

## Current project structure

- `index.html`: main application, interface, and client-side behavior.
- `vocabulary.json`: locally bundled dictionary entries.
- `word-metadata.json`: syllable and part-of-speech metadata.
- `word-families.json`: curated word-family groupings and links.
- `sw.js`: service worker and offline cache configuration.
- `manifest.webmanifest`: installable web-app metadata.
- `README.md`: project overview and vocabulary data-source notes.
- `THIRD_PARTY_NOTICES.md`: third-party data and license notices.

## Dataset snapshot

Counts were calculated from the files on the default branch at the checkpoint baseline.

| Measure | Baseline |
|---|---:|
| Vocabulary entries | 9,614 |
| Unique vocabulary words | 9,614 |
| Word metadata records, excluding the `_sources` key | 10,428 |
| Vocabulary words with metadata | 9,614 |
| Word-family groups | 40 |
| Unique words across all family groups | 254 |
| Family words also present in vocabulary | 188 |
| Family words not currently in vocabulary | 66 |

The family-word mismatch is an important expansion task. A family relationship should not automatically be treated as proof that a form is a valid dictionary headword. Candidate forms need lexical verification before inclusion.

## Offline cache snapshot

- Service-worker cache name: `spelling-trainer-v49`.
- The current cache list includes the main app, vocabulary, metadata, family data, manifest, and icon paths.
- Any change to offline data or app assets must be checked against the service-worker cache list and cache version.

## Recovery procedure

1. Open the recovery branch `backup/pre-expansion-2026-12-09` to return to the exact pre-expansion baseline.
2. Treat the baseline commit above as the reference point for comparisons.
3. Make substantial changes in a separate working branch where practical.
4. Validate JSON syntax, word counts, family links, metadata coverage, and offline loading before merging.
5. Record each completed phase, source, license, and known limitation in the project documentation.

## Working rules for future expansion

- Preserve the existing hand-curated entries and user-edited chunks.
- Keep true pronunciation-based syllables distinct from learner-created visual chunks.
- Keep parts of speech explicit and avoid assigning a form a part of speech without evidence.
- Link only genuine morphological or lexical family members. Do not group words merely because they share a spelling sequence.
- Track the source and license for every imported dataset.
- Do not replace the live app or large data files without a recoverable Git commit.
- After changing offline assets, update and test the service-worker cache version.
- Maintain a dated research log so interrupted work can resume without repeating research.

## Word-family generator v1 checkpoint

- Generator: `scripts/generate_word_families.py`
- Tests: `tests/test_word_family_generator.py`
- Pipeline documentation: `docs/WORD_FAMILY_PIPELINE.md`
- CI workflow: `.github/workflows/word-family-generator.yml`
- Primary source: MorphyNet English derivational TSV, kept separate from inflectional data.
- Outputs: review-only candidate JSON and Markdown audit report uploaded as a GitHub Actions artifact.
- Generator behavior: deduplicates identical relationships while preserving source-row provenance; retains directed edges, POS, morphemes, source evidence, and SHA-256; flags missing lexical verification, POS ambiguity, oversized components, and multiple Boku bases.
- Safety: existing vocabulary, metadata, curated families, `index.html`, and `main` are not modified by the generator.
- Latest full CI run at this checkpoint: successful (tests, syntax check, full MorphyNet candidate generation, and artifact upload).

## Cross-source lexical validator v1 checkpoint

- Validator: `scripts/validate_word_family_candidates.py`
- Tests: `tests/test_validate_word_family_candidates.py`
- External cross-reference inputs: ESDB/SCOWL American English word list and Princeton WordNet 3.0.
- Pinned MorphyNet commit: `378144f64df58c78db5245af19d16a511ccecf3a`.
- Pinned ESDB word-list commit: `fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`.
- WordNet source: official Princeton WordNet 3.0 database archive.
- Latest complete validation CI run: https://github.com/Bukoooooo/Boku/actions/runs/48259744356 (successful).
- Latest artifact: `boku-word-family-research`, run 48259744356, artifact 16261488814.
- Candidate coverage: 131,682 unique words across 5,841 exploratory components and 129,735 relationship records.
- External word-list cross-check: 11,607 candidates appear in both lists, 9,270 in one list, and 101,624 in neither. These two resources have partially overlapping provenance, so two matches are not treated as fully independent confirmation.
- Edge review: 11,824 relationships have no current edge-level warning; 117,911 require review. Flags cover unsupported endpoints, POS ambiguity/conflict, potentially inflectional suffixes, 272 suspicious prefix-shape relationships, and curated seeds. The prefix-shape check is warning-only and is not relationship evidence.
- Important limitation: connected components are not final word families. They can over-merge through compounds and shared affixes. The validator explicitly marks every component as non-importable.
- Safety: all outputs remain review artifacts. No production vocabulary, metadata, family data, app code, or `main` changes.

## Exploratory graph partition audit v1 checkpoint

- Script: `scripts/audit_word_family_graph.py`
- Tests: `tests/test_audit_word_family_graph.py` and `tests/test_validate_word_family_candidates.py`
- CI workflow runs generation, lexical validation, and graph partitioning in sequence.
- Corrected full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48263277305 (successful).
- Latest artifact: `boku-word-family-research`, artifact ID `16264011056`.
- Review found that the original prefix sanity check incorrectly required the base to be the final characters of a derived word. This wrongly quarantined valid-looking forms such as `account -> unaccountable`, where the base remains inside the prefixed-and-suffixed target.
- Corrected the check to ask whether the base appears anywhere in the target. This restored 70 relationships to graph connectivity while keeping all source evidence and review warnings.
- Updated results: 5,841 source components become 6,027 exploratory clusters; 146 source components split; 202 prefix edges remain quarantined as cross-cluster review links. 136 clusters remain larger than 100 words and 1,779 contain multiple Boku base candidates.
- The 202 quarantined links include 16 edges whose source is the generic placeholder `prefix`, plus other forms whose bases are not present as contiguous strings in the target. These may include legitimate spelling changes or allomorphs, so none are deleted or declared false.
- All clusters remain unapproved. The partition is a diagnostic aid, not the final family-tree model.
- Safety: all changes and artifacts remain on the research branch. `main`, app code, vocabulary, metadata, curated family data, and offline assets are untouched.

## Next planned phase

The review-only directed graph exporter is implemented in `scripts/export_directed_word_family_graph.py` and runs in CI. Latest successful full run: https://github.com/Bukoooooo/Boku/actions/runs/48271639625; artifact ID `16266039870`. The export contains 138,385 POS-specific nodes and 129,735 directed relationships across 6,027 exploratory clusters. It reports 3,240 nodes with multiple incoming edges, six cycle edges (three reciprocal loops), 163 unresolved-POS placeholder nodes, and 202 cross-cluster review edges. Surface-form triage for those 202 edges: 16 generic placeholder sources, 35 near-base edit-distance-1 candidates, 43 near-base edit-distance-2 candidates, 96 distant stems, and 12 with no obvious surface alignment. These are prioritization labels only, not proof. The artifact includes `build/word-family-prefix-review.md`, a categorized list of all 202 edges with source rows, POS, cluster IDs, and validation warnings; `build/word-family-multiple-parent-review.md`, listing all 73 nodes with three or more incoming edges and summarizing 3,167 nodes with exactly two; and `build/word-family-cluster-review.md`, listing 1,791 boundary-review clusters. The cluster audit identifies 1,449 clusters with anchor-separating articulation nodes and 423 clusters with multi-parent anchor bridges (653 bridge nodes). The `magnetologic` example is documented in `docs/WORD_FAMILY_BRIDGE_CASE_STUDY.md`. There are 617 additional edge records from a parent already represented across 614 nodes; these may be alternate affix analyses or repeated evidence, not necessarily duplicates. Preliminary cycle findings are documented in `docs/WORD_FAMILY_CYCLE_REVIEW.md`. Next: review the 202 cross-cluster edges and the highest-impact multiple-parent nodes, then define explicit reviewed family-boundary records. The learner-facing family tree should show supported paths rather than treating every connected component as one flat family.


## Generic morphology-placeholder isolation checkpoint

- Updated `scripts/export_directed_word_family_graph.py` so a quarantined MorphyNet prefix edge whose source annotation is the generic placeholder `prefix` receives a unique, non-lexical source endpoint per edge.
- This prevents 16 unrelated cross-cluster records from reconnecting through one shared placeholder node. Each original edge, target, POS annotation, source row, and validation warning remains preserved.
- The lexical word node `prefix#noun` may still exist for genuine lexical relationships such as `prefix -> prefixless`; the 16 generic placeholder records no longer point to it.
- Added regression coverage in `tests/test_export_directed_word_family_graph.py` for two generic placeholder edges, asserting that their source endpoints are isolated and not represented by `prefix#noun`.
- Updated `docs/WORD_FAMILY_PIPELINE.md` with the isolation rule.
- Successful full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48270380876.
- Latest artifact: `boku-word-family-research`, artifact ID `16266357497`.
- Latest graph export: 138,401 nodes, 129,735 directed relationships, 6,027 exploratory clusters, 202 cross-cluster review edges, and 16 isolated generic source placeholders. The additional 16 nodes are intentional unresolved endpoints, not new English words.
- The existing `prefix#noun` lexical node remains because it is also a real English headword used in genuine relationships; only generic placeholder source records are isolated from it.
- Safety: all changes remain on `research/word-family-expansion-2026-12-09`; no production data, app code, offline assets, or `main` changes.

## Preliminary multiple-parent interpretation

- The latest graph reports 3,240 nodes with multiple incoming edge records and 73 nodes with at least three incoming edges.
- Among those 73: 27 have three distinct source nodes, 43 have two distinct source nodes, and 3 have repeated analyses from only one source node.
- The 617 additional edge records from an already represented parent across 614 nodes include both repeated source rows and alternate affix analyses (for example, `-ion/-tion`, `-ery/-ry`, and prefix allomorph spellings). They must not be blindly collapsed or treated as independent parent words.
- Multiple-parent count is a review-priority signal, not a family-quality score. Some cases are legitimate layered derivations; others may be spelling coincidences or POS/sense mismatches. Sense-level evidence is the next needed validation layer.


## WordNet sense-evidence checkpoint

- Extended `scripts/validate_word_family_candidates.py` to parse Princeton WordNet 3.0 `data.noun`, `data.verb`, `data.adj`, and `data.adv` synsets in addition to the index files.
- Candidate lexical evidence now includes up to eight WordNet gloss records per lemma, with POS, synset lemmas, and synset offset. SHA-256 hashes are recorded for all four data files as well as the four index files.
- The latest validation attached 58,380 sense records to 26,867 candidate lemmas. These glosses are review evidence only; they do not prove or disprove a derivational edge.
- Added a focused exporter report, `build/word-family-multiple-parent-sense-review.md`, pairing target glosses with incoming parent paths, POS, affix annotations, source rows, and validation warnings for all 73 nodes with at least three incoming edge records.
- Added tests for WordNet gloss parsing and report generation. CI passed all tests, syntax checks, generation, validation, graph audit, export, and artifact upload.
- Successful run: https://github.com/Bukoooooo/Boku/actions/runs/48271771656.
- Latest artifact: `boku-word-family-research`, artifact ID `16267897211`.
- Added `docs/WORD_FAMILY_SENSE_REVIEW.md` with preliminary human-review notes. Strong sense-mismatch candidates include `earl -> earless` (British peer title versus an adjective meaning lacking external ears) and `ionization -> unionization` (chemical ions versus labor unions). These remain proposed review decisions, not automatic deletions.
- Other reviewed examples show why multiple parents must remain flexible: `unacceptably` and `unemployment` can have layered or alternate paths; `unjustly` may be better represented as a parallel/antonymic formation rather than a direct parent from `justly`.
- Safety: all new code, reports, and notes remain on the research branch. No production vocabulary, metadata, family data, app code, offline assets, or `main` changes.


## Quarantined prefix sense-review checkpoint

- Extended `scripts/export_directed_word_family_graph.py` to produce `build/word-family-prefix-sense-review.md` for every quarantined cross-cluster prefix edge.
- Each edge is paired with available WordNet glosses for both source and target, MorphyNet POS and affix annotations, source row provenance, surface-form triage, and validation warnings.
- Missing WordNet glosses are explicitly treated as missing evidence, not proof that a word or relationship is invalid.
- Every human decision remains pending. This report does not approve, reject, reconnect, or delete any edge.
- Added regression coverage in `tests/test_export_directed_word_family_graph.py` and added the report to the research workflow artifact.
- The work remains confined to `research/word-family-expansion-2026-12-09`; no production data, app code, offline assets, or `main` changes.
- Next: use the report to manually triage the 202 edges, prioritizing the 16 generic placeholder sources and high-confidence semantic mismatches, then record evidence-backed decisions separately from raw source records.

- Added `docs/WORD_FAMILY_PREFIX_SENSE_REVIEW.md` with first-pass human classifications for representative cases, including likely false links, semantic opposites/parallel formations, layered derivation, and a plausible spelling-changing technical relationship.
- The notes explicitly separate semantic relatedness from direct derivational parentage and preserve all source edges for audit.

- Successful full CI run with the new report: https://github.com/Bukoooooo/Boku/actions/runs/48273716474 (all tests, syntax checks, generation, validation, graph audit, export, and artifact upload passed).
- Prefix sense-review artifact: `boku-word-family-research`, artifact ID `16268134720`. The generated `build/word-family-prefix-sense-review.md` contains all 202 edges (3,256 lines, approximately 210 KB), with source glosses on 156 edges and target glosses on 60.


## Combining-form / morpheme-classification checkpoint

- Added a 31-record research-only candidate inventory at `data/research/combining_forms_candidates.json`, sourced from LexiRoot's MIT-licensed morpheme inventory.
- Preserved original source positions, meanings, examples, Git blob SHA, and the required LexiRoot / upstream MIT notices in `data/research/COMBINING_FORM_THIRD_PARTY_NOTICES.md`.
- Added `docs/COMBINING_FORM_RESEARCH.md`, which distinguishes ordinary prefixes, combining forms, bound roots, final forms, and free/clipped bases. The source inventory does not itself explicitly label combining forms, so every proposed class remains unreviewed.
- The directed graph exporter now tags prefix-labelled edges that match a candidate form in a separate `morpheme_classification_candidate` field. It preserves the original MorphyNet prefix type and morpheme string; it does not reclassify or approve edges.
- Initial match: 7,549 prefix edge records across 28 of 31 candidate forms. This is a review queue, not 7,549 accepted word-family relationships.
- Added `build/word-family-combining-form-review.md` to the CI artifact, together with the candidate inventory and third-party notices.
- Successful full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48274114746.
- Latest artifact ID: `16268217882`.
- Next: review candidate classes and the 7,549 matched edges by morpheme, starting with high-frequency forms such as `micro`, `bio`, `photo`, `neuro`, and `auto`. Keep ordinary prefixes distinct from combining forms and do not bulk-reclassify.
- Safety: all inventory data, annotations, reports, and scripts remain on `research/word-family-expansion-2026-12-09`. No production vocabulary, metadata, curated family data, app code, offline assets, or `main` changes.


## First curated combining-form classification milestone

- Added `data/research/combining_forms_reviewed.json` as a separate curated layer; the original 31-record LexiRoot candidate inventory remains unchanged and unreviewed.
- Completed lexical-class review for five morpheme senses using Oxford Advanced Learner's Dictionary entries, with MedlinePlus support for `bio-` and Dictionary.com evidence for the `neuro-/neur-` allomorph.
- Reviewed forms: `micro-`, `bio-`, `photo-`, `neuro-`, and sense-specific `auto-`.
- The five forms match 3,759 MorphyNet prefix-labelled edge records (1,192 + 919 + 626 + 516 + 506). These edges are not approved or reclassified; the number only prioritizes future edge-level review.
- Explicit caveats recorded: separate senses for `photo-`; distinguish Greek self-related `auto-` from the car-related clipping; do not accept LexiRoot's `authentic` example as evidence for the self-related `auto-` morpheme.
- Added tests for the separate reviewed inventory and included the reviewed data and notes in the CI artifact.
- Next: build an edge-level overlay that attaches the reviewed morpheme-sense classification without changing the original MorphyNet relation or approving individual edges.
- Safety: all work remains on the research branch; no production vocabulary, app, offline assets, curated production families, or `main` changes.

- Extended the directed graph exporter with a separate overlay for the five reviewed morpheme senses. Matching edges receive form-level classification metadata only; each edge explicitly remains `unreviewed` and `edge_approved: false`.
- Added `build/word-family-reviewed-combining-form-edge-review.md` to CI output. It lists all matched edges and preserves source row IDs and validation warnings, alongside dictionary source URLs and morpheme-level evidence.
- No MorphyNet edge is automatically reclassified, approved, rejected, or removed.


- New edge-level overlay passed full CI: https://github.com/Bukoooooo/Boku/actions/runs/48275939787 (run 176). Tests, syntax checks, candidate generation, lexical validation, graph audit, directed export, and artifact upload all succeeded.
- Verified final artifact ID `16269401926`. Its `build/word-family-reviewed-combining-form-edge-review.md` contains 3,759 matching edges across the five reviewed forms, with actual Markdown line breaks and all edge decisions pending.
- Added a regression test that rejects literal escaped newline sequences in the generated report.
- The validation snapshot shows only 135/3,759 matching edges without edge-level warnings; 3,563 have at least one endpoint lacking external lexical support. Warning categories overlap. This reinforces that form-level review is not edge approval.
- Latest compare against `main`: research branch ahead by 185 commits, behind by 0. No production app, vocabulary, metadata, curated production families, offline assets, or `main` files have been changed.


## Clean combining-form edge sense-review queue checkpoint

- Added scripts/review_combining_form_edges.py and tests/test_review_combining_form_edges.py.
- The new script reads the directed evidence graph and selects only edges that have a reviewed combining-form sense overlay, have no edge-level validation warnings, and remain unapproved.
- It creates build/word-family-clean-combining-form-edge-review.json and .md, showing source and target lexical evidence side by side: Boku membership, SCOWL attestation, WordNet POS, and available WordNet glosses.
- The report preserves MorphyNet source row IDs, original relation/morpheme annotations, POS, and partition status. Missing evidence is not treated as proof of invalidity.
- Snapshot from successful run https://github.com/Bukoooooo/Boku/actions/runs/48277405360: 135 selected edges (auto 16, bio 38, micro 26, neuro 32, photo 23). These are review priorities only, not approved relationships.
- Latest artifact: boku-word-family-research, artifact ID 16269622698.
- Full workflow passed: tests, syntax checks, candidate generation, lexical validation, graph audit, directed graph export, clean-edge review generation, and artifact upload.
- Added docs/COMBINING_FORM_EDGE_SENSE_REVIEW.md to describe the selection policy and next manual-review stage.
- Current branch comparison: 191 commits ahead of main, 0 behind. Changes remain limited to research scripts, tests, workflow, data, and documentation. No production app, vocabulary, metadata, curated production families, offline assets, or main files have been modified.


## Combining-form edge decision ledger checkpoint

- Added data/research/combining_form_edge_decisions.json as a separate research-only decision layer.
- Added scripts/review_combining_form_decisions.py and tests/test_review_combining_form_decisions.py.
- The compiler validates edge IDs and any supplied source/target/POS/row identity fields against the generated clean-edge queue. It rejects stale IDs, changed provenance, invalid decisions, approval without completed review metadata, and any production-approval flag.
- Edges without a specific ledger entry default to pending. The current 135-edge queue therefore remains complete even though only the first 16 auto- edges have preliminary assessments.
- First auto- assessment: 14 likely-valid combining-form candidates and 2 needing sense review (genetic -> autogenetic, semantic -> autosemantic). All 16 still have human review pending, zero edge approvals, and zero production approvals.
- Both auto-suggestion and autosuggestion remain separate source edge records.
- Added docs/COMBINING_FORM_EDGE_DECISION_LEDGER.md.
- CI now validates and publishes build/word-family-combining-form-decisions.json and .md after generating the clean combining-form edge queue.
- This layer does not modify the MorphyNet source graph, reviewed combining-form inventory, production vocabulary, production family data, app, offline assets, or main.


## Combining-form edge review expansion checkpoint

- Clean edge queue: 319 exact MorphyNet edge records across 26 initial combining-form labels (the full reviewed inventory has 31 forms, including final forms that are not in the prefix-only queue).
- Individual preliminary assessments recorded in `data/research/combining_form_edge_decisions.json`: 179.
- Preliminary results: 171 `likely_valid_combining_form_compound`, 8 `needs_sense_review`, and 140 queue records still pending individual assessment.
- The latest batch added 44 assessments across aero-, astro-, bio-, chemo-, crypto-, cyto-, electro-, ferri-, ferro-, and geo-.
- All 179 human decisions remain pending. Zero edges are approved. `production_approved` remains false for every entry.
- Assessment evidence includes Ingo Plag's combining-form analysis, NASA technical terminology, Health Canada and FAO biotechnology glossaries, MedlinePlus word-part references, and specialist sources.
- Important limitation: preliminary semantic plausibility does not prove immediate derivational direction. Layered derivation and specialist compounds must be assessed individually.
- Latest commit at checkpoint: `2de3e8a5dbdbc4eaf0509f401a2c337a3c0b6376` (decision ledger), followed by documentation commit `c2cfabc44047a476efd9c5aac1b6bc7b624e9892`.
- CI run triggered by the ledger commit: https://github.com/Bukoooooo/Boku/actions/runs/48289813358. Verify its final result and generated artifact before treating the checkpoint as validated.
- All work remains isolated on `research/word-family-expansion-2026-12-09`. Do not merge into `main` or modify production app data without explicit permission.



## Latest combining-form review progress

- The clean combining-form queue remains 319 edge records.
- 255 records now have individual preliminary assessments: 246 likely-valid compound candidates and 9 requiring sense review.
- 64 records remain without an individual preliminary assessment.
- All 255 human decisions remain pending. Zero edges are approved, and production approval remains false.
- The latest 76-record batch covers hydro-, macro-, magneto-, mono-, morpho-, poly-, psycho-, radio-, tele-, thermo-, and zoo-.
- Specific sense distinctions preserved: hydro- water vs hydrogen; radio- radio waves/radioactivity vs clipped radio; zoo- animal combining form vs clipped zoo in zookeeper.
- Layered derivations remain flagged in rationale, not silently treated as direct derivations.
- Latest ledger commit: `1439547c713f8f0c9735a56132667fc12c255561`; documentation commit: `73221b6690cef3c06c838b21225f205795e9eb0f`.
- CI validation is required for the latest commit before calling this batch validated.
- Research branch only. `main` and the production app remain untouched.



## Clean combining-form edge queue: first-pass triage complete

- All 319 records in the clean combining-form edge queue now have individual preliminary assessments.
- 299 are classified as likely combining-form compound candidates.
- 20 are held for sense review.
- No record remains pending preliminary assessment in this queue.
- All 319 human decisions remain pending. Zero edges are approved. Production approval remains false.
- The ledger contains 319 unique edge IDs. CI previously caught a duplicate biochemistry ID; the duplicate was consolidated while retaining the combined source evidence.
- The clean queue itself and the MorphyNet source graph were not changed by these ledger assessments.
- The next research stage is deeper validation of the 299 likely candidates and the 20 sense-review cases, followed by the broader non-combining-form derivational edge review.
- Latest ledger commit: `1f897bdb02f742df6d2cda6cedaac403be5d495c`.
- Latest review documentation commit: `cfcc1554fdf744e5b0169869b54bafda52ca3e4f`.
- All changes remain isolated on `research/word-family-expansion-2026-12-09`; `main` and the production app remain untouched.



## Targeted dictionary verification update

- Follow-up dictionary checks resolved three initial sense-review flags: hydroxide (hydro- + oxide), astrodome (astro- + dome), and cytomembrane (cyto- + membrane).
- Current preliminary counts across all 319 clean queue edges: 302 likely candidates and 17 requiring further sense review.
- Human decisions remain pending for all 319. Zero edges approved; production approval false.
- The three updates are backed by direct dictionary etymologies and definitions. They do not alter source graph edges or source rows.
- Latest assessment update: `05923a47bb519b6b69499bc6c4756193f3dfa2bc`; documentation update: `b4de4aad64369db4560032d43e6650cf386836d7`.


## Second targeted dictionary review update

- The 319 clean combining-form edges have all received preliminary assessments.
- Direct dictionary/specialist evidence resolved four additional sense-review flags: autofluorescence, autogenetic, autosemantic, and polyclinic.
- Current preliminary totals: 306 likely candidates and 13 still requiring sense review.
- All 319 human decisions remain pending. Zero edges approved. Production approval remains false.
- Source graph edges and source rows remain unchanged.
- Latest assessment update: `e3a22b14b5c692944ef50342ff353ee4cff1ce3e`; documentation update: `1d0a0653e6bd519f54b685795d0ac13e8ce1e461`.


## Third targeted edge-review update

- Four additional clean-queue edges were resolved with dictionary and specialist evidence: biogenetic, radiomicrometer, radiothorium, and telephotography.
- Current preliminary counts across the 319 clean combining-form records: 310 likely candidates and 9 still requiring sense review.
- All 319 human decisions remain pending; zero edges approved; production approval remains false.
- Research remains isolated on the dedicated branch.
- Latest assessment update: `1894bd7bb019311d432eb01a3072700a3a29e365`; documentation update: `2acce4d97fecc11f90ba4d95eb34d8b88758efc5`.


## Fourth targeted review checkpoint

- Current preliminary counts for the 319 clean combining-form queue edges: 313 likely candidates and 6 still requiring sense review.
- Evidence-backed updates include neuroblastoma, historical micromillimetre, and the rare coined term theoterrorism.
- The six remaining cases are deliberately held for sense/source analysis rather than being auto-approved.
- All 319 human decisions remain pending; zero edge approvals; production approval remains false.
- Latest assessment update: `db110c2c40eeddee65f98206b5fafc9315a21fed`; documentation update: `fa2ad7ca2ce2db7aed2206419876cc09bf169adf`.


## Complete affix inventory pipeline added

- Added `scripts/build_affix_inventory.py` and unit tests.
- The workflow now builds a full inventory of exact MorphyNet prefix/suffix labels, preserving source row IDs, edge counts, representative source-target examples, and POS transitions.
- Every label is unclassified and pending review. The inventory does not infer that a label is a valid productive affix and does not approve or modify any graph edge.
- A previous generated snapshot contained 1,762 distinct prefix/suffix labels across 129,521 derivational edge records: 1,240 prefix labels and 522 suffix labels. The updated workflow will regenerate and verify these figures.
- JSON and Markdown inventory outputs are now included in the workflow artifact.
- Latest combining-form triage remains 313 likely candidates and 6 sense-review cases out of 319; all human decisions remain pending and zero edges are approved.
- Latest pipeline commits: inventory script `503b49183287f1633c402f58a1a28964157f96fd`, tests `1448f47e81ced852527ccb30ade03a5405cb29f9`, workflow `41ab3b84fb586853e752dd561a51250edf563e49`, documentation `f248db0e76bf7b198fea33cb0a677a9dcd52a785`.


## Affix inventory classification overlay validated

- The complete MorphyNet affix inventory contains 1,762 distinct labels: 1,240 prefix labels and 522 suffix labels, covering 129,521 derivational edge records.
- The generated inventory now overlays 62 form-level classifications: 28 initial combining-form prefixes, 3 final combining forms, and 31 high-frequency suffix labels.
- 1,700 affix labels remain unclassified and pending future research.
- The suffix review distinguishes derivational suffixes from inflectional/mixed endings such as `-ed`, `-est`, `-eth`, and the multiple functions of `-er` and `-ing`.
- All form classifications remain separate from individual edge approval. No source graph edges or production vocabulary are modified.
- The affix inventory generation with both overlays passed CI in run `48293066753`.
- The new generic clean classified-affix edge queue is now being generated, excluding the 319-edge combining-form queue to prevent duplicate review entries.
- Current combining-form edge triage remains 313 likely candidates and 6 held for sense review; all 319 human decisions remain pending and zero edges are approved.


## Classified-affix edge queue and triage

- The first generated clean classified-affix queue contains 6,799 edge records across the 31 reviewed suffix/final-combining-form labels.
- The queue excludes the 319-edge clean combining-form queue, preventing duplicate edge IDs.
- It preserves each edge's exact source rows, source/target lemmas and POS, endpoint lexical evidence, affix classification, and classification sources.
- Added a separate generic classified-affix decision ledger and validator. Missing manual decisions default to pending; stale IDs, identity mismatches, and invalid approvals fail validation.
- Added a conservative POS-aware preassessment engine. It uses reviewed affix meaning plus expected source/target POS transitions, routes ambiguous or layered cases to sense review, and leaves unsupported patterns pending.
- Manual ledger entries override generated preassessment. Every generated human decision remains pending; no edge is approved and production approval remains false.
- The new preassessment and compilation workflow is running in CI. Previous queue generation passed CI in run `48293713494`.


## First classified-affix edge triage results

- Clean classified-affix queue: 6,799 edges across 31 suffix/final-combining-form labels.
- Automated preliminary triage: 5,392 likely derivational formation candidates; 991 sense-review cases; 412 pending; 4 likely inflectional/non-derivational comparative-`-er` cases.
- All 6,799 human decisions remain pending. Zero edges approved. Production approval false.
- The 4 comparative-`-er` flags are intentionally separate from derivational approval. The 991 sense-review cases include layered or multisense formations; 412 unmatched patterns were left pending.
- Workflow run `48293961799` completed successfully, including queue generation, automated preassessment, and generic ledger compilation.
- The generated preassessment is not manual validation and does not modify source graph edges.


## Common prefix form classifications added

- Added 31 first-pass classifications for common ordinary prefixes, separate from the specialized combining-form inventory.
- The reviewed forms distinguish homonymous and multisense prefixes such as `un-`, `re-`, `over-`, `de-`, `in-`, `dis-`, `out-`, and `trans-`.
- The negative `in-` sense is kept separate from the locative `in-` sense; its negative allomorphs `il-`, `im-`, and `ir-` are explicitly noted.
- Source references are assigned per prefix rather than assuming every reference supports every label.
- The affix inventory builder now overlays ordinary prefixes, specialized combining forms, and derivational suffixes as separate form classifications. Individual source edges remain pending.
- CI is regenerating the complete inventory with the new prefix overlay and validating the latest source attribution and tests.


## Common-prefix overlay and expanded edge queue validated

- The affix inventory now classifies 93 labels: 59 prefix labels and 34 suffix labels. This includes 31 ordinary prefixes, 31 specialized combining-form records (initial and final), and 31 high-frequency suffix records.
- 1,669 of the 1,762 affix labels remain unclassified and pending future review.
- The clean classified-affix edge queue expanded to 8,857 records: 6,799 suffix/final-combining-form edges and 2,058 ordinary-prefix edges.
- Conservative automated triage now reports 6,759 likely derivational formation candidates, 1,201 sense-review cases, 893 pending, and 4 likely inflectional/non-derivational cases.
- Prefix-only triage: 1,367 likely candidates, 210 sense-review cases, 481 pending.
- All 8,857 human decisions remain pending; zero edges approved; production approval false.
- Workflow run `48295466555` completed successfully with prefix overlay, preassessment, and generic decision-ledger compilation.
- All changes remain on the research branch. `main` and the live app remain untouched.


## Scientific and numerical prefix inventory expansion

- Added nine high-frequency prefix labels to the reviewed prefix overlay: tetra-, phyto-, cardio-, myo-, phospho-, allo-, meso-, xeno-, and exo-.
- These labels account for 942 source edge records in the full MorphyNet affix inventory. This is an inventory count, not a count of accepted or clean derivations.
- Their form-level classifications preserve relevant distinctions and allomorphs: phyt-, my-, phosph-, all-, and xen-; the specialized biochemical use of phospho-; and the clipped standalone noun cardio versus the heart-related combining form.
- Added per-form source citations from Collins, Oxford, the Language Portal of Canada, MedlinePlus, and IUPAC. Added regression tests and updated the prefix review documentation.
- Reviewed prefix inventory now contains 71 labels. The complete affix inventory is expected to contain 102 classified labels after regeneration; 1,660 labels will remain unclassified.
- No individual edge has been approved by this form-level update. Human decisions remain pending, and production approval remains false.
- Data commit: `31556e169639bb87eba0f0a961b38591fa590e11`; test commit: `784e88eb6a414a1736652c813390f9503739c515`; documentation commit: `567c6fc53d0a015dbcabaa7ddcc17f96ae316343`.
- CI validation is required before treating the expanded overlay and regenerated queue as verified.
- All work remains on `research/word-family-expansion-2026-12-09`. Do not merge to `main` or modify production app data without explicit permission.



## Expanded affix classification and edge-queue checkpoint

- The reviewed prefix inventory now contains 71 labels. The reviewed suffix inventory now contains 63 labels, including a second batch of 32 suffixes and suffix-like compound elements.
- The latest successful generated inventory classifies 165 of 1,762 distinct MorphyNet affix labels; 1,597 remain unclassified. The inventory covers 129,521 source derivational edge records.
- The second suffix batch explicitly separates bound suffixes from free compound elements such as `-proof`, `-head`, `-ware`, `-scape`, and `-worthy`. It also flags layered formations such as `-istic`, `-ification`, and `-isation`, and distinguishes inflectional or mixed forms.
- The clean classified-affix edge queue now contains 9,850 exact edge records. It excludes the separate 319-edge combining-form queue and 96,079 edges requiring separate edge validation.
- Automated preliminary triage: 6,759 likely derivational formation candidates; 1,201 sense-review cases; 1,886 pending; 4 likely inflectional/non-derivational cases.
- All 9,850 human decisions remain pending. Zero edges are approved; production approval remains false.
- The latest full workflow passed in run `48296535512`: https://github.com/Bukoooooo/Boku/actions/runs/48296535512. Artifact ID: `16278769871`.
- Updated regression coverage for 71 prefix records and 63 suffix records. The test-count mismatch caused by the second suffix batch was corrected before the successful workflow run.
- The nine-form scientific/numerical prefix batch remains form-level only; its 942 inventory edges are not assumed to be 942 clean or valid relationships.
- All changes remain on `research/word-family-expansion-2026-12-09`. No changes to `main`, the live app, or production vocabulary/family files.



## Third suffix classification batch in progress

- Added 11 more high-frequency suffix labels or compound elements: `-ess`, `-some`, `-ise`, `-wise`, `-en`, `-ite`, `-dom`, `-ling`, `-ical`, `-let`, and `-man`.
- These labels account for 3,938 source edge records in the full MorphyNet affix inventory. This is not a count of clean or accepted derivations.
- The classifications preserve important homonym and morphology distinctions: `-some` as English suffix versus Greek body-combining form; the several senses of `-en`, `-ite`, and `-ise`; `-ical` as a possible layered `-ic + -al`; and `-man` as a free compound element, not a bound suffix.
- Reviewed suffix inventory now contains 74 labels. Expected complete affix inventory count after regeneration: 176 classified labels and 1,586 unclassified labels, subject to CI verification.
- Added per-form dictionary references, expanded the suffix regression test, and documented the batch.
- Data commit: `33012e3fac0f4957657337d3fe50f9c637bb30c5`; test commit: `d136eae5900b587aa8af40e08503149a36cc7f61`; documentation commit: `1ca9a27766794dc5c2fda3fcbc1c8e2c94e24255`.
- This update remains form-level only. No source edge is approved and production approval remains false.
- CI must regenerate the inventory and edge queue before the updated counts are treated as validated.
- All work remains on `research/word-family-expansion-2026-12-09`; `main` and the live app remain untouched.



## Fourth prefix classification batch in progress

- Added ten further high-frequency numerical/scientific prefixes: `tri-`, `oligo-`, `penta-`, `epi-`, `mal-`, `ortho-`, `osteo-`, `glyco-`, `organo-`, and `stereo-`.
- These labels account for 1,066 source edge records in the full MorphyNet inventory, not 1,066 verified derivations.
- The review preserves numerical and technical senses, plus documented allomorphs: `olig-`, `pent-`, `ep-`/`eph-`, `orth-`, `oste-`, `glyc-`, and `stere-`. It separates the different scientific senses of `ortho-` and `organo-`, and the scientific `stereo-` form from the clipped noun *stereo*.
- Reviewed prefix inventory now contains 81 labels; reviewed suffix inventory contains 74 labels. Expected classified inventory after regeneration: 186 labels total, with 1,576 of the 1,762 labels still unclassified.
- Added source references, regression coverage, and documentation. Data commit: `f79bc63e48fcf5ae891f473f2da2a90ed3b4efa7`; test commit: `74728f218e3b6c36ecf09cbcd3d8c2d7bec8b084`; documentation commit: `d029aecb91291377c63ad5100dff913de7735667`.
- Form-level classifications do not approve individual edges. All edge decisions remain pending and production approval remains false.
- CI must regenerate and validate the latest queue before the projected totals are considered confirmed.
- Research branch only; `main` and the production app remain untouched.



## Latest affix inventory and queue milestone

- The full affix inventory still contains 1,762 exact MorphyNet prefix/suffix labels across 129,521 derivational edge records.
- 186 labels now have first-pass form classifications: 109 prefix labels and 77 suffix labels. 1,576 labels remain unclassified.
- The reviewed classifications include 81 common/scientific prefix records, 31 specialized combining-form records (28 initial, 3 final), and 74 suffix/compound-element records.
- The clean classified-affix edge queue now contains 10,205 records: 7,787 suffix/final-combining-form edges and 2,418 prefix/initial-combining-form edges.
- Automated preliminary triage: 7,153 likely derivational formation candidates; 1,694 sense-review cases; 1,353 pending; 5 likely inflectional/non-derivational.
- All 10,205 human decisions remain pending. Zero edges approved. Production approval remains false.
- Latest full workflow run `48297349009` completed successfully, including affix inventory overlays, queue generation, conservative preassessment, and ledger compilation.
- This work remains isolated on the research branch. `main` and the live app remain untouched.


## Medical/scientific combining-form milestone validated

- The reviewed affix inventory now contains 216 form labels: 139 prefix labels and 77 suffix labels. 1,546 of 1,762 labels remain unclassified.
- The latest batch added 30 medical/scientific forms, including sero-, eigen-, techno-, agro-, histo-, mechano-, pharmaco-, vaso-, lipo-, gyro-, patho-, metallo-, pyro-, fluoro-, osmo-, cyclo-, onco-, oxy-, holo-, quadri-, normo-, hepato-, omni-, pluri-, thio-, milli-, hemo-, dorso-, adipo-, and andro-.
- The clean classified-affix edge queue now contains 10,251 edge records: 7,787 suffix/final-combining-form edges and 2,464 prefix/initial-combining-form edges.
- Automated triage: 7,153 likely derivational formation candidates, 1,694 sense-review cases, 1,399 pending, and 5 likely inflectional/non-derivational.
- All 10,251 human decisions remain pending. Zero edges approved. Production approval remains false.
- Latest workflow run `48298154077` completed successfully.
- Branch comparison remains isolated from `main`; no live app or production vocabulary changes have been made.


## Verified fourth-prefix and third-suffix expansion milestone

- Full CI workflow run `48297349009` completed successfully on 2026-12-09 (run #338; artifact `16281505689`). All tests, syntax checks, source downloads, candidate generation, lexical validation, graph audit/export, both review-queue builds, and both decision-ledger compilers passed.
- The regenerated MorphyNet inventory contains 1,762 distinct affix labels across 129,521 source derivational edge records: 1,240 prefix labels (63,760 edge records) and 522 suffix labels (65,761 edge records).
- Form-level inventory: 186 labels classified (109 prefix labels and 77 suffix labels); 1,576 remain unclassified. The 186 comprises 81 ordinary/scientific prefix records, 31 combining-form records (28 initial and 3 final), and 74 suffix/compound-element records.
- Clean classified-affix review queue: 10,205 exact edge records, excluding 319 in the separate combining-form queue and 100,728 records requiring separate edge validation.
- Classified-affix preliminary triage: 7,153 likely derivational formation candidates, 1,694 needing sense review, 1,353 pending, and 5 likely inflectional/non-derivational. All 10,205 human decisions remain pending; zero edge approvals and zero production approvals.
- Separate clean combining-form queue: 319 edge records, 313 preliminary likely candidates and 6 requiring sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- Combined review workload across these two non-overlapping queues: 10,524 edge records. Preliminary classifications are not human approval.
- Research branch comparison against `main`: 354 commits ahead, 0 behind. No production application files or vocabulary were changed; no merge to `main` was performed.
- Artifact SHA-256: `e4384910bb3afe2bf496eba74a13e912902b639c7ede5f3bf4d27f2672bb2630`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48297349009
- Artifact expires 2027-01-08. All changes remain isolated on `research/word-family-expansion-2026-12-09`.


## Verified latest affix expansion milestone (supersedes earlier projected counts)

- Full workflow run `48298768391` (run #356) completed successfully on 2026-12-09. All 35 workflow steps passed, including the full test suite, syntax checks, pinned source downloads, candidate generation, lexical validation, graph audit/export, both review queues, and both decision-ledger compilers.
- Artifact ID: `16282620458`; SHA-256: `247bde15b0b96240bb7f8fe46b18e83aa1552ea5bdec4d4a35d0c6c1ef0022b8`.
- The source inventory remains 1,762 exact MorphyNet affix labels across 129,521 English derivational edge records: 1,240 prefix labels and 522 suffix labels.
- Verified form-level classifications: 243 labels classified and 1,519 unclassified. The current build counts 164 prefix-labelled and 79 suffix-labelled inventory records. These include ordinary affixes and combining-form overlays; the total of 243 is the authoritative unique inventory count.
- Since the 216-label checkpoint, the reviewed set gained 25 additional prefix classifications and the two suffix classifications `-ous` and `-age`. The latter are multisense and intentionally have no automatic positive edge-triage rule.
- Clean classified-affix queue: 10,518 edge records. The separate clean combining-form queue remains 319 edge records. Together these contain 10,837 non-overlapping records.
- Classified-affix preliminary triage: 7,153 likely derivational formation candidates, 1,694 needing sense review, 1,666 pending, and 5 likely inflectional/non-derivational. All 10,518 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 104,748 records requiring separate edge validation and 319 records already in the separate combining-form queue. The remaining unclassified inventory labels stay pending.
- Research branch comparison: 367 commits ahead of `main`, 0 behind. No merge to `main`, no production vocabulary edits, and no live-app changes.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48298768391
- Artifact expires 2027-01-08. Research remains isolated on `research/word-family-expansion-2026-12-09`.


## Latest conservative edge-triage validation

- Workflow run `48299209271` (run #360) completed successfully on 2026-12-09. The full pipeline passed after the new suffix and prefix triage rules were added.
- Artifact ID: `16282032170`; SHA-256: `a1085168c0918fd6f4b5ca4d57116c3b919305fe627edf109037d7b951acf44a`.
- The verified inventory remains 243 classified labels and 1,519 unclassified labels out of 1,762.
- The 10,518-edge clean classified-affix queue now has preliminary triage of 7,184 likely derivational formation candidates, 1,847 requiring sense review, 1,482 pending, and 5 likely inflectional/non-derivational. All 10,518 human decisions remain pending; zero edges approved and zero production approvals.
- The 319-edge combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The new `-ous` and `-age` rules route all 122 matching clean edges (100 `-ous`, 22 `-age`) to sense review, not automatic approval. The remaining 410 of their 532 source records require separate edge validation and are not in the clean queue.
- New rules for the expanded prefix inventory also changed preliminary classifications; no rule changes human decisions or approval flags.
- Combined clean review workload remains 10,837 non-overlapping edge records. The classified-affix queue excludes 104,748 records requiring separate edge validation and 319 records already in the combining-form queue.
- Research branch comparison: 371 commits ahead of `main`, 0 behind. No production application, vocabulary, or family data was changed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48299209271
- Artifact expires 2027-01-08. All work remains on `research/word-family-expansion-2026-12-09`.


## Latest prefix/suffix research milestone

- The reviewed affix inventory now contains 269 labels: 190 prefix labels and 79 suffix labels. 1,493 of the 1,762 labels remain unclassified.
- The clean classified-affix queue now contains 10,555 edge records: 7,909 suffix/final-combining-form edges and 2,646 prefix/initial-combining-form edges.
- Automated preliminary triage: 7,184 likely derivational candidates, 1,847 sense-review cases, 1,519 pending, and 5 likely inflectional/non-derivational.
- All 10,555 human decisions remain pending. Zero edges approved. Production approval false.
- The latest validated full workflow is run `48299328858`.
- The latest reviewed prefix additions include additional numerical, medical, anatomical, chemical, and technical forms; their form classifications do not automatically validate individual edges.
- Research branch only; production app and `main` remain untouched.


## Latest geographic and compound-element review milestone

- The affix inventory now has 281 reviewed labels: 199 prefix and 82 suffix labels. 1,481 of 1,762 labels remain unclassified.
- The clean classified-affix queue contains 10,644 edge records: 7,974 suffix/final-combining-form and 2,670 prefix/initial-combining-form edges.
- Automated preliminary triage: 7,184 likely derivational candidates, 1,847 sense-review cases, 1,608 pending, and 5 likely inflectional/non-derivational.
- All 10,644 human decisions remain pending; zero edges approved; production approval false.
- The latest workflow run `48300010321` completed successfully.
- New labels include Euro-, Afro-, ad-, and several free or historical compound elements. These are kept distinct from bound derivational prefixes.
- All work remains on the research branch. The production app and `main` remain untouched.


## Sixth suffix / fifth prefix research milestone

- The reviewed affix inventory now contains 316 labels: 229 prefix labels and 87 suffix labels. 1,446 of 1,762 labels remain unclassified.
- The clean classified-affix queue now contains 10,693 records: 7,987 suffix/final-combining-form and 2,706 prefix/initial-combining-form edges.
- Automated triage: 7,184 likely derivational candidates; 1,924 sense-review cases; 1,580 pending; 5 likely inflectional/non-derivational.
- All 10,693 human decisions remain pending. Zero edges approved. Production approval false.
- The latest full workflow run `48300743092` completed successfully.
- Newly reviewed suffixes include -an, -ie, -s, -wide, -free, -wear, -gate, and -most, preserving the differences among derivation, inflection, clipping, and compound-forming elements.
- Research branch only. `main` and the live app remain untouched.


## Verified 356-label research milestone

- Full workflow run `48301766177` (run #399) completed successfully on 2026-12-09. All 35 workflow steps passed, including source validation, graph audit/export, edge queues, tests, and decision-ledger compilation.
- Artifact ID: `16284621280`; SHA-256: `9043ae2fa8c272b5cb983bdf117966e415573b4a547e36fa4b8c11d9db86debe`.
- The inventory contains 1,762 MorphyNet affix labels and 129,521 source derivational edge records. Verified form-level classifications now cover 356 labels; 1,406 remain unclassified.
- Clean classified-affix edge queue: 10,782 exact edge records. The separate clean combining-form queue remains 319 records. Combined non-overlapping human-review workload: 11,101 edge records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 1,991 requiring sense review, 1,602 pending, and 5 likely inflectional/non-derivational. All 10,782 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue: 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The latest 10-form suffix/compound-element batch (`-in`, `-le`, `-o`, `-son`, `-woman`, `-ville`, `-work`, `-land`, `-side`, `-fest`) accounts for 985 source edge records; 72 entered the clean queue and all 72 were routed to sense review or remained pending. None were automatically approved. The free-compound, surname, historical, and combining-form distinctions are preserved.
- The classified-affix queue excludes 104,748 records requiring separate edge validation and 319 records in the separate combining-form queue. Unclassified labels remain outside the clean review queue.
- Research branch comparison: 407 commits ahead of `main`, 0 behind. No production app or vocabulary changes and no merge to `main`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48301766177
- Artifact expires 2027-01-08. Research remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 380-label affix milestone

- Full workflow run `48303143170` (run #416) completed successfully on 2026-12-09. All 35 workflow steps passed.
- Artifact ID: `16284918308`; SHA-256: `835de6c1ca4fd7062060b0e2faed114592c67ba5284c1ef494d90ed00b145800`.
- The full MorphyNet inventory contains 1,762 labels and 129,521 source edge records. Form-level classifications now cover 380 labels; 1,382 remain unclassified.
- Clean classified-affix review queue: 10,964 edge records. Separate combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,283.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,172 requiring sense review, 1,603 pending, and 5 likely inflectional/non-derivational. All 10,964 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The latest 10-form batch (`-kin`, `-ium`, `-iferous`, `-ferous`, `-phile`, `-ure`, `-athon`, `-core`, `-ual`, `-ably`) represents 386 source records; 61 entered the clean queue and all 61 were routed to sense review. No automatic approvals were made. Historical homonyms, classical forms, modern libfixes, and layered `-able + -ly` morphology are preserved.
- The separate final-combining-form review now also covers `-phobia`, `-cide`, `-ectomy`, `-meter`, `-gram`, and `-graphy`; these are final elements, not initial prefixes, and create no edges by themselves.
- The classified-affix queue excludes 104,748 records requiring separate edge validation and 319 records already in the combining-form queue. Remaining unclassified labels stay outside the clean review queue.
- Research branch comparison: 424 commits ahead of `main`, 0 behind. No production app or vocabulary changes and no merge to `main`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48303143170
- Artifact expires 2027-01-08. All research remains isolated on `research/word-family-expansion-2026-12-09`.

## Verified 392-label affix milestone

- Full workflow run `48304060567` (run #422) completed successfully on 2026-12-09. All workflow stages passed, including tests, source validation, graph audit/export, both review queues, and decision-ledger compilation.
- Artifact ID: `16282999269`; SHA-256: `5e6d755b167f421f05a44cb0ca7a73f682d6effa9e0cd77b143ddf25ed6389a7`.
- The full MorphyNet inventory contains 1,762 labels and 129,521 source derivational edge records. Verified form-level classifications now cover 392 labels: 259 prefix labels and 133 suffix/final-element labels. 1,370 labels remain unclassified.
- Clean classified-affix review queue: 11,031 exact edge records. Separate combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,350.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,228 requiring sense review, 1,611 pending, and 8 likely inflectional/non-derivational. All 11,031 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The latest twelve-form suffix batch (`-fold`, `-craft`, `-omics`, `-aholic`, `-t`, `-n`, `-ar`, `-on`, `-et`, `-ton`, `-speak`, `-kind`) accounts for 628 source edge records. Sixty-seven entered the clean classified-affix queue; all were routed to sense review, left pending, or classified as likely inflectional/non-derivational. No edges were automatically approved. The batch preserves numerical suffixation, layered technical morphology, libfixes, historical/inflectional endings, and free compound elements.
- Graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split and 202 suspicious prefix edges quarantined for review. These are diagnostic partitions, not final approved families.
- The classified-affix queue excludes 110,996 records requiring separate edge validation and 319 records already in the combining-form queue. Unclassified labels remain outside the clean queue.
- No production application, vocabulary, metadata, or curated family data was changed. No merge to `main`; all work remains isolated on `research/word-family-expansion-2026-12-09`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48304060567
- Artifact expires 2027-01-08.

## Verified 400-label affix milestone

- Full workflow run `48304863786` (run #430) completed successfully on 2026-12-09. All workflow stages passed, including tests, source validation, graph audit/export, both review queues, and decision-ledger compilation.
- Artifact ID: `16283244703`; SHA-256: `239c6b05848ad1ffa1f33affb1f85075987d7455e4eb5afa1f89f04337e16d00`.
- The full MorphyNet inventory contains 1,762 labels and 129,521 source derivational edge records. Verified form-level classifications now cover 400 labels: 259 prefix labels and 141 suffix/final-element labels. 1,362 labels remain unclassified.
- Clean classified-affix review queue: 11,069 exact edge records. Separate combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,388.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,266 requiring sense review, 1,611 pending, and 8 likely inflectional/non-derivational. All 11,069 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The latest eight-form suffix/compound batch (`-ia`, `-ide`, `-ridden`, `-burger`, `-atory`, `-genic`, `-phobic`, `-holic`) accounts for 265 source edge records. Thirty-eight entered the clean classified-affix queue and all 38 were routed to sense review. No edges were automatically approved. Classical plural endings, chemical nomenclature, participial compounds, food-name combining forms, historical affix replacement, layered technical elements, and libfix variants remain distinct.
- Graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split and 202 suspicious prefix edges quarantined for review. These are diagnostic partitions, not final approved families.
- The classified-affix queue excludes 111,223 records requiring separate edge validation and 319 records already in the combining-form queue. Unclassified labels remain outside the clean queue.
- No production application, vocabulary, metadata, or curated family data was changed. No merge to `main`; all work remains isolated on `research/word-family-expansion-2026-12-09`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48304863786
- Artifact expires 2027-01-08.

## Verified 408-label affix milestone

- Full workflow run `48305668017` (run #435) completed successfully on 2026-12-09. All workflow stages passed, including tests, source validation, graph audit/export, both review queues, and decision-ledger compilation.
- Artifact ID: `16285991538`; SHA-256: `71f57b80e8f7176c81685c64a92cd3bc6162d4432b6210889f423931c3fa3095`.
- The full MorphyNet inventory contains 1,762 labels and 129,521 source derivational edge records. Verified form-level classifications now cover 408 labels: 259 prefix labels and 149 suffix/final-element labels. 1,354 labels remain unclassified.
- Clean classified-affix review queue: 11,084 exact edge records. Separate combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,403.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,281 requiring sense review, 1,611 pending, and 8 likely inflectional/non-derivational. All 11,084 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The latest eight-form suffix/compound batch (`-bound`, `-ologist`, `-bot`, `-centric`, `-emia`, `-oma`, `-ious`, `-icity`) accounts for 201 source edge records. Fifteen entered the clean classified-affix queue and all 15 were routed to sense review. No edges were automatically approved. Free compound elements, modern combining forms, medical suffixes, allomorphic variants, and layered `-ic + -ity` morphology remain distinct.
- Graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split and 202 suspicious prefix edges quarantined for review. These are diagnostic partitions, not final approved families.
- The classified-affix queue excludes 111,409 records requiring separate edge validation and 319 records already in the combining-form queue. Unclassified labels remain outside the clean queue.
- No production application, vocabulary, metadata, or curated family data was changed. No merge to `main`; all work remains isolated on `research/word-family-expansion-2026-12-09`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48305668017
- Artifact expires 2027-01-08.


## Verified 440-label affix and combining-form milestone

- Full workflow run `48307306053` (run #471) completed successfully on 2026-12-09. All 35 workflow steps passed, including the full test suite, source validation, graph audit/export, both clean review queues, preliminary edge triage, both decision-ledger compilers, and artifact upload.
- Artifact ID: `16286133438`; SHA-256: `9dfb9d0d9e1f1a1408a71581845aeb9fa9e8ecf52b325e8baf0a20cce5584826`.
- The full MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 440 labels; 1,322 remain unclassified.
- The latest combined research pass adds 22 classifications: 12 suffix/final elements (`-ent`, `-atic`, `-itude`, `-fication`, `-metry`, `-scope`, `-genesis`, `-mania`, `-pathy`, `-ocracy`, `-ose`, and `-ule`) and 10 initial scientific combining forms (`adeno-`, `audio-`, `carbo-`, `cyano-`, `gluco-`, `pneumo-`, `thrombo-`, `spectro-`, `sulfo-`, and `cosmo-`). These labels account for 390 source edge records, which are prioritization counts rather than validated relationships.
- Clean classified-affix review queue: 11,156 exact edge records. Separate clean combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,475.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,343 needing sense review, 1,621 pending, and 8 likely inflectional/non-derivational. All 11,156 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage remains 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 112,003 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Graph audit remains diagnostic: 5,841 source components partitioned into 6,027 exploratory clusters, with 146 components split and 202 cross-cluster prefix edges retained for review. These are not final approved word families.
- Research branch comparison: 479 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48307306053
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.

## Verified 440-label affix milestone

- Full workflow run `48307306053` (run #471) completed successfully on 2026-12-09. Tests, syntax checks, candidate generation, affix inventory, lexical validation, graph audit/export, both review queues, and both decision-ledger validations passed.
- Artifact ID: `16286133438`; SHA-256: `9dfb9d0d9e1f1a1408a71581845aeb9fa9e8ecf52b325e8baf0a20cce5584826`.
- The full MorphyNet inventory contains 1,762 labels and 129,521 source derivational edge records. Verified form-level classifications now cover 440 labels: 270 prefix labels and 170 suffix/final-element labels. 1,322 labels remain unclassified.
- Clean classified-affix review queue: 11,156 exact edge records. Separate combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,475.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,343 requiring sense review, 1,621 pending, and 8 likely inflectional/non-derivational. All 11,156 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- This checkpoint includes the ninth suffix/compound review batch (nine labels, including -phobe, -ana, -ty, -yl, -aceous, -person, -off, -ass, and -tard), the twelfth learned/technical suffix batch (12 labels), and the seventh scientific/fantasy prefix batch (including mer-). The -ass and -tard entries carry explicit vulgar/ableist warnings, contain no illustrative examples, and remain research-only. The `-ce` and `-sies` surface labels remain unclassified pending separate analysis.
- Graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split and 202 suspicious prefix edges quarantined for review. These are diagnostic partitions, not final approved families.
- The classified-affix queue excludes 112,003 records requiring separate edge validation and 319 records already in the combining-form queue. Unclassified labels remain outside the clean queue.
- No production application, vocabulary, metadata, or curated family data was changed. No merge to `main`; all work remains isolated on `research/word-family-expansion-2026-12-09`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48307306053
- Artifact expires 2027-01-08.


## Verified 465-label affix and combining-form milestone

- Full workflow run `48308528454` (run #497) completed successfully on 2026-12-09. All workflow stages passed: source download, tests, syntax checks, candidate generation, complete affix inventory, lexical validation, graph audit, directed graph export, combining-form review queue and ledger, classified-affix queue and preliminary triage, decision-ledger validation, and artifact upload.
- Artifact ID: `16286767070`; SHA-256: `14d2cd10c72d2b1fe472bc28ef38f4e0a5d0c6f573af4abd2e872e1e33b041a7`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 465 labels; 1,297 remain unclassified.
- The latest pass added nine initial combining forms (`chondro-`, `hydroxy-`, `hypno-`, `heli-`, `copro-`, `amphi-`, `veno-`, `anarcho-`, and `robo-`) and six suffix labels (`-ane`, `-eme`, `-ista`, `-iana`, `-n't`, and `-sies`). These 15 labels account for 268 MorphyNet source edge records. The count is a workload measure, not a validation count.
- Clean classified-affix review queue: 11,189 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,508 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,363 needing sense review, 1,630 pending, and 12 likely inflectional/non-derivational. All 11,189 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 112,446 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates. These remain diagnostics, not final approved families.
- Directed graph export: 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 505 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48308528454
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 486-label affix and combining-form milestone

- Full workflow run `48309516447` (run #504) completed successfully on 2026-12-09. All workflow stages passed, including tests, source validation, graph audit, directed graph export, both review queues, preliminary triage, decision-ledger validation, and artifact upload.
- Artifact ID: `16287032856`; SHA-256: `1afddc38be73bbc0c30b2f4690d4353228a19e504ca0bf0d22c5b5cef7488e9a`.
- The full MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 486 labels; 1,276 remain unclassified.
- The latest pass adds 11 initial combining forms (`dermato-`, `sesqui-`, `ichno-`, `reno-`, `octo-`, `agri-`, `atto-`, `oro-`, `proteo-`, `vibro-`, and `temporo-`) and 11 final elements/suffix labels (`-cide`, `-ator`, `-ol`, `-phone`, `-plex`, `-mate`, `-burg`, `-ress`, `-verse`, `-ition`, and `-ce`). These 22 labels account for 400 MorphyNet source edge records. This is a workload count, not a validation count.
- Clean classified-affix review queue: 11,235 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,554 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,363 needing sense review, 1,676 pending, and 12 likely inflectional/non-derivational. All 11,235 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 112,757 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export: 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 517 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48309516447
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.

## Verified 491-label affix milestone

- Full workflow run `48309718367` completed successfully on 2026-12-09. Tests, syntax checks, candidate generation, complete affix inventory, lexical validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload passed.
- Artifact ID: `16288021949`; SHA-256: `47cb57626b289ef45503cde711718a794199c7d52d21a63edec6e963a5bba494`.
- The full MorphyNet inventory contains 1,762 labels and 129,521 source derivational edge records. Verified form-level classifications now cover 491 labels: 295 prefix labels and 196 suffix/final-element labels. 1,271 labels remain unclassified.
- Clean classified-affix review queue: 11,237 exact edge records. Separate clean combining-form queue: 319 records. Combined non-overlapping human-review workload: 11,556.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,365 requiring sense review, 1,676 pending, and 12 likely inflectional/non-derivational. All 11,237 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form queue remains 313 preliminary likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- This checkpoint includes five additional clipped/technical prefixes (`perma-`, `ur-`, `viro-`, `visuo-`, `yester-`) and eleven further prefix classifications from the scientific/historical review stream (`agri-`, `atto-`, `dermato-`, `ichno-`, `octo-`, `oro-`, `proteo-`, `reno-`, `sesqui-`, `temporo-`, `vibro-`), plus eleven suffix/compound labels (`-ator`, `-burg`, `-ce`, `-cide`, `-ition`, `-mate`, `-ol`, `-phone`, `-plex`, `-ress`, `-verse`). Together these labels account for 506 source annotations. `-ce` remains a residual surface ending rather than a productive suffix; all related edges remain unapproved.
- The new `ur-` record separates Germanic original/primal meaning from Greek urinary terminology. `perma-` and `yester-` are clipped/historical forms; `viro-` and `visuo-` are technical combining forms. The suffix additions distinguish chemical, agentive, compound, and libfix patterns. All individual edges remain subject to human review.
- Graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split and 202 suspicious prefix edges quarantined for review. 136 clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates. These are diagnostic partitions, not approved families.
- The classified-affix queue excludes 112,861 records requiring separate edge validation and 319 records already assigned to the combining-form queue. Unclassified labels remain outside the clean queue.
- No production application, vocabulary, metadata, curated family data, or offline assets were changed. No merge to `main`; all work remains isolated on `research/word-family-expansion-2026-12-09`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48309718367
- Artifact expires 2027-01-08.


## Verified 515-label affix and combining-form milestone

- Full workflow run `48310553325` (run #524) completed successfully on 2026-12-09. All stages passed, including tests, source validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload.
- Artifact ID: `16287213565`; SHA-256: `8c99d1729b786a66fb78a4537c9cb87671b509b47c8d9172c7c98bf648e0c618`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 515 labels; 1,247 remain unclassified.
- The latest pass adds 12 initial combining forms (`idio-`, `iatro-`, `iodo-`, `twi-`, `exa-`, `peta-`, `zetta-`, `leuco-`, `rhizo-`, `sclero-`, `nona-`, and `toxico-`) and seven suffix/final labels (`-nik`, `-tron`, `-one`, `-ancy`, `-ard`, `-ier`, and `-ey`). These 19 labels account for 280 MorphyNet source edge records. This is a workload count, not a validation count.
- Clean classified-affix review queue: 11,262 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,581 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,370 needing sense review, 1,696 pending, and 12 likely inflectional/non-derivational. All 11,262 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 113,208 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export: 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 532 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48310553325
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 530-label affix and combining-form milestone

- Full workflow run `48311511975` (run #533) completed successfully on 2026-12-09. All stages passed, including the full test suite, source validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload.
- Artifact ID: `16289440955`; SHA-256: `2e103346908d133c4aaaae97e57fe93af487389badd4ed32cb91ab3012835458`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 530 labels; 1,232 remain unclassified.
- The latest pass adds nine initial combining forms (`gravi-`, `glio-`, `mesio-`, `proximo-`, `tribo-`, `mito-`, `pauci-`, `sulpho-`, and `uber-`) and six final elements (`-lysis`, `-ac`, `-and`, `-gasm`, `-sicle`, and `-water`). These 15 labels account for 215 MorphyNet source edge records. This is a workload count, not a validation count.
- Clean classified-affix review queue: 11,268 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,587 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,370 needing sense review, 1,702 pending, and 12 likely inflectional/non-derivational. All 11,268 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 113,417 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export: 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 541 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48311511975
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 544-label affix and combining-form milestone

- Full workflow run `48312467067` (run #542) completed successfully on 2026-12-09. All stages passed, including tests, source validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload.
- Artifact ID: `16290096330`; SHA-256: `f2ada3480ecc43ac4d4d4fcfa63c28ec916581796b0b98c6445b3a7e530be244`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 544 labels; 1,218 remain unclassified.
- The latest pass adds 12 initial combining forms (`regio-`, `Anglo-`, `afore-`, `nether-`, `acro-`, `athero-`, `caudo-`, `gero-`, `ichthyo-`, `yotta-`, `necro-`, and `musculo-`) and two final labels (`-icide` and `-sploitation`). These 14 labels account for 197 MorphyNet source edge records. This is a workload count, not a validation count.
- Clean classified-affix review queue: 11,275 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,594 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,370 needing sense review, 1,709 pending, and 12 likely inflectional/non-derivational. All 11,275 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 113,607 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit: 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export: 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 553 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48312467067
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 560-label affix and combining-form milestone

- Full workflow run `48313465930` (run #550) completed successfully on 2026-12-09. All stages passed, including tests, pinned-source validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload.
- Artifact ID: `16288992987`; SHA-256: `23d9a52702e27d6abb997e003c95b6f3a232d63c9829a26ffdcd3dd5eb7e9cac`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 560 labels; 1,202 remain unclassified.
- The latest prefix pass adds eight technical forms: `boro-`, `dermo-`, `deutero-`, `dodeca-`, `feto-`, `lexico-`, `quinque-`, and `spatio-`. Together these labels account for 89 MorphyNet source edge records. This is a source-workload count, not a validation count.
- Clean classified-affix review queue: 11,279 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,598 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,370 needing sense review, 1,713 pending, and 12 likely inflectional/non-derivational. All 11,279 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 113,793 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit remains 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export remains 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 558 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48313465930
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 566-label affix and combining-form milestone

- Full workflow run `48314081229` (run #555) completed successfully on 2026-12-09. Tests, pinned-source validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload all passed.
- Artifact ID: `16290063783`; SHA-256: `4f446800c3dfb3517fc928e0c4b8da78069cf24444e3d911c2061ad9f97c2c91`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 566 labels; 1,196 remain unclassified.
- The fifteenth prefix pass adds six forms: `bis-`, `chemico-`, `duo-`, `medico-`, `politico-`, and `zepto-`. Together these labels account for 68 MorphyNet source edge records. This is a source-workload count, not a validation count. The review notes explicitly distinguish chemical bis-, numerical duo-, the political/medical combining forms, and the official SI zepto- value.
- Clean classified-affix review queue: 11,280 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,599 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,370 needing sense review, 1,714 pending, and 12 likely inflectional/non-derivational. All 11,280 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 113,860 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit remains 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export remains 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 563 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48314081229
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.


## Verified 570-label affix and combining-form milestone

- Full workflow run `48314635538` (run #559) completed successfully on 2026-12-09. Tests, pinned-source validation, graph audit/export, both review queues, preliminary triage, decision-ledger validation, and artifact upload all passed.
- Artifact ID: `16290233106`; SHA-256: `64fe8e9adf07330a4733bcadc6d0e992632f3e6d5ad06413a8dd474ae0b1220c`.
- The complete MorphyNet inventory remains 1,762 affix labels and 129,521 source derivational edge records. Form-level classifications now cover 570 labels; 1,192 remain unclassified.
- The twenty-first suffix pass adds four final elements: `-ino`, `-ji`, `-licious`, and `-vore`. Together these labels account for 49 MorphyNet source edge records. This is a source-workload count, not a validation count. The classifications preserve the distinct physics and diminutive senses of -ino, the South Asian honorific function of -ji, the marginal blend-splinter status of -licious, and the final combining-form sense of -vore.
- Clean classified-affix review queue: 11,280 exact edge records. Separate clean combining-form queue: 319 records. Combined human-review workload: 11,599 non-overlapping records.
- Classified-affix preliminary triage: 7,184 likely derivational candidates, 2,370 needing sense review, 1,714 pending, and 12 likely inflectional/non-derivational. All 11,280 human decisions remain pending; zero edge approvals and zero production approvals.
- Combining-form preliminary triage: 313 likely candidates and 6 needing sense review. All 319 human decisions remain pending; zero edge approvals and zero production approvals.
- The classified-affix queue excludes 113,909 source edge records requiring separate edge validation and 319 records already assigned to the separate combining-form queue. Unclassified labels remain outside the clean queue.
- Latest graph audit remains 5,841 source components partitioned into 6,027 exploratory clusters; 146 components split; 202 prefix edges quarantined from automatic component merging but retained as cross-cluster review links; 136 exploratory clusters exceed 100 words; 1,779 clusters contain multiple Boku anchor candidates.
- Directed graph export remains 138,401 POS-specific nodes and 129,735 directed source relationships. Multiple parents and cycles are preserved for review rather than forced into strict trees.
- Research branch comparison: 568 commits ahead of `main`, 0 behind. No production application, vocabulary, metadata, curated family data, or offline assets were changed; no merge to `main` was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48314635538
- Artifact expires 2027-01-08. All work remains isolated on `research/word-family-expansion-2026-12-09`.

## Verified large-scale candidate-family atlas and lookup milestone

- Full workflow run 48413541604 (run #687) completed successfully on 2026-12-09. The workflow includes the graph audit/export, boundary proposals, anchor neighborhoods, anchor-overlap audit, POS-preserving lookup index, compact/gzip output, and existing family/affix review pipelines.
- Artifact ID: 16339332747; SHA-256: f94119eff815208b6b36412e68712cf70d2c44e0212cb2523a6ddd62f3073b32; expires 2027-01-08.
- The graph still contains 138,401 POS-specific nodes and 129,735 directed source relationships. The candidate lookup indexes 138,385 lexical/ambiguous-POS records across 131,682 unique lemmas, preserving 5,755 lemmas with multiple POS-specific nodes.
- Anchor atlas: 14,155 existing-Boku anchor neighborhoods, of which 10,312 have descendants; 1,904 non-Boku source-root candidate neighborhoods; 16,059 total neighborhoods, all pending.
- The 1,904 source-root candidates include 1,044 supported by both lexical cross-check sources, 367 supported by one source, and 493 without external lexical support. Zero-incoming-edge selection is only a graph-snapshot heuristic, not an etymological root claim.
- Candidate coverage: 124,065 of 124,067 non-Boku source-attested nodes are reached from a Boku anchor or source-root candidate. The remaining two nodes, thinner#noun and thinning#noun, are preserved in an uncovered cycle/directionality queue with their known cycle edge IDs and review warnings.
- The overlap audit covers 3,803 multi-anchor clusters and 3,425 anchor pairs sharing descendants; it records 32,150 pairwise shared-descendant memberships and directional reachability. It does not merge clusters or approve families.
- The POS-preserving candidate index contains 129,157 directed candidate edges. All 129,157 resolve to graph edges and retain source provenance; zero edge or family approvals.
- Compact index: 135,694,573 bytes JSON and 13,207,134 bytes gzip (90.3% reduction). Automated integrity validation passed: all node/neighborhood/edge references resolve, source-registry references are valid, and all decisions remain pending/unapproved.
- 163 ambiguous-POS Boku anchors remain searchable in the index but have no assigned family neighborhood. POS was not guessed.
- Research branch comparison: 703 commits ahead of main, 0 behind. No application paths changed. No production app, vocabulary, metadata, curated family data, or offline assets were modified; no merge to main was performed.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/48413541604
- All work remains isolated on research/word-family-expansion-2026-12-09.


## 2026-12-10 checkpoint: evidence-linked index and expanded morphology review

- Latest successful workflow: [#727](https://github.com/Bukoooooo/Boku/actions/runs/48418471275), artifact ID `16342040919`.
- The research inventory now contains **1,762 distinct affix labels**: **622 classified** and **1,140 still unclassified**. The classified prefix, suffix, and combining-form ledgers contain 353, 235, and 37 records respectively; three labels overlap across ledgers.
- The surface-alignment audit covers **129,521 source edge records**. **3,531** remain attached to unclassified labels. Exact boundary alignment is a triage signal only, not proof of derivation. The audit reports zero inventory/source count mismatches.
- Newly documented prefix groups include SI prefixes, scientific/anatomical combining forms, technical numeric forms, assimilated Latin forms, and title/role prefixes. Newly documented suffix groups include medical, chemical, linguistic, descriptive, and blend-splinter forms. All new records retain source references and remain pending edge review.
- Candidate lookup index v3 contains **138,385 POS-tagged nodes**, **131,682 distinct lemmas**, **16,059 anchor neighborhoods**, and **129,157 indexed directed edges**. Source provenance is present for every indexed edge. It separately reports 140 ambiguous-POS Boku placeholder nodes and zero genuine Boku anchors missing neighborhoods.
- The compact index is **135,689,348 bytes** as JSON and **13,204,275 bytes** as gzip, a **90.3% reduction**. It preserves full edge validation, source registry references, shared memberships, and pending decisions.
- Family-boundary proposals remain diagnostic only. No edge or family has been approved by this work, and no learner-facing vocabulary was changed.
- The research branch remains isolated from `main`; no application/runtime paths were changed.

Next work continues with evidence-backed review of the remaining high-signal affix labels, then source-row-level edge review and family-boundary decisions. Ambiguous or unsupported forms stay pending rather than being discarded or auto-approved.


## 2026-12-10 current checkpoint: boundary review and source-base anomalies

- The 188 split-boundary proposals are all documented, but all 188 remain pending human decisions. No edge or family has been approved and no production approval exists.
- The latest successful validation before the current source-base audit additions is workflow #886 (51/51 steps, zero failures). Source-row totals: 150 exact, 4 normalized, 18 POS-enrichment review, 16 generic placeholders, zero substantive mismatches, zero unverified.
- A focused P4 review identified 19 possible source-lemma/target concatenation patterns, 16 generic prefix source placeholders, and five other exact rows needing historical/POS review. Candidate-base reconstruction is diagnostic only and never rewrites source rows.
- Independent P1 etymology review found that several initially suspicious edges are historically or technically documented. Some are direct coined forms, some are layered or contrastive, and some are contractions, loans, cognates, or incorrect immediate-base proposals. Sense and relationship type must be retained.
- The boundary classifier is being refined to separate POS evidence needing review from POS not supported by the WordNet cross-check. The new source-base audit is being added to the automated workflow and is awaiting its next CI result.
- No production application, learner-facing vocabulary, offline assets, human decision ledger, or main branch was modified. Research remains isolated on research/word-family-expansion-2026-12-09.


## 2026-12-11 research checkpoint

- Latest workflow #887 succeeded (52 reported steps completed, zero failures); artifact 16426052095.
- P2 independent etymology sample documented in `docs/P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md`. It distinguishes direct prefixation, contrastive prefix substitution, clipping/coinage, technical naming, and unresolved edges.
- P2 batch: 104 proposals, all still pending. The sample is not a complete review and has not approved or rejected any edge.
- All work remains research-only on `research/word-family-expansion-2026-12-09`; `main`, app runtime, production data, and the human decision ledger remain untouched.


## 2026-12-11 P2 follow-up

- P2 independent etymology sample expanded to 13 checked cases. Four new historical findings cover afford, begrutten, forswat, and demirep.
- These cases demonstrate historical-root, Scots participial, inflected-base, and clipping/contraction relations that should not be flattened into ordinary prefixation.
- eat → ort and dismemberment → rememberment remain unresolved. All 104 P2 proposals remain pending.


## 2026-12-11 P2 word-formation follow-up

- The independent P2 sample now documents 16 selected cases, adding chronoportation, metaverse, and astrogation.
- The new evidence distinguishes a direct coined formation (chrono- + teleportation), a lexicalized shortened compound/coinage (meta- + (uni)verse), and a blend (astro- + navigation). These must not all be represented as ordinary prefixation.
- All 104 P2 proposals remain pending. This is evidence prioritization only, not approval or rejection. Research remains isolated on the research branch; no application, production data, human decision ledger, or main branch changes were made.


## 2026-12-11 P2 historical and contrastive follow-up

- The P2 independent etymology sample now documents 20 selected cases out of 104. New entries cover postjudice, ajar, bedeen, and beword.
- Findings distinguish contrastive coinage, historical phrase formation, spelling variation through an intermediate form, and unresolved etymology. The uncertain one → bedeen analysis remains unresolved.
- All 104 P2 proposals remain pending. No source rows, approvals, rejections, family memberships, learner-facing data, production files, or main branch changes were made.


## 2026-12-11 P2 technical and blend checkpoint

- The independent P2 etymology sample now documents 23 selected cases out of 104. New findings cover unicast (uni- + broadcast), the two distinct senses/analyses of tricast (tri- + forecast versus tri- + -cast from broadcast), and agritainment (agriculture + entertainment blend).
- The tricast case is explicitly sense-dependent; its proposed forecast parent must not be generalized to the separate broadcasting sense. Agritainment is not a direct derivative of the complete word entertainment.
- All 104 P2 proposals remain pending. No source rows, approvals, rejections, family memberships, learner-facing data, production files, human decision ledger, or main branch changes were made.


## 2026-12-11 P2 technical morphology checkpoint

- The independent P2 etymology sample now documents 27 selected cases out of 104. New findings cover synaptocrine (synapto- + endocrine), polytrode (poly- + electrode), toponome (Greek place + law, not genome), and ammonioborite (a mineral name referring to ammonium and borate composition).
- The evidence distinguishes direct technical formations from independent classical-root construction and composition-based naming. No automated acceptance or rejection is made.
- All 104 P2 proposals remain pending. No source rows, approvals, rejections, family memberships, learner-facing data, production files, human decision ledger, or main branch changes were made.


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


## 2026-12-11: P3 technical and boundary verification batch 2

- Added `docs/P3_TECHNICAL_AND_BOUNDARY_VERIFICATION_BATCH_2.md`.
- Independent lexical evidence now explicitly supports `ductal → panantigen` (Wiktionary: `para- + ductal`), `epigenomic → pharmacoepigenome` (Wiktionary: `pharmaco- + epigenomic`, retaining the adjective-to-noun POS transition), and `translocon → dislocon` (Wiktionary: `dis- + translocon`, with specialist literature explaining the ERAD naming contrast).
- These findings supersede the corresponding unresolved/partial descriptions in the earlier P3 spot-check, but do not change any proposal decision or source annotation.
- No approvals, rejections, family edges, production vocabulary, application files, or `main` changes were made. All 188 boundary proposals remain pending.


## 2026-12-11 research checkpoint: MorphyNet origin provenance

- Added `docs/MORPHYNET_EXTRACTION_AND_ENRICHMENT_PROVENANCE_REVIEW.md` and logged the finding that MorphyNet derivational records can come from direct Wiktionary morphology-template extraction or cross-lingual derivational enrichment.
- The primary paper reports a 3% derivation increase for English from enrichment (25.6% across all languages). Therefore, row-level Wiktionary template evidence must not be assumed for every English TSV record.
- The next source audit must classify row origin only after evidence: direct extraction, cross-lingual enrichment candidate, source-row anomaly, or unresolved. These are provenance labels, not edge approvals.
- Current research branch remains isolated. All 188 boundary proposals remain pending; no approvals or rejections; no source-row, POS, family, learner-facing, app, or `main` changes.


## 2026-12-11 research checkpoint: five P4 counterpart formations checked

- Added `docs/MORPHYNET_P4_FIVE_COUNTERPART_FORMATION_VERIFICATION.md`.
- Five candidate target formations are independently supported: petrodollar, unisex, revamp (verb), outstrip, and forehold (nautical noun).
- Sense/POS restrictions are documented. These are not approvals and do not establish the historical source revision or exact extraction-template invocation.
- All five provenance states remain `ORIGIN_UNRESOLVED`. No raw source fields, POS, decisions, production families, app files, or `main` were changed.


## 2026-12-11 correction: MorphyNet methodology/evaluation details

- Rechecked the full 2021 paper. Derivation enrichment infers a missing language-A relation only when source, target, and affix are cognate with an attested derivation in language B; CogNet supplies the cognate links.
- English derivation coverage increase from enrichment is 3%. Manual evaluation precision was 98.9% overall and 99.5% for English, based on 1,000 records per language in five languages, half derivational. This does not validate individual anomalous rows.
- The provenance memo and research log now state these exact details. WiktConv code/version and per-row origins remain unverified.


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


## 2026-12-14: Dataset integration / MorphoSeg checkpoint

- The active priority remains dataset integration, not manual individual-family expansion.
- MorphoSeg v7 is pinned to `b09130939d0e3fa453e50e80617f9383a0e6fd29`. All three declared splits (364,153 rows total) passed hash and row-count checks.
- Boku vocabulary overlap: 8,687/10,865 forms; 2,178 absent. Curated-family overlap: 155/188 active forms across 40 groups; 33 absent.
- 9,440 Boku-matched MorphoSeg source rows are preserved as schema-valid, unreviewed segmentation assertions. No lexical derivation is inferred.
- The MorphoSeg audit found zero structurally distinct segmentation alternatives among Boku-matched forms after case normalization; 683 groups were capitalization-only.
- All findings and next steps are recorded in `docs/MORPHOSEG_BOKU_INTEGRATION_AUDIT_2026-12-14.md`. CI run `49215357358` passed. Main and production data remain unchanged.


## 2026-12-14: Fixie–MorphoSeg cross-source checkpoint

- Fixie v1.0 is pinned to public Hugging Face revision `fd619a80317b66db947ca4a2b86b62dcb657c1ea`; the downloaded 8,740-row segmentation CSV passed SHA-256 verification against the uploaded source manifest.
- Fixie/MorphoSeg word overlap: 7,566/8,740 (86.57%). 5,832 overlapping words agree on both underlying morpheme sequence and role labels; 1,174 have no MorphoSeg word match.
- Boku intersection: 2,412 words present in all three sources; 1,834 agree on both dimensions; 578 remain queued.
- Curated family intersection: 107 forms in Fixie; 73 agree on both dimensions; 34 remain in the curated-family conflict queue.
- Fixie is derived from MorphyNet, which was extracted from Wiktionary; MorphoSeg is also Wiktionary-derived. Treat agreement as correlated evidence, not independent confirmation.
- Persistent audit: `docs/FIXIE_MORPHOSEG_CROSS_SOURCE_AUDIT_2026-12-14.md`. CI run `49216074065` passed. No production import or `main` changes.


## 2026-12-14: Boku cross-source metadata-gap checkpoint

- The Boku three-source review queue contains 578 records: 563 substantive conflicts and 15 incomplete MorphoSeg role-metadata records.
- 14 records have partial role labels; one has no usable labels. These are not counted as linguistic conflicts.
- The remaining conflicts are 219 underlying-form differences despite role agreement, and 344 structural/role disagreements.
- The distinction is enforced by tests in the MorphoSeg/Fixie integration workflow. CI run `49217081582` passed.


## 2026-12-14: Curated-family conflict disposition checkpoint

- All 34 curated-family Fixie/MorphoSeg conflicts now have per-word provisional dispositions and evidence notes.
- 10 are source coverage gaps, 4 likely surface/allomorph conventions, 2 likely MorphoSeg source-form anomalies, 4 unresolved underscore encodings, and 14 segmentation-depth/prefix/inflection cases.
- Immediate English bases are distinguished from deeper historical analyses. Known and varied are treated as inflectional, not derivational; usage and variation remain unresolved as direct English derivations.
- Persistent file: `data/research/fixie_morphoseg_curated_family_review_dispositions_2026-12-14.json`.
- No production import or graph-edge approval. Overall dataset-integration progress: 66%.


## 2026-12-14: Root and mixed-token conflict evidence checkpoint

- Independent evidence reviewed 21 Boku root/mixed-token conflicts.
- Seven analyses better supported by MorphoSeg, seven by Fixie, two both-source errors (broker/brokerage), four compatible prefix allomorphs, and one unresolved designation analysis.
- Review details: `data/research/fixie_morphoseg_boku_root_mixed_review_2026-12-14.json`.
- No production import or edge approval. Overall dataset-integration progress: 67%.


## 2026-12-14: Same-count structural review checkpoint

- All 29 same-count structural cases have provisional routing labels: 12 compound/prefix, 10 Greek combining-form/deeper analysis, 3 -man compound/suffix, 3 trans- prefix role, and 1 partial metadata/allomorph case.
- Review file: `data/research/fixie_morphoseg_boku_same_count_review_2026-12-14.json`.
- No automatic import or edge approval. Overall dataset-integration progress: 70%.
