# Boku dataset feature-to-source map

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Scope: research recommendation only. This map does not approve source data or authorize production integration.

| Boku feature | Primary research source | Supporting sources | Recommended interpretation and constraints |
|---|---|---|---|
| Directed derivational relationships | MorphyNet English | UniMorph derivation reformat; Fixie; CogNet as a MorphyNet enrichment input | MorphyNet preserves base/derived direction, POS and affix type, but its 2021 generation paper says CogNet cognate pairs were used to enrich derivations. CogNet v2's paper identifies UKC/PanLex input databases and Etymological WordNet plus additional Wiktionary as direct etymological evidence; EWN itself was mined from 2013 Wiktionary, so these routes are not independent. The CogNet output evidence field classifies direct, transitive-direct or indirect evidence but does not preserve the contributing source IDs or Wiktionary revision. CogNet declares CC BY-NC-SA 4.0 while MorphyNet declares CC BY-SA 3.0. Exact snapshots, row-level enrichment and source mapping remain unresolved. UniMorph derivations and Fixie share MorphyNet lineage and inherit this provenance question; they are not independent corroboration. Keep all source partitions gated pending rights review. |
| Inflectional paradigms and forms | UniMorph English | Linguabase broad family candidates only as exploratory evidence | Use UniMorph's feature bundles and lemma/form distinction. Do not import broad Linguabase family links as inflections. |
| Surface segmentation and morpheme roles | Fixie | MorphoSeg English; UniMorph segmentation | Fixie is the practical learner-facing segmentation lexicon. Keep surface segmentation distinct from underlying/original segments. Preserve MorphoSeg multiple analyses and role conflicts; do not pick a winner by frequency. |
| Prefixes, suffixes and English base/root segments | Fixie | MorphoSeg; UniMorph segmentation | Treat Fixie's roots as English base segments, not a complete Latin/Greek etymological root dictionary. Keep affix glosses and source role labels with provenance. |
| Historical etymology and language-of-origin paths | Etymology-DB | None of the modern morphology sources should substitute for it | Preserve exact upstream relation labels, languages, IDs, direction and group hierarchy. Upstream rows are not individually validated; 9,319 endpoint/ID review items remain. Keep `has_prefix_with_root` ambiguous. |
| Sense-linked lexical relations and synsets | Open English WordNet | Linguabase senses and semantic tables | WordNet provides sense IDs, synsets, POS and typed semantic relations. The private snapshot exactly matches the official 2025 edition. Linguabase associations and antonyms are model-derived and should remain separate from WordNet's sense-linked relations. |
| Word antonyms and ranked associations | Linguabase | Open English WordNet for typed/sense-aware relation comparison | Keep antonym axis/strength and association rank as source metadata, not objective confidence. Preserve duplicate keys and ambiguous sense joins as insufficient evidence. Do not infer symmetry for associations. |
| Broad lexical family candidates | Linguabase core, target-anchor mode | CatVar only as research-only candidate clusters | Linguabase family data mixes derivation, inflection and historical relatives; keep it as untyped `family_candidate` until reviewed. Full-data comparison found core is 99.9973% contained in full, with 38 core-only pairs and 4,599,903 full-only pairs; target-anchor scope adds 91,937 full-only pairs. Core remains preferred for initial precision; full is an optional broader expansion. See `docs/LINGUABASE_FAMILY_TIER_RECONCILIATION_2026-12-13.md`. CatVar remains withheld from public export pending OSL 1.1 review. |
| Definitions and vocabulary coverage | Linguabase definitions | Open English WordNet | Preserve distinct definition rows. Multiple definitions without source sense IDs remain review-only rather than being merged or discarded. |
| Practice clues | Linguabase clue bundles | None | 60,097 core/full bundles passed schema validation, but all remain audience-review pending. Review copyright, quotation, sensitivity, age suitability and relevance before learner display. |
| Topics and category/group resources | Linguabase | None | Keep topic groups, category memberships, category-antonym groups and opposite-topic pairs as group resources. Do not convert group membership into lexical antonym, derivation or word-family edges. All 465,485 resources remain audience-review pending. |
| Existing pronunciation and syllable features | Existing Boku third-party sources | CMU Pronouncing Dictionary; pysyllables; syllpos | Preserve source-specific notices and attribution. The research branch adds the verified CMU notice; legacy rights gaps for the Simple English corpus and WordNet release mismatch remain separate. |

## Cross-source interpretation rules

1. MorphyNet, UniMorph derivation reformat and Fixie derivational segmentation share lineage. Do not count their agreement as three independent confirmations.
2. MorphoSeg and Etymology-DB also depend on Wiktionary lineage; agreement is useful but not fully independent.
3. Endpoint-form overlap is only a lead for review. It does not prove relation identity, direction, POS, sense or semantic equivalence.
4. Etymological relations, modern derivations, inflections, broad family candidates, semantic relations and group membership are different data types.
5. Schema validation and deterministic deduplication establish technical consistency, not linguistic truth, legal clearance or audience suitability.
6. Every candidate must retain source revision, file, row locator/hash, licence, attribution, lineage, POS/sense evidence and review status.

## Current implementation boundary

The normalized research graph is a typed, provenance-preserving candidate/review graph. It is not the production `word-families.json` flat-group format. A later approved presentation layer may derive learner-facing family links only from explicitly accepted typed edges. The current research branch must not merge, deploy or modify `main` without explicit authorization.


## Latest export-policy and integrated-evidence correction (2026-12-13)

The current policy is stricter than the historical wording in earlier sections of this document: CatVar is unconditionally excluded from graph JSONL **and** from candidate-form and relation-pair fingerprint arrays. The earlier `ALLOW_OSL_CATVAR_EXPORT` override was removed. Assertion/source counts may remain for research accounting, but CatVar lexical-form and relation-pair fingerprints are not emitted. Focused policy tests passed in [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547), and the post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) completed successfully. Its uploaded artifact was inspected and contains only three aggregate JSON reports, with no raw lexical forms, source payloads or hash arrays. CatVar is absent from the graph source breakdown and remains withheld pending qualified OSL 1.1 review.

Use run 49105409561 as the current integrated graph checkpoint: 4,628,037 unique edges, 3,973,513 candidate and 654,524 review-only, zero accepted/rejected. Strict typed relation-pair overlap with each general source is zero. The 89,101 endpoint-form overlap is a manual-review lead only, not evidence of relation equivalence. Any older graph counts or workflow IDs elsewhere in this document are historical snapshots, not current results.

No licence status was upgraded, no rights conclusion was made, and no distribution model was selected. The research-only boundary remains in force.


## MorphyNet derivation-enrichment dependency (2026-12-14)

The published MorphyNet generation paper documents Wiktionary extraction followed by a separate derivation-enrichment stage using CogNet cognate pairs. The paper formalizes this as inference from cognate correspondences and a derivation pattern in another language, and reports a 3% increase in English derivations. MorphyNet's README declares CC BY-SA 3.0, while the current CogNet repository declares CC BY-NC-SA 4.0. The exact CogNet release used by MorphyNet is not pinned, and the published TSV schema does not document row-level provenance identifying enriched relations. Treat MorphyNet as mixed Wiktionary-extraction/CogNet-enrichment output for rights review. Do not infer that CogNet terms necessarily apply to every row, or that they have no effect. UniMorph's derivation reformat and Fixie's derivative segmentation inherit this provenance question. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md.


## MorphoSeg source-field and public metadata reconciliation (2026-12-14)

The current Boku snapshot's official split counts match the public browndw/morphoseg-en viewer (291,315 train, 36,417 validation, 36,421 test), but the README still reports 275,836 examples and legacy split counts. The viewer schema exposes source with six values and subcategory with five values; the README describes only wiki_morph.json extraction and does not enumerate these classes. A separate morphoseg-en-source-assets repository lists morph_candidates and wiki_morph assets from a repository named morph-parser and has MIT metadata, but it is not proven that morph_candidates is included in the main MorphoSeg dataset or Boku's pinned snapshot. Do not infer rights clearance from that MIT metadata. Preserve source/subcategory fields and resolve the provenance before filtering or production use. See docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md.


## MorphoSeg source labels confirmed as Wiktionary lineage plus transformations (2026-12-14)

A metadata-only audit of the exact Boku official splits found that all six source labels begin with wiki_morph. Counts across train/validation/test: wiki_morph 341,768; wiki_morph|compound_override 970; wiki_morph|compound_override|synthetic_boundary_apostrophe 23; wiki_morph|compound_override|synthetic_boundary_hyphen 43; wiki_morph|synthetic_boundary_apostrophe 6,367; wiki_morph|synthetic_boundary_hyphen 14,982. The five subcategory values represent compound overrides and synthetic boundary apostrophe/hyphen variants; 22,385 rows (6.15%) have a non-null subcategory. Thus the six source classes are not six independent datasets. The output's preserved source metadata supports Wiktionary as the base lineage with explicit override/augmentation variants. The exact morph_candidates input hash and v7 build revision remain unconfirmed. See docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md.


## New learner-priority and acquisition feature candidates (2026-12-16)

The following psycholinguistic sources extend the earlier feature map. They are optional enrichment candidates, not lexical identity or morphology sources. Their status is research-only until exact source partitions, file-level rights, audience suitability and product-owner decisions are complete.

| Boku feature | Candidate source | Potential use | Important constraints and current status |
|---|---|---|---|
| Single-word acquisition / spelling-practice sequencing | Green et al. (2025), print AoA norms | Keep receptive-understanding AoA, human reading AoA and human writing AoA as distinct fields. Human reading/writing ratings cover 11,074 early-acquired lemmas; AI extensions include 25,079 high-prevalence ECP words and 28,054 Kuperman entries. | The direct human response source is identified by IRW as CC BY 4.0 with OSF source node ch48r. Preserve source attribution and raw/cleaning distinctions. The AI estimate files are separate components and require their own rights/provenance checks. AI estimates are not appropriate for high-stakes assessment and can diverge at individual-word level. Research candidate only. |
| General vocabulary learning-priority ranking | Wang, Brysbaert & Günther (2026), expected-utility norms | Optional human best-worst usefulness score for single words, potentially used as one input to vocabulary sequencing. | 34,893 words plus 47,987 expressions; adult monolingual native speakers from USA/UK. Research/education access is stated, but OSF file-level licence and public redistribution terms remain unverified. Keep word scores distinct from frequency, familiarity and AoA. Research/rights review. |
| Expression acquisition / phrase learning | Green et al. (2026), English MWE AoA norms | Separate future MWE layer for idioms, particle verbs, collocations and other recurring expressions. | 80,586 predicted expression AoA values grounded in human ratings for ~3,999 expressions. US sample; model predictions are not direct human means. Dashboard workbook files are identified, but exact dataset licence and bundled third-party field rights remain unresolved. Do not load into single-word WordCards. Research/rights review. |
| Expression usefulness and psycholinguistic metadata | Wang et al. (2026) expected-utility MWE subset, plus MWE AoA dashboard fields | Could support later phrase/topic learning priorities if a separate expression model is approved. | Keep utility, AoA, GPT familiarity, concreteness, valence, arousal and corpus frequency as separate variables with their own provenance/licence. No combined composite score without an explicit product decision and validation. Research-only. |

### Interpretation rules for these measures

1. **Age of acquisition is not spelling difficulty.** Receptive understanding, reading acquisition and ability to spell a word are distinct constructs. Keep separate fields and do not average them.
2. **Human ratings and model predictions must remain distinguishable.** Store method/model, training sample, validation evidence and target population alongside every predicted estimate.
3. **Usefulness is not frequency or familiarity.** A best-worst expected-utility score records perceived value of knowing an item; it is not a corpus count, objective difficulty or proof that a learner needs the item.
4. **Norms are population-dependent.** These resources primarily reflect US/UK adult native-English judgments and may not represent all learner groups or regional varieties.
5. **No psycholinguistic score creates a lexical relation.** AoA, usefulness, familiarity, frequency, concreteness and semantic centrality must never create derivational, inflectional, segmentation, synonym or antonym edges.
6. **Keep multiword expressions separate.** Do not force idioms, collocations or particle verbs into the single-word WordCard data model. Any future MWE feature requires a product-owner decision and its own schema/navigation design.
7. **No production clearance is implied.** The new rows in this map record research relevance only. Source rights, exact data-file versions, editorial fit, audience review and product approval remain independent gates.


## Linguabase v1.1: broad lexical and semantic enrichment candidate (2026-12-16)

| Boku feature | Candidate source | Potential use | Constraints and status |
|---|---|---|---|
| Vocabulary coverage and familiarity ordering | Linguabase vocabulary core/full | Compare Boku's existing word inventory against a large curated core and broader ranked English vocabulary. Familiarity score/rank may help create optional browsing or review priorities. | CC0 1.0; ~2M terms, ~400K curated core. Contains MWEs, capitalization variants, proper nouns and sensitive terms. Familiarity is not corpus frequency, CEFR, spelling difficulty or learner proficiency. Research candidate. |
| Word-family discovery | Linguabase word_families core/full | Generate candidate relatives for cross-checking against Boku's existing family database. | 358,708 core and 1,458,814 full rows; one headword plus list of relatives. Combines morphological and etymological kin, without typed relation/POS/evidence/confidence fields. v1.1 removed 288K false cognates, but source admits ongoing LLM and false-cognate error risk. Never auto-approve family edges. |
| Definitions and sense coverage | Linguabase definitions and senses | Identify missing senses or candidate short definitions for editorial review. | CC0 declaration; inspect individual fields and examples. Sense distinctions and capitalization variants must be retained. Do not replace Boku's curated definitions without quality review. |
| Antonym and semantic relations | Linguabase antonyms, category_antonyms, opposite_pairs, associations and sense_associations | Candidate semantic relations for a future word-relations feature and topic browsing. | Keep associations distinct from synonyms, antonyms and morphology. Antonym edges are axis- and sense-dependent; preserve axis and sense context. Validate each relation for learner-facing presentation. |
| Content and audience filters | Linguabase scores_labels and categories | Candidate sensitivity/content labels to help filter audience-facing vocabulary. | Source warns that profanity, slurs, sexual and otherwise sensitive terms are present. Boku needs its own audience policy and must inspect coverage/false negatives before relying on the filters. |
| Multiword expressions | Linguabase MWE entries and phrase relations | Future separate phrase/expression layer. | Do not mix entries with single-word WordCards. Keep is_mwe and n_words flags; exclude from single-word import. |

### Integration rule

Linguabase should first be evaluated as a **candidate generator and coverage comparator**, not as an authority that overrides Boku's source-evidence standard. Use the v1.1 versioned archive, record hashes and schemas, begin with core tables, and reconcile every family relation against an independent morphological/etymological source. A CC0 source can be reused, but Boku must preserve its own review status and must not collapse source claims into a single untraceable relation.
