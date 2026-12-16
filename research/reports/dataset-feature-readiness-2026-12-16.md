# Dataset feature readiness assessment

Date: 2026-12-16  
Branch: `research/dataset-integration-2026-12-12`  
Scope: aggregate feature coverage and integration suitability for Boku. No raw lexical forms are included.

## Executive finding

The eight-source dataset collection has substantial potential coverage for morphology, etymology, definitions and semantic relations. It is not yet a production-ready word-family database. The candidate graph contains 4,628,037 unique edges, but every edge is supported by only one source dataset and one lineage group. No edge is independently corroborated by another dataset in the current exact-identity audit. All candidates remain unapproved.

## Feature coverage

| Boku feature area | Current source evidence | Main limitation |
|---|---|---|
| Derivational families | 184,213 derivation assertions across MorphyNet and a UniMorph derivation export | Shared lineage; unresolved CogNet non-commercial dependency; no independent exact-edge corroboration |
| Inflections | 33,545 UniMorph inflection assertions; 11,220 unique non-target endpoint forms | These are inflected forms, not automatically new dictionary lemmas; POS and feature validation still needed |
| Broad family candidates | 169,180 Linguabase target-anchored family assertions | Relation types are mixed; can include inflections and etymological relatives; upstream source rights and row-level provenance unresolved |
| Historical etymology | 330,467 Etymology-DB candidate assertions; 9,691 target words with source term IDs | Wiktionary-derived CC BY-SA data; 9,319 endpoint review items; relation labels and hierarchy must be preserved |
| Roots and affixes | Etymology-DB root/affix relations; Fixie 171 affix-sense rows; Fixie and MorphoSeg segmentation resources | Root/affix labels are not interchangeable; one Etymology-DB relation label is ambiguous; segmentation sources share Wiktionary/MorphyNet lineage |
| Morpheme segmentation | Fixie 2,871 in-scope segmentation rows; MorphoSeg 9,550; UniMorph 33,496 | Surface segmentation can lose sense or historical context; MorphoSeg role/source review remains open |
| Definitions | Linguabase 12,385 in-scope definition rows; Open English WordNet 39,984 in-scope definition senses | Linguabase duplicate keys and third-party provenance; OEWN redistribution review |
| Antonyms and associations | Linguabase semantic normalization emits 803,636 antonym, 1,419,260 association and 1,490,897 sense-association assertions | Model-derived estimates, duplicates and ambiguous sense joins; no independent corroboration |
| Synset relations | Open English WordNet 254,352 semantic relation assertions | Princeton WordNet lineage and redistribution/notice review; preserve synset/sense distinctions |
| CatVar family candidates | 12,699 in-scope candidate edges | Withheld pending OSL-1.1 external-deployment and embedded-source rights review |

## Source integration status

The pinned source-license register makes an important distinction between technical availability and release readiness:

| Dataset | Register status | Licence / principal gate |
|---|---|---|
| CatVar | Blocked | OSL-1.1 external-deployment and embedded-source rights review |
| Fixie English Morpheme Segmentation | Review required | CC BY-SA 3.0; MorphyNet/Wiktionary lineage and attribution/share-alike |
| Etymology-DB | Official snapshot acquired for research only | CC BY-SA 3.0 data; preserve attribution and share-alike |
| Linguabase | Candidate, subject to data validation | CC0 declared, but private mirror is mixed/modified (40 of 60 files match neither release or are modified), with third-party historical inputs and row-level provenance unresolved |
| MorphoSeg-English | Review required | CC BY-SA 3.0; Wiktionary lineage and separate asset provenance |
| MorphyNet | Review required | CC BY-SA 3.0 notice does not resolve the CogNet CC BY-NC-SA 4.0 derivation-enrichment dependency |
| Open English WordNet | Review required | CC BY 4.0 plus underlying Princeton WordNet terms; redistribution review |
| UniMorph | Review required | CC BY-SA 3.0; derivation-export provenance must be separated from inflection provenance |

A source marked technically available or a source file verified byte-for-byte is not thereby cleared for Boku redistribution or production use.

## Supplemental lexical-source candidates outside the eight-source mirror

Two additional sources were audited separately and are deliberately not counted as part of the pinned private eight-dataset collection.

### English Speller Database (ESDB / SCOWL)

The pinned ESDB generated US-English plain word list provides a substantial spelling-candidate pool:

| Measure | Count |
|---|---:|
| Existing Boku vocabulary baseline | 10,927 |
| Generated `en_US.txt` lines | 109,142 |
| Lowercase alphabetic/apostrophe/hyphen forms | 88,175 |
| Lowercase forms without apostrophes, hyphens retained | 79,455 |
| Existing Boku overlap | 10,015 |
| Novel lowercase spelling candidates | 69,440 |

These 69,440 forms are not approved headwords. The plain list has no POS, definition, sense, etymology or family metadata, and includes inflections, spelling variants, abbreviations and rare/technical forms. The source notice permits qualifying plain word lists subject to preservation of copyright and permission notices; use only the reviewed non-Australian plain-list output within the notice's stated boundaries. Do not assume that permission extends to the full ESDB database, affix files or other derived outputs. A future controlled test should rebuild from the pinned source commit with explicit size/dialect/category settings and preserve the exact notice.

**Disposition:** high-priority spelling-candidate source, not a direct WordCard, definition, root/affix or family source. No ESDB forms were imported.

### Simple English Dictionary mirror

The separately audited Simple English Dictionary JSON is a WordNet-derived downstream output generated through NLTK. Its repository-level MIT licence does not establish rights to relicense the embedded WordNet-derived definitions, examples, synonyms, antonyms or hypernym context. The generator does not pin the historical NLTK corpus version, and the exact Dropbox output bytes and accompanying Princeton notice have not been verified.

**Disposition:** exclude from ingestion pending exact corpus-version, output-snapshot and notice-chain verification. Do not count it as an independent definition source or independent corroboration for Open English WordNet. Princeton WordNet 3.0 is not categorically non-commercial, but its notice and citation conditions still need to be verified for the actual generated output.

### External-candidate boundary

ESDB and the Simple English Dictionary audit remain outside the private eight-source manifest and production allowlist. They must not be added to the existing coverage totals or candidate graph without a separate source registration, pinned snapshot, scoped licence review and dedicated normalization tests.

## Coverage and private mirror integrity

The latest private audit ([run 49812581381](https://github.com/Bukoooooo/Boku/actions/runs/49812581381)) inspected all 8 collections in the pinned 5.63 GiB private dataset repository: 190 files, 133 data-file inspections and zero errors. Raw source payloads were not committed or uploaded as public artifacts.

| Dataset partition | Existing Boku vocabulary covered | Coverage |
|---|---:|---:|
| CatVar | 10,514 / 10,927 | 96.22% |
| Fixie | 2,844 / 10,927 | 26.03% |
| Linguabase family | 10,927 / 10,927 | 100.00% |
| Linguabase vocabulary core | 10,829 / 10,927 | 99.10% |
| Linguabase vocabulary full | 10,927 / 10,927 | 100.00% |
| MorphoSeg current splits | 8,733 / 10,927 | 79.92% |
| MorphyNet | 10,342 / 10,927 | 94.65% |
| OEWN 2025 | 10,204 / 10,927 | 93.38% |
| UniMorph derivation | 10,342 / 10,927 | 94.65% |
| UniMorph inflection | 9,986 / 10,927 | 91.39% |
| UniMorph segmentation | 9,984 / 10,927 | 91.37% |

These figures measure overlap with existing Boku words, not new headword additions or relation quality.

- The private Linguabase mirror is mixed/modified, not a clean v1.0 or v1.1 snapshot: 8 of 60 files match v1.0, 20 match v1.1 and 40 match neither or are modified. Only 6 of 22 canonical TSV files match v1.1 by decompressed content. Its modified vocabulary and core-family files need file-level provenance before use.
- All 222,638 directed pairs in UniMorph's English derivation export occur in MorphyNet; MorphyNet has one additional pair. Treat these as non-independent exports and never add their counts together.
- UniMorph inflection and segmentation word sets overlap 99.49% (575,414 shared words). They remain distinct feature types, but not independent lexical coverage.
- Fixie's 3 mirrored data files pass exact upstream byte-identity checks.
- MorphoSeg's canonical splits also overlap: test/train share 588 words, train/validation share 546, and test/validation share 76, with identical annotation sets in each overlap. Historical `val` shares 21,828 words with current train; 20,115 of those have different annotation sets. Preserve split provenance, deduplicate exact repeats, and do not treat the overlapping splits as independent holdouts without re-partitioning.

## Etymology-DB root and affix relation inventory

The pinned Etymology-DB snapshot contains these Boku-scoped relation rows:

| Source relation label | Rows |
|---|---:|
| `has_prefix` | 26,101 |
| `has_suffix` | 26,616 |
| `has_root` | 2,925 |
| `has_affix` | 10,547 |
| `has_confix` | 3,076 |
| `has_prefix_with_root` | 84,491 |
| `group_affix_root` | 1,497 |
| `group_derived_root` | 9,483 |
| `group_related_root` | 7,932 |

These are source relation-row counts, not unique approved roots or affixes. The upstream parser uses an ambiguous `has_prefix_with_root` label for prefix-root and suffix-root parsing; the adapter deliberately preserves it verbatim and does not guess which role was intended. The `group_*` relations encode hierarchy and must remain structural group data rather than being flattened into ordinary word-to-word edges.

## Fixie and MorphoSeg segmentation reconciliation

The latest dedicated role audit completed successfully ([run 49806740818](https://github.com/Bukoooooo/Boku/actions/runs/49806740818)); the latest full control suite passed 717 tests ([run 49813602869](https://github.com/Bukoooooo/Boku/actions/runs/49813602869)). The decision validator invalidates every decision for a duplicated pair ID, and its JSON Schema validates UTC-Z timestamps correctly. The assertion-to-review-to-rights mapper, final rights-closure validators and lineage inventory validator withhold every record sharing a duplicated assertion, rights-decision, mapping, attestation, rights-scope, source or requirement identity. Malformed requirement manifests also fail closed. All JSON/JSONL intake paths in the release, package and privacy pipeline now reject duplicate object keys.

- Fixie covers 2,871 target words, with one row per word and no malformed or token-alignment mismatch rows.
- MorphoSeg contributes 9,550 target rows across 8,795 unique words. There are 685 words with multiple source rows, 81 rows with missing segment-role labels (94 missing labels), and one segment/role length mismatch.
- The sources share 2,443 target words. Of those, 1,429 have an exact surface segmentation match and 1,014 have different surface segmentations.
- Across 1,437 exact segmentation pairs, roles agree in 1,402, conflict in 20 and remain unresolved in 15.
- The aggregate word-level review queue contains 1,786 locator/hash-only items. Separately, the private pair-level decision packet contains 35 exact-surface pairs requiring role adjudication: 20 role conflicts and 15 unresolved alignments. It does not contain the 1,014 different-surface-segmentation cases, which need a separate segmentation review path. No role is resolved automatically, and no raw words or segmentation strings appear in the public aggregate report.

The private packet's pair IDs now include the exact pinned source revision and both source-row locators, so repeated identical payloads at different rows remain separately reviewable. Fixie locators are physical CSV line numbers including the header; MorphoSeg locators are one-based Parquet data-row numbers within each split. The audit aborts rather than publishing if any pair IDs collide. The intake validator also invalidates every decision for a duplicated pair ID; no role decisions have been made.

The observed role conflicts are concentrated in prefix/root and root/suffix boundaries. These need human linguistic decisions; the two sources share MorphyNet/Wiktionary lineage and therefore their agreement is not fully independent corroboration.

UniMorph adds 33,496 in-scope segmentation rows, but two source rows have malformed field counts (one two-field row and one three-field row against the expected four-field layout). The parser does not silently repair missing fields; only an extra trailing empty field is structurally safe to trim. These two malformed rows remain excluded from automatic normalization.

MorphyNet's transitive lineage has an additional blocker: the [pinned CogNet v2.0 README](https://github.com/kbatsuren/CogNet/blob/819c3aeb373ec66621a7ea6b74ff082a91d8b03a/README.md) declares CC BY-NC-SA 4.0 and says CogNet was built from wordnets and dictionaries within the UKC resource, without identifying the component resources or record-level lineage. This is in addition to the unresolved question of which CogNet release MorphyNet used. The manifest and rights register now track this as a separate requirement; it is not cleared.

A source-pin check on 2026-12-16 found that the current GitHub heads for CatVar, Etymology-DB, MorphyNet and UniMorph still matched Boku's exact pinned commits. Open English WordNet is the only checked GitHub source with a newer release requiring a separate refresh decision.

Open English WordNet has a newer core release (2026-12-11). Its published metadata reports 136,018 words, 107,535 synsets and 348,517 relations, compared with 135,969 words, 107,519 synsets and 355,064 relations for 2025. Boku's exact 2025 snapshot remains pinned. The separate 2026 file, schema and graph comparison is now documented below, but 2026 data has not been normalized into the current candidate graph. Adapter and notice migration, plus human adjudication, remain required before any refresh; do not update in place.

The OEWN 2026 comparison shows this is not merely a vocabulary-count refresh. No Boku entry keys are added or removed, so this update does not expand the current headword list. However, 250 existing terms have changed entry payloads, 1,158 have linked synset payload changes and 32 have changed synset-link sets. The directed relation graph changes by 13,485 removals and 6,938 additions; within Boku's sense graph, 42 derivation edges are removed and 16 are added. The sense-level `exemplifies` target type changes from sense to synset; all 512 shared Boku `exemplifies` source senses have changed target sets, with 10 new source senses. The 2025 `adv.all.json` layout is replaced by nine 2026 adverb-category files. The private review queues remain unadjudicated; the 2025 snapshot should not be replaced in place.

The 2025 and 2026 OEWN editions are versions of the same source lineage. Agreement between them is a version-consistency check, not independent cross-source corroboration.

**Safe OEWN 2026 migration sequence if later approved:**

1. Add a separate immutable `open_english_wordnet_2026` source pin; never overwrite the 2025 snapshot.
2. Update the loader to combine the nine 2026 adverb-category files while retaining their source provenance.
3. Type the 2026 sense-level `exemplifies` targets as synset IDs and preserve the 2026 directed relation model; do not synthesize the removed 2025 inverse sense relation.
4. Re-run schema, entry, synset and relation normalization separately, then reconcile against the 2025 outputs.
5. Resolve the private entry/synset/link-set and relation review queues, refresh attribution notices, and repeat rights and release gates before considering any public update.

**Syllabification is not included in these eight datasets.** Fixie and MorphoSeg provide morpheme segmentation, not syllable boundaries. Morpheme boundaries must not be used as syllable breaks; true syllables need a separate pronunciation or syllabification source. The bundle also contains no audio assets, so sound playback needs a separate licensed audio or speech source.

## Important distinctions for Boku's data model

1. **Derivation is not inflection.** Keep lemma-to-derived-lemma relationships separate from grammatical forms. Do not promote inflected forms to headwords without lexical and POS review.
2. **Etymology is not modern word-family membership.** Historical borrowing, cognates, doublets, compounds and derivations should retain their original relation labels and direction.
3. **Segmentation is not a family edge.** Prefix/root/suffix segments describe internal structure. They should not automatically create word-family relationships.
4. **A root label is not necessarily a historical root.** Fixie's root field describes English base forms. Etymology-DB also has structured root/affix groups that must not be flattened into ordinary word pairs.
5. **Semantic association is not synonymy.** Ranked associations, antonyms, sense associations and WordNet synset relations require separate relation types and sense scope.
6. **Definitions are not sense inventories.** Linguabase sense labels are descriptors, not full definitions. Preserve definition sources and sense identifiers separately.
7. **OEWN `exemplifies` is not derivation.** It links senses to synsets and changed target type in 2026; keep it in the semantic relation layer, never in word-family edges.
7. **Shared lineage is not independent confirmation.** Fixie, MorphyNet, MorphoSeg, UniMorph derivation exports and Wiktionary-derived etymology have dependencies that must be respected when scoring confidence.

## Candidate expansion interpretation

- UniMorph contributes 11,220 unique non-target inflection endpoint forms in the current scoped audit. This is a form-coverage measure, not 11,220 approved new lemmas.
- Etymology-DB contributes 155,998 unique non-target English endpoint forms in its separate endpoint audit, including 4,688 multiword forms. They are not approved headwords; some are historical terms, multiword expressions or relation endpoints that need editorial screening.
- Linguabase family expansion was deliberately restricted to Boku target anchors. External anchors were skipped rather than used to inflate the current dictionary vocabulary.
- The current normalization did not approve any new words or relationships.

## Recommended integration architecture

Keep separate, provenance-bearing data layers rather than a single flat family list:

- `lexical_entries`: approved headwords with POS, spelling variants and source-specific evidence.
- `inflection_forms`: lemma, inflected form, POS and morphological features.
- `derivational_relations`: typed derivation edges with direction, POS, evidence and lineage.
- `etymology_relations`: historical source/target terms, language, relation label, hierarchy and source IDs.
- `morpheme_segments`: surface form, segmentation, segment role, base form, gloss and source.
- `roots_and_affixes`: typed prefix/root/suffix entries with explicit definitions and sense/provenance.
- `definitions_and_senses`: source-specific definitions, sense labels and stable source identifiers.
- `semantic_relations`: antonym, association, sense association and synset relations, never collapsed into derivational families.

The WordCard should consume only reviewed, approved lexical records and their explicitly allowed relation types. Review-only candidates should remain outside the user-facing dictionary until their evidence, rights and editorial status are resolved.

## Review-validator safeguard

A separate audit found that the source-only family decision validator could include invalid decisions in its aggregate decision counts, and a duplicate pair could leave the first occurrence counted. The validator now pre-identifies duplicate source/pair identities and invalidates every occurrence; it increments decision counts only when the entire row passes validation. Regression tests cover valid deferrals, invalid acceptances, duplicate pairs and out-of-shortlist pairs.

The updated full control suite passed **717 tests** in [run 49813602869](https://github.com/Bukoooooo/Boku/actions/runs/49813602869). This validates the software checks only; it does not mean any human review decisions have been submitted or approved.

## Granular upstream lineage inventory

The lineage generator was tightened so identifiable components inside bundled dependency statements are split into separate review requirements. The generated register now contains **23 individual upstream requirements** and **45 separate rights/editorial review conditions** across all eight datasets. All 23 requirements remain `requires_lineage_review`; all 45 conditions remain `requires_rights_or_editorial_review`.

| Dataset | Individual upstream requirements |
|---|---:|
| CatVar | 6 |
| Etymology-DB | 1 |
| Fixie | 2 |
| Linguabase | 5 |
| MorphoSeg-English | 2 |
| MorphyNet | 3 |
| Open English WordNet | 1 |
| UniMorph | 3 |

CatVar's six named embedded materials, Linguabase's four historical inputs, and UniMorph's derivation, inflection and segmentation sources now have separate requirement IDs. Original source context is retained on each requirement. The inventory has 19 requirements with no special provenance gate, 2 requiring source-provenance evidence (CogNet's exact MorphyNet build input and MorphoSeg's separate candidate asset), and 2 requiring component enumeration (Linguabase's unmapped historical inputs and CogNet/UKC's unenumerated transitive inputs). The coverage validator refuses to treat an attestation as resolved while either gate remains open, and fails closed if a requirement's gate field is missing or unknown.

The generator's exact inventory check and dedicated dependency-coverage tests passed in [run 49814778190](https://github.com/Bukoooooo/Boku/actions/runs/49814778190): 23 inventory tests and 18 coverage tests. The full control suite passed **721 tests** in [run 49814777956](https://github.com/Bukoooooo/Boku/actions/runs/49814777956). These are software validation results, not rights clearance or human approval.

## One-to-one upstream attestation safeguard

The lineage attestation schema now requires exactly one upstream requirement ID per attestation. The coverage validator also invalidates every attestation when the same requirement is attested more than once for a dependent scope; duplicate attestations cannot be combined to imply coverage. Regression tests verify that one attestation cannot cover multiple requirements and that duplicate attestations leave the requirement uncovered.

The dedicated inventory and coverage workflow passed **22 inventory tests** and **16 coverage tests** in [run 49814220756](https://github.com/Bukoooooo/Boku/actions/runs/49814220756). The full dataset control suite passed **722 tests** in [run 49815452425](https://github.com/Bukoooooo/Boku/actions/runs/49815452425). These checks validate the fail-closed software behavior only; no human rights or lineage decisions have been made.

## Supplemental candidate registration and latest regression suite

ESDB/SCOWL and the Simple English Dictionary mirror are now recorded in the separate external-candidate register alongside BAWF and Lira Phonics. They remain outside the private eight-source manifest and production allowlist. The ESDB entry preserves the exact source and generated-output commits, plain-word-list notice scope, and aggregate 69,440 novel lowercase spelling-candidate count. The Simple English Dictionary entry explicitly separates MIT generator-code licensing from unresolved WordNet-derived data provenance and notice requirements.

The register schema and candidate-specific regression tests passed in the latest full dataset control suite: **732 tests passed** in [run 49820376281](https://github.com/Bukoooooo/Boku/actions/runs/49820376281). The reproducible ESDB audit itself completed in [run 49820228517](https://github.com/Bukoooooo/Boku/actions/runs/49820228517), verifying the pinned output Git blob and SHA-256; it reports 69,440 novel lowercase forms, 8,720 additional apostrophe-bearing novel forms held separately, 65 overlaps with existing curated family groups, and 543 candidates already carrying both POS and syllable metadata in Boku's metadata file. This is a software validation result, not rights clearance or approval of any candidate records.

## Latest private mirror coverage and structural audit

The latest metadata-only audit of the private Hugging Face mirror completed successfully ([run 49813934408](https://github.com/Bukoooooo/Boku/actions/runs/49813934408)). At pinned revision `7251b0194967b607fb8126efce2d09b7c068e7ca), it found 8 collections, 190 files and approximately 5.63 GiB. It inspected 133 data files and obtained 111 record counts, with zero inspection errors. Raw source payloads were neither committed nor uploaded as artifacts.

Coverage against the 10,927-word Boku vocabulary and 254-word curated-family set. The earlier Linguabase normalizer's 10,993 target count is the union of these sets: 10,927 vocabulary words plus 66 family-only anchors (188 of the 254 family words already occur in the vocabulary). This reconciles the two denominators:

| Dataset / feature partition | Unique words | Boku overlap | Boku coverage | Curated-family overlap |
|---|---:|---:|---:|---:|
| CatVar | 74,097 | 10,514 | 96.22% | 233 |
| CatVar prep-verb supplement | 261 | 137 | 1.25% | 0 |
| Fixie segmentation | 8,740 | 2,844 | 26.03% | 134 |
| Linguabase family | 1,414,313 | 10,927 | 100% | 254 |
| Linguabase vocabulary core | 395,225 | 10,829 | 99.10% | 244 |
| Linguabase vocabulary full | 1,927,707 | 10,927 | 100% | 254 |
| MorphoSeg current splits | 360,498 | 8,733 | 79.92% | 217 |
| MorphoSeg historical `val` | 28,388 | 426 | 3.90% | 12 |
| MorphyNet | 258,466 | 10,342 | 94.65% | 244 |
| Open English WordNet 2025 | 127,311 | 10,204 | 93.38% | 236 |
| UniMorph derivation | 258,466 | 10,342 | 94.65% | 244 |
| UniMorph inflection | 578,293 | 9,986 | 91.39% | 209 |
| UniMorph segmentation | 575,485 | 9,984 | 91.37% | 209 |

These are lexical set-coverage counts, not counts of valid relations or approved new headwords. Linguabase family coverage includes broad etymological kin and must not be interpreted as 100% derivational-family correctness. CatVar's strong vocabulary overlap does not override its OSL-1.1 and embedded-source rights block. The prep-verb supplement remains a separate non-morphological partition.

### Duplicate lineage and relation evidence

The audit found **222,638 unique directed derivation pairs** shared by MorphyNet and UniMorph. Every UniMorph derivation pair appears in MorphyNet; MorphyNet has one additional pair. This confirms the two exports are non-independent for derivation evidence. Never add their pair counts together or count them as two corroborating sources.

UniMorph inflection and segmentation word sets overlap by 575,414 words (99.49% Jaccard), so they are closely overlapping feature partitions rather than independent lexical expansions.

### MorphoSeg split leakage

The MorphoSeg mirror contains canonical `train`, `validation` and `test` partitions plus a historical `val` partition. The historical `val` shares 21,828 unique words with current train (7.39% Jaccard); 20,115 of those shared words have different annotation sets. It is not a clean holdout and must not be merged with the current validation partition.

Even the canonical partitions share word forms: train/test 588, train/validation 546, and test/validation 76. All shared words in those canonical comparisons have identical annotation sets. Any future evaluation must deduplicate or group by word across splits before treating them as independent train/test samples. Keep historical `val` separate.

### Mirror integrity scope

The pinned Open English WordNet mirror matches the official 2025-edition archive file-for-file (73/73 files); it is not the 2026 edition. The private Etymology-DB mirror contains only `wiktionary_codes.csv`; the 2023-12 relation export was separately acquired from the official upstream release for ephemeral research and was not copied into the mirror. These scope differences must remain explicit in future coverage reports.

## Readiness decision

- Research normalization: successful.
- Schema validation: successful for the current component outputs.
- Independent exact-edge corroboration: none found.
- Human linguistic review: incomplete.
- Rights and lineage clearance: incomplete.
- Production import authorization: false.

This assessment is a research design recommendation, not legal advice or approval to redistribute any source data.
