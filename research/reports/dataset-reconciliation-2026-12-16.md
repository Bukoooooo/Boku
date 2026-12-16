# Dataset integration reconciliation report

Date: 2026-12-16  
Branch: `research/dataset-integration-2026-12-12`  
Scope: private-source normalization and aggregate-only research audit. This report contains aggregate counts only.

## Validation runs

- Linguabase semantic normalization preview: [run 49794095029](https://github.com/Bukoooooo/Boku/actions/runs/49794095029): success.
- Full relation-pair reconciliation: [run 49794095030](https://github.com/Bukoooooo/Boku/actions/runs/49794095030): success.
- Dataset integration control suite: [run 49794095007](https://github.com/Bukoooooo/Boku/actions/runs/49794095007): success.
- MorphoSeg/Fixie role audit: [run 49803151011](https://github.com/Bukoooooo/Boku/actions/runs/49803151011): success.
- Latest dataset integration control suite: [run 49815452425](https://github.com/Bukoooooo/Boku/actions/runs/49815452425): 722 tests passed.
- Granular lineage inventory and one-to-one coverage checks: [run 49814778190](https://github.com/Bukoooooo/Boku/actions/runs/49814778190): 23 inventory tests and 18 coverage tests passed.
- Granular lineage inventory and coverage checks: [run 49813602954](https://github.com/Bukoooooo/Boku/actions/runs/49813602954): success.
- Duplicate-decision safeguards and schema validation: [control suite run 49804780331](https://github.com/Bukoooooo/Boku/actions/runs/49804780331): 676 tests passed; [MorphoSeg audit run 49804815199](https://github.com/Bukoooooo/Boku/actions/runs/49804815199): success.

All normalization and reconciliation steps completed. The latest control suite ran 676 tests successfully. The private role-review validator now invalidates every decision for a duplicated pair ID, and the JSON Schema timestamp pattern accepts UTC-Z timestamps while rejecting offsets. Temporary normalized assertions, private review queues, fingerprints and row-level staging were removed before aggregate artifact upload. No production files were modified.

## Candidate graph

| Measure | Result |
|---|---:|
| Input assertions | 4,685,550 |
| Non-edge or structural assertions skipped | 18,965 |
| Edge assertions | 4,666,585 |
| Unique edges | 4,628,037 |
| Unique candidate edges | 3,973,513 |
| Unique review edges | 654,524 |
| Accepted edges | 0 |
| Rejected edges | 0 |
| Conflicts | 2,180 |
| Insufficient-evidence edges | 652,344 |
| Schema failures in component normalizers | 0 |

Unique edges by assertion kind: semantic relation 3,946,268; etymology 305,625; derivation 184,213; family candidate 158,477; inflection 33,454.

**Critical evidence limitation:** every unique edge has support from exactly one source dataset and one lineage group. There are zero candidate edges with multiple distinct lineage groups and zero edges supported by multiple dataset IDs. The current candidate graph therefore provides no independently corroborated exact edges. Candidate status is not acceptance.

## Private dataset integrity and vocabulary coverage

The latest private-source audit completed successfully in [run 49812581381](https://github.com/Bukoooooo/Boku/actions/runs/49812581381). It inspected the pinned private repository revision `7251b0194967b607fb8126efce2d09b7c068e7ca): 8 collections, 190 files, approximately 5.63 GiB, 133 data-file inspections and zero inspection errors. Raw source payloads were neither committed nor uploaded as public artifacts.

Coverage below is measured against Boku's existing 10,927-word vocabulary. It is lexical coverage, not proof that a source relation is correct or approved, and it does not mean the dataset adds that many new headwords.

| Dataset partition | Boku words covered | Coverage |
|---|---:|---:|
| CatVar | 10,514 | 96.22% |
| Fixie | 2,844 | 26.03% |
| Linguabase family | 10,927 | 100.00% |
| Linguabase vocabulary core | 10,829 | 99.10% |
| Linguabase vocabulary full | 10,927 | 100.00% |
| MorphoSeg current splits | 8,733 | 79.92% |
| MorphoNet | 10,342 | 94.65% |
| Open English WordNet 2025 | 10,204 | 93.38% |
| UniMorph derivation | 10,342 | 94.65% |
| UniMorph inflection | 9,986 | 91.39% |
| UniMorph segmentation | 9,984 | 91.37% |

Important integrity findings:

- **MorphyNet and UniMorph derivations are effectively the same relation export:** all 222,638 unique directed UniMorph derivation pairs occur in MorphyNet; MorphyNet has one additional pair. Their counts must never be added together or treated as independent corroboration.
- **UniMorph inflection and segmentation word sets overlap 99.49%** (575,414 shared words). They are distinct feature types, not independent lexical coverage.
- **Linguabase private mirror is mixed/modified, not a clean upstream snapshot:** 60 files compared, 8 match v1.0, 20 match v1.1 and 40 match neither release or are modified. Of 22 canonical TSVs compared by decompressed content, only 6 match v1.1 and 16 mismatch. File-level provenance for the private vocabulary and core-family files remains unresolved.
- **Fixie passed byte-identity checks:** all 3 mirrored data files compared match the pinned upstream commit exactly.
- **MorphoSeg splits contain repeated examples:** canonical test/train share 588 words (all 588 annotation sets identical), train/validation share 546 (all identical), and test/validation share 76 (all identical). Historical `val` shares 21,828 words with current train, but only 1,713 have identical annotation sets while 20,115 differ. Preserve split provenance, deduplicate exact repeats, and review conflicting annotations; none of these overlaps should be counted as independent evaluation evidence without re-partitioning.

The Etymology-DB relation export is not part of the private mirror coverage table because the mirror contains only `wiktionary_codes.csv`; its official relation export was acquired and audited separately. The coverage report is aggregate-only and emits no source word lists or raw records.

## Semantic normalization

The fresh Linguabase semantic preview covers 10,993 target words and reports zero schema failures.

| Assertion type | Total | Review-only |
|---|---:|---:|
| Antonym | 803,636 | 33,872 |
| Association | 1,419,260 | 223,807 |
| Sense association | 1,490,897 | 387,623 |
| Sense label | 68,033 | 13,640 |

**Linguabase provenance limitation:** these counts come from the private mirror revision `7251b0194967b607fb8126efce2d09b7c068e7ca`, not a clean v1.1 snapshot. The latest audit compared 60 files: 8 match v1.0, 20 match v1.1 and 40 match neither release or are modified. Of 22 canonical TSV files compared by decompressed content, only 6 match v1.1 and 16 mismatch. Zero schema failures validate the parsed structure only; they do not establish upstream file identity or rights. Treat these semantic counts as private-mirror observations, not official v1.1 counts, until the modified files are explained.

There are 32,264 locator/hash-only review items. Duplicate source keys, duplicate labels and ambiguous or unmatched sense joins are retained as review-only evidence; duplicate lists are not merged or selected. The corrected reason code `sense_inventory_word_key_duplicated_label_present` appears in the fresh output. No raw lexical values are included in the public artifact and no semantic assertion is approved.

## Etymology and cross-source comparison

Etymology-DB normalization produced 330,467 candidate assertions and 9,319 endpoint review items, with zero schema failures. Its source commit and file checksum were verified by the workflow.

UniMorph and Etymology-DB comparison:

- Typed relation-pair overlap: 0.
- Ordered endpoint-pair overlap: 61 (Jaccard 0.00026876).
- Unordered endpoint-pair overlap: 1,390. This is a broad manual-review lead only.
- Review-only overlap: 1 ordered endpoint pair and 34 unordered endpoint pairs.

Endpoint-form overlap between UniMorph and Etymology-DB is 745 unique normalized single-token forms. Form overlap is not relation corroboration. Relation labels, directions, POS and senses are not interchangeable.

## Duplicate payload review

The workflow detected 1,482 excess repeated source-payload records affecting 1,413 unique edges: 1,391 excess Etymology-DB records and 91 UniMorph records. A private packet containing 86 source rows across 40 sampled repeated-payload groups was checksum-verified and byte-verified. It remains `needs_review`; zero automatic decisions were made. Public output contains no lexical forms, row locators or hashes.

## Rights and release gates

The general normalization preview continues to flag these blockers:

- 184,213 derivation assertions with unresolved CogNet noncommercial lineage.
- 169,180 Linguabase family assertions with unresolved upstream rights.
- 254,352 Open English WordNet semantic relation assertions pending redistribution review.
- 12,699 CatVar family assertions withheld pending OSL-1.1 review.
- Additional source/assertion-kind allowlist exclusions and duplicate-definition issues remain in the private normalization review.

The pinned lineage register declares upstream dependencies for all eight source datasets. The key dependency cautions are:

- CatVar: embedded WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon and LDOCE material; OSL-1.1 external-deployment and embedded-source review remain blocking.
- Etymology-DB: Wiktionary-derived data; preserve data share-alike obligations separately from the Apache-licensed code.
- Fixie and MorphoSeg: Wiktionary/MorphyNet lineage; neither should be counted as independent derivation corroboration. The separate MorphoSeg `morph_candidates.json` asset remains excluded pending source-level rights and provenance.
- Linguabase: WordNet, Roget's Thesaurus, NASA Thesaurus and Library of Congress classifications are named as historical inputs, but the publisher does not map them to tables or rows. Its CC0 declaration does not clear third-party rights.
- MorphyNet: Wiktionary lineage plus CogNet derivation enrichment. The [MorphyNet paper](https://aclanthology.org/2021.sigmorphon-1.5/) reports a 3% English derivation increase from CogNet enrichment, but the exact CogNet build release and row-level enriched records are not proven. The pinned [CogNet v2.0 README](https://github.com/kbatsuren/CogNet/blob/819c3aeb373ec66621a7ea6b74ff082a91d8b03a/README.md) declares CC BY-NC-SA 4.0 and says CogNet was built from wordnets and dictionaries within the UKC resource, without naming those component resources or mapping them to records. This transitive lineage is now a separate open requirement; do not infer the affected row share from paper-era aggregate percentages.
- Open English WordNet: Princeton WordNet lineage and OEWN-specific notice/redistribution review remain required.
- UniMorph: derivation export provenance must be reviewed separately from standard inflection data.

The generated lineage register now contains 23 individual upstream requirements and 45 separate review conditions across all eight datasets. All 23 requirements remain `requires_lineage_review`, and all 45 conditions remain `requires_rights_or_editorial_review`. Individual upstream requirements are distributed as follows: CatVar 6, Etymology-DB 1, Fixie 2, Linguabase 5, MorphoSeg 2, MorphyNet 3, Open English WordNet 1 and UniMorph 3. Original source context is retained on each split requirement. Two requirements have source-provenance gates and two have component-enumeration gates; resolved attestations cannot clear those requirements until the missing source evidence is added to the inventory. The 45 conditions are distributed as follows: CatVar 9, Etymology-DB 2, Fixie 5, Linguabase 7, MorphoSeg 6, MorphyNet 9, Open English WordNet 5 and UniMorph 2. The register explicitly states that requirements are not clearance and production is not authorized. The release validator additionally requires complete gates and four distinct approvals: project owner, qualified rights reviewer, independent privacy reviewer and technical release reviewer. Its validation does not execute deployment.

**Upstream pin check (2026-12-16):** the current GitHub heads for CatVar, Etymology-DB, MorphyNet and UniMorph matched the exact commits already recorded in Boku's source manifest. No refresh was needed for those four repositories. OEWN is the exception: its official 2026 core release post-dates the pinned 2025 snapshot and is tracked separately below. No production or private-source pins were changed by this check.

**OEWN source freshness:** the official [2026 core release](https://en-word.net/downloads) was published on 2026-12-11. The official [release README at commit 91ff891](https://github.com/globalwordnet/english-wordnet/blob/91ff8911f72acbc0f48d0b3a24ccaf83d1505031/README.md) reports 2025 core at 135,969 words, 107,519 synsets and 355,064 relations, versus 2026 core at 136,018 words, 107,535 synsets and 348,517 relations. These release totals are metadata, not a record-level delta. The separate 2026 file, schema and graph comparison is documented below, but 2026 data has not been normalized into the current candidate graph. The Boku snapshot remains the exact 2025 edition. Adapter and notice migration, plus human adjudication, remain required before any refresh.

**OEWN 2026 refresh impact (separate comparison, not imported):**

- Verified official archive: 2026-edition, commit `31eff7383c1e4e23e795047ee6ffa5299cc21155`, 9,392,609 bytes, SHA-256 `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597`.
- The official archive has 81 JSON files versus 73 in the pinned 2025 mirror; 72 basenames match, but zero files are byte-identical. The 2025 `adv.all.json` is replaced by nine official 2026 adverb-category files.
- Across the full release, 3,129 shared entry payloads and 4,672 shared synset payloads differ. Official-only/private-only key counts are 56/2 for entries and 55/39 for synsets.
- In Boku's 10,927-term vocabulary, 10,204 terms have entries in both versions, with no entry-key set changes. The 2026 global increase of 49 words and 16 synsets therefore adds or removes no Boku headwords in this target set. Still, 250 terms have changed entry payloads, 1,158 have linked synset payload changes, and 32 have changed synset-link sets.
- The relation graph changes from 355,064 to 348,517 directed edges: 13,485 removed, 6,938 added, net -6,547. In the Boku-scoped graph, 100 synset edges and 1,307 sense edges are removed; 146 synset edges and 648 sense edges are added. Within the sense graph, 42 derivation edges are removed and 16 are added, so even the family-relevant OEWN relation subset needs review.
- A material schema migration is required: the sense-level `exemplifies` target changes from sense IDs in 2025 to synset IDs in 2026; the prior sense-level inverse `is_exemplified_by` is absent in the 2026 representation. In Boku's vocabulary, all 512 shared `exemplifies` source senses have changed target sets (zero identical), with 10 additional source senses in 2026. The adverb file split also requires adapter changes.
- Hash-only Boku impact queues contain 251 entry rows, 1,081 synset rows and 32 link-set rows, plus 2,201 directed relation-edge review rows (246 synset, 1,955 sense). Separate human-readable review packets are held only in the private Hugging Face repository. Public artifacts contain aggregate counts only; all review rows remain `needs_review`, and no decisions were made.

The 2025 and 2026 OEWN editions are the same source lineage; their agreement is version consistency, not independent corroboration of any edge.

The comparison and schema artifacts are [release comparison run 49811702636](https://github.com/Bukoooooo/Boku/actions/runs/49811702636), [relation graph run 49811711433](https://github.com/Bukoooooo/Boku/actions/runs/49811711433) and [schema inspection run 49811661237](https://github.com/Bukoooooo/Boku/actions/runs/49811661237). Private review queue publication succeeded in [run 49811650738](https://github.com/Bukoooooo/Boku/actions/runs/49811650738). The 2026 release is not a safe in-place refresh: retain the exact 2025 snapshot and complete schema, relation, notice and human review before considering migration.

The aggregate graph is an evidence-audit artifact, not a rights clearance decision. Licence identifiers in source assertions do not independently settle upstream provenance, compatibility or redistribution rights.

## Review-intake validator hardening

A cross-validator audit found that some decision ledgers rejected a later duplicate but still counted the first row as valid. The affected MorphoSeg, rights, general private-review and family-review validators now fail closed: every occurrence of a duplicated identity is withheld, including the first. Family decision counts are now incremented only for rows with no validation errors. The MorphoSeg pair identifier now includes pinned source revision and both source-row locators, and the audit refuses to publish a packet with duplicate pair IDs.

The assertion-to-review-to-rights mapping validator was hardened as well: every duplicate assertion ID, rights decision ID, mapping ID, or multiple-mapping assertion ID is now withheld, including the first occurrence. The final rights-closure and lineage-coverage validators now also withhold every duplicate rights-decision ID, duplicate rights scope and duplicate attestation ID, so an ambiguous first record cannot still count as a cleared scope. The lineage inventory validator also invalidates every duplicated source or requirement ID and refuses malformed inventory containers or non-string IDs. JSON loaders across the release path now reject duplicate object keys, including production authorization, private review packets, source notices, private candidate package build/inspection, public export drafting, privacy scanning, lineage inventory generation and all three OEWN 2025/2026 comparison tools; conflicting status or privacy fields can no longer be silently resolved by last-key-wins parsing. The OEWN comparison workflows were rerun successfully with the strict parser. No review decisions were created by these changes.

Validation:
- [MorphoSeg/Fixie audit with source-row-specific pair IDs](https://github.com/Bukoooooo/Boku/actions/runs/49806740818): success.
- [Latest full dataset control suite](https://github.com/Bukoooooo/Boku/actions/runs/49813602869): 717 tests passed.
- [Assertion-rights mapping tests](https://github.com/Bukoooooo/Boku/actions/runs/49806277964): success.
- [MorphyNet family queue tests](https://github.com/Bukoooooo/Boku/actions/runs/49805593901): success.

## Supplemental external-candidate source register

The external-candidate register now tracks four sources separately from the private eight-dataset mirror: BAWF, Lira Phonics, ESDB/SCOWL and the Simple English Dictionary mirror. The register schema and dedicated regression tests passed as part of the 732-test control suite ([run 49820892053](https://github.com/Bukoooooo/Boku/actions/runs/49820892053)).

- ESDB/SCOWL is a pinned plain-word-list candidate with 69,440 novel lowercase surface forms against the 10,927-word Boku baseline; a reproducible pinned audit verified the source output Git blob and SHA-256 in [run 49820228517](https://github.com/Bukoooooo/Boku/actions/runs/49820228517). It also found 8,720 novel apostrophe-bearing forms held separately, 65 overlaps with existing curated family groups, and 543 candidates already carrying both POS and syllable metadata. These are not approved headwords. Only 543 already have both POS and syllable metadata; definitions and sense records are not supplied by ESDB, and 65 candidates overlap curated family groups (only 5 of those 65 also have POS and syllable metadata). The maintainer's permission notice applies only to qualifying plain word lists and requires preservation of the copyright and permission notice.
- The Simple English Dictionary mirror remains review-only/excluded pending exact NLTK WordNet corpus-version, generated-output snapshot and Princeton notice verification. Its MIT code licence does not clear embedded WordNet-derived data or establish independent evidence relative to OEWN.
- Neither supplemental source is part of the eight-source candidate graph or private mirror coverage totals. No records were imported.

## Current release decision

- Rights clearance: incomplete.
- Human linguistic review: incomplete.
- Audience review: incomplete.
- Owner release approval: incomplete.
- Production import authorization: false.

No data should be merged into the live Boku vocabulary or family database from these candidate outputs.

## Next research actions

1. Resolve source provenance and redistribution rights per upstream lineage, starting with CogNet/MorphyNet/UniMorph derivations, Linguabase family data, and Open English WordNet.
2. Review the private repeated-payload sample and decide duplicate handling only with source-row evidence.
3. Separate potentially useful inflection, derivation, etymology, roots/affixes, definitions and semantic relations into distinct review streams.
4. Design a controlled corroboration workflow. Exact edge matches must not be called independent unless their upstream lineage is demonstrably independent.
5. Complete human linguistic and audience review before any owner release decision.
