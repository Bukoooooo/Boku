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

### 2. CatVar via Universal Derivations (valuable secondary candidate)

Project: https://ufal.mff.cuni.cz/universal-derivations
UDer 1.1 reports the English CatVar resource at 82,675 lexemes, 24,628 relations, and 58,047 families. The listed license is OSL-1.1.

CatVar may add derivational variants and family links not covered by MorphyNet. Before use, inspect the actual CatVar license text, data fields, relation semantics, and redistribution compatibility. Do not assume OSL-1.1 is equivalent to a Creative Commons license.

### 3. BAWF British and American Word Families Project (large candidate, pending license clarification)

Project: https://cgg-projects.github.io/BAWF_V2/ (newer site; V1 remains documented in the associated 2026 paper).
The site describes curated and full word-family datasets, compound data, roots, affixes, frequency and familiarity measures, and downloadable compressed CSV files. It describes the project as open/Creative Commons, but the inspected landing page does not identify a precise Creative Commons license version or provide enough detail to establish redistribution conditions.

The site also warns that AI-informed morphology may contain errors. Treat it as a candidate for discovery, comparison, and validation, not an unquestioned gold standard. Obtain the exact license and inspect the dataset documentation before copying any data into Boku.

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
- [ ] Inspect CatVar's data and OSL-1.1 terms.
- [ ] Resolve BAWF's exact dataset license and download metadata.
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
