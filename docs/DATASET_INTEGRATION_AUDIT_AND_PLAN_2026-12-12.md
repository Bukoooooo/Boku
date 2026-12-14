# Dataset integration audit and implementation plan

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Initial source audit and design specification. No external dataset records have been imported into Boku vocabulary, metadata, or learner-facing family data. No relationship has been approved.  
**Scope:** User-uploaded archive `Boku analysis.zip`, current research-branch Boku files, and the upstream documentation cited below.

## 1. Executive decision

Use the three datasets for different, non-interchangeable purposes:

1. **MorphyNet English derivational TSV:** primary candidate source for directed derivational relationships and POS transitions.
2. **Fixie English Morpheme Segmentation Lexicon:** candidate source for word segmentation, underlying morpheme forms, and affix descriptions. It is derived from MorphyNet, so it is not independent confirmation of MorphyNet edges.
3. **MorphoSeg English:** supplemental segmentation evidence and an alternate analysis source. It is not a directed derivational graph, and its upstream Wiktionary-derived source lineage must be recorded.

Do not concatenate the datasets into a single flat word-family list. Preserve source assertions separately, normalize them into a common staging model, and only then create reviewable candidate relations. A segmentation is not automatically a derivational edge. Inflection, derivation, compounding, historical/etymological segmentation, and unresolved analyses must remain distinct.

## 2. Boku baseline inspected on this branch

| Boku resource | Current baseline |
|---|---:|
| vocabulary.json | 10,865 unique entries |
| word-families.json | 40 groups |
| Unique forms across curated groups | 254 |
| Curated forms also in active vocabulary | 188 |
| Curated forms absent from active vocabulary | 66 |
| word-metadata.json | 11,422 non-source entries |
| Verified word-level morphology objects | 2 |

The current morphology annotation footprint is very small relative to the vocabulary. The existing two verified records are beautiful and beautifully. Boku's metadata already carries POS and syllable information, but the morphology objects are not yet a broad, structured morphological layer.

## 3. Dataset inventory and actual archive contents

### 3.1 MorphyNet

**Uploaded file:** `MorphyNet/eng.derivational.v1.tsv`  
**Not included in the archive:** the same upstream repository also provides `eng.inflectional.v1.tsv` (about 21.46 MB). The uploaded MorphyNet subset is derivational only; do not assume it provides a complete inflectional paradigm resource.  
**SHA-256:** `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`  
**Bytes:** 8,169,109  
**Rows:** 225,131  
**Format:** six tab-separated fields: base, derived form, base POS, derived POS, affix, affix type.

Local content audit:

- 225,131 complete six-field rows; no exact duplicate full rows.
- 222,942 distinct raw base/derived pair keys when blank-base rows are retained; excluding the 18 blank-base rows leaves 222,924 non-empty pair groups. Case-normalized matching merges some capitalization variants.
- 69,933 distinct base strings and 219,090 distinct derived strings in the pinned upstream copy; some empty/missing base values are excluded by dataframe unique counts.
- Prefix rows: 105,639. Suffix rows: 119,492.
- POS codes present: N, J, V, R, U. Rows with U at either endpoint: 1,813. The file contains 2,254 distinct affix strings.
- The current MorphyNet repository README reports 225,131 English derivational forms and 2,445 derivational morphemes. The uploaded TSV has 2,254 distinct strings in its affix column; this is not directly comparable to the README's morpheme count without clarifying whether its unit includes allomorphs or other analysis types.
- 2,189 additional rows repeat an already occurring base/derived pair. These are not exact duplicate records: some preserve alternative affix analyses or POS interpretations. Deduplicating by the pair alone would destroy source information.
- A grouped quality scan found 18 rows with a blank base, 4 self-edges (for example rider → rider), and 32 reverse-pair collisions where both directions occur.
- Among case-sensitive non-empty pair groups, 2,171 have multiple rows; 600 groups have more than one affix label and 1,609 have more than one POS path. These are analysis alternatives/conflicts to preserve and review, not rows to collapse.

The MorphyNet paper's expert evaluation sampled 1,000 entries per language (half inflectional, half derivational); it reports 98.9% overall precision and 99.5% for English. Its English derivational comparison table reports 200,365 entries, while the current repository README and TSV report 225,131 English derivational forms. Treat the paper's 99.5% as a result for its evaluated sample/version, not a guarantee for every row in the later repository snapshot. Pin the exact file revision and assess the actual rows Boku uses.

**Strengths:** directed base-to-derived relation; source and target POS; affix string; prefix/suffix type; broad coverage.

**Limitations:** no sense IDs, learner definitions, usage labels, frequency, or row-level confidence in this six-column TSV. Homographs can collapse to one spelling. Proper names, technical terms, rare/archaic forms, and unusual source-base choices require lexical review. The TSV is a candidate source, not an import-ready learner dictionary.

### 3.2 Fixie English Morpheme Segmentation Lexicon

**Uploaded files:**
- `English Morpheme Segmentation Dataset/fixie-morpheme-segmentations.csv`
- `English Morpheme Segmentation Dataset/fixie-morpheme-affixes.csv`
- `English Morpheme Segmentation Dataset/morphology-lexicon.json`

**SHA-256:**
- segmentations CSV: `b2f0f6213cd735e0472e6fb97d6bd9c89cd3d6a56ba6ab407437775a0fbdf29f`
- affixes CSV: `13ead6131452556e07eaa5babfd61625a623354d5cf87e0643efcc22007c7d31`
- compact JSON: `5666b87c2f35d8a484a5fb3b0277c2e8922a212bb3593fc643c457201790d682`

Observed contents:

- Segmentation CSV: 8,740 rows, 5 columns, 8,740 unique words, one supplied analysis per word.
- Structure counts: 7,353 two-part analyses; 1,294 three-part; 88 four-part; 4 five-part; 1 seven-part.
- Affix CSV: 171 rows representing 152 unique affix labels (73 prefixes and 79 suffixes). Repeated rows encode different senses, functions, or derivational/inflectional classes.
- Compact JSON: 3,940 morpheme-table records: 3,769 free-root records, 78 prefix records, and 93 suffix records. The affix entries comprise 159 derivational and 12 inflectional records.
- JSON word map: 8,740 segmented words; 18,280 known words without a complex analysis; 2,195 known words whose analysis is not shipped. These three sets are disjoint in the supplied file.
- The JSON schema explicitly distinguishes underlying morpheme form from surface segment, and records prefix/root/suffix type, derivational/inflectional class, boundness, gloss, POS change, and features. The supplied compact lexicon contains 3,769 root entries and 171 affix sense records; its word map, no-complex-analysis list, and withheld-analysis list together cover 29,215 distinct known spellings. The affix CSV's n_words values sum to 10,227, which is an occurrence count across affix senses, not a count of unique segmented words.
- Surface segments concatenate to the written word in the supplied analyses. The underlying form can differ from the surface spelling, for example believe → believ- before -able and abdomen → abdomin- before -al.
- The affix glosses and POS-change descriptions are authored by Fixie Tools. They are not all direct source claims from MorphyNet.

**Strengths:** useful for WordCard segmentation and affix reference; distinguishes surface spelling from underlying morpheme; explicitly labels many inflectional affixes.

**Limitations:** one supplied segmentation per word, so alternatives are not represented in this CSV. Some affix labels have multiple senses/classes. A segmentation does not prove a direct lexical relation between the whole word and every morpheme. Its derivation from MorphyNet means it must not be counted as independent corroboration of MorphyNet-derived edges. The publisher says it filters to high/medium-confidence analyses and excludes proper nouns, abbreviations, a hand blocklist, and analyses sourced only from MorphoLex-EN; this filtering does not remove the need for Boku validation.

### 3.3 MorphoSeg English

**Uploaded files:** README, `train`, `validation`, `test`, and an additional `val` Parquet file.

**Declared current Hugging Face metadata:**
- train: 291,315 rows
- validation: 36,417 rows
- test: 36,421 rows
- total: 364,153 rows

The README's prose still describes an earlier 275,836-example release (220,668 train, 27,583 val, 27,585 test), while its current YAML metadata describes the newer 364,153-row release, an increase of 88,317 examples (about 32.0%). The latest commit description identifies the current version as a v7 augmented-all-splits recipe with punctuation variants and seed 99. The three uploaded current split files are now verified against the upstream v7 Hugging Face commit: their SHA-256 values match the LFS object hashes recorded in the commit diff, and their combined size is exactly 9,340,203 bytes, matching the README frontmatter's `download_size`. The archive also contains a separate `val-00000-of-00001.parquet` file (555,527 bytes) that is not listed in the current `data_files` declarations and is not included in that download size. Treat that extra file as an orphaned/legacy artifact until its lineage and contents are verified; do not merge it into current splits.

The current README frontmatter lists these fields:
- word
- segments
- segment_roles (null type)
- segment_pos
- original_segments
- source
- subcategory

This is richer than the prose description, which only mentions word and segments. In the dataset viewer, `segment_pos` values such as Base, Prefix, and Suffix behave as segment-role labels, not grammatical POS tags for the whole word; `segment_roles` is explicitly null-typed and cannot be treated as a populated field. The dataset viewer shows examples with a single Base segment, multi-base compounds such as play + street + -s, and complex sequences of prefixes and suffixes. The viewer also shows etymological or technical forms, spelling alternations, and proper-name-like entries. This means the resource should not be assumed to contain only common, synchronically transparent English derivatives. The dataset card explicitly warns that sense context is stripped, homographs can have divergent segmentations, some entries retain historical/etymological analyses, and affix notation may be inconsistent. It also says coverage favors lexemes with richer Wiktionary documentation. The viewer's single-Base examples (hadj, wakeel, langkau, eclair) appear inconsistent with the prose claim that all examples have at least two morphemes; confirm this during row-level parsing. Other viewer examples include compound bases (play + street), interfixes (dog-s-body), technical/etymological forms (Pteridophyta), and records where one segment's role is null (melanoacanthomas). These are concrete reasons to retain source and subcategory labels and to route unusual or incomplete rows to review.

**Important inspection limitation:** the uploaded Parquet files were inventoried and checksummed, but row-level parsing could not be completed in the current runtime because no Parquet reader is installed and package installation is unavailable. The split counts and schema above are therefore taken from the current upstream dataset metadata, not independently recounted from the binary files. The archive's Parquet files must be parsed in the next technical audit before any row-level comparison or import.

SHA-256:
- train: `71da0f94b1844029f2214b364eea6294280193849076f14001fec007670e0d6f`
- validation: `d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0`
- test: `6268a6db402741ee8cef0c1e71fa29135d62eed4f827e2a424870ca0b196bf60`
- extra val: `83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb`
- README: `f237325d30aaad4d7b9ffa1549aa6e7f1c9b292d68325c52d55c4e4a0b9f9e96`

## 3.4 Cross-checks against Boku's existing morphology annotations

The Fixie segmentation CSV contains both of Boku's currently verified morphology examples:

| Word | Fixie surface segmentation | Fixie underlying morphemes | Boku morphology record |
|---|---|---|---|
| beautiful | `beauti+ful` | `beauty + -ful` | Verified suffix `ful` |
| beautifully | `beauti+ful+ly` | `beauty + -ful + -ly` | Verified suffixes `ful`, then `ly` |

This is a useful structural match: the second word preserves the adjective intermediate and the layered `-ly` suffix rather than flattening the word into a direct `beauty + -fully` analysis. Boku's existing annotations cite Cambridge Grammar, so this is a cross-source comparison, but Fixie itself remains downstream of MorphyNet and is not independent evidence for the MorphyNet relationship graph.

A material conflict also appears in the existing separate-family case:

- Fixie segments `separation` as surface `separat+ion`, underlying `separate + -ion`.
- The MorphyNet file includes a `separate → separation` candidate relation.
- Oxford's etymology traces `separation` through Old French from Latin `separatio`, from `separare`.

These statements concern different analytical dimensions. The segmentation and MorphyNet edge may represent a modern synchronic reanalysis, while the Oxford entry records the historical borrowing path. Do not collapse the two into one unqualified claim. Store the source-specific synchronic segmentation and historical etymology separately, and leave the direct modern English derivation edge pending review.

A targeted overlap check against Boku's 30-member separate family found five forms in Fixie: separated, separates, separating, separately, and separation. The first three are inflectional forms in Fixie's classification; separately is adjective-to-adverb derivation; separation is the disputed synchronic-versus-historical case above. This small slice illustrates why family membership must not be equated with derivational relation type.

Other useful Fixie examples demonstrate why surface and underlying forms must both be retained: `unbelievable` uses surface `un+believ+able` but underlying `un- + believe + -able`; `abdominal` uses surface `abdomin+al` but underlying `abdomen + -al`; `abilities` uses `able + -ity + -s`, with the final `-s` explicitly inflectional.

## 3.5 Fixie-to-MorphyNet exact overlap by affix class

A row-level comparison was possible for the 7,353 Fixie words with exactly two segments and one root plus one affix. The comparison used the underlying root, whole word, affix spelling, and prefix/suffix type against the MorphyNet TSV.

| Fixie affix class | Fixie words | Exact MorphyNet row match | No exact match |
|---|---:|---:|---:|
| Derivational | 2,358 | 2,343 (99.4%) | 15 |
| Inflectional | 4,995 | 1,134 (22.7%) | 3,861 |
| **Total** | **7,353** | **3,477 (47.3%)** | **3,876** |

The very high derivational overlap is consistent with Fixie's declared MorphyNet-derived lineage and is not independent corroboration. The 1,134 Fixie-inflectional forms that also have a MorphyNet derivational row need POS/sense review, not automatic reclassification. Examples include:

- **adapter:** Fixie labels `-er` as comparative inflection, while MorphyNet has adapt (V) → adapter (N), which suggests an agent-noun reading.
- **cleaner:** Fixie labels the `-er` reading as comparative, while MorphyNet has clean (J) → cleaner (N); comparative adjective and agent-noun senses need separation.
- **meeting:** Fixie labels `-ing` as gerund/participle, while MorphyNet has meet (V) → meeting (N).
- **abandoned:** Fixie labels `-ed` as past participle, while MorphyNet has abandon (N) → abandoned (J).
- **abiding:** Fixie labels `-ing` as participle/gerund, while MorphyNet has noun-to-adjective and noun-to-noun paths.

These cases show why the integration must preserve source POS paths and senses. A spelling can be inflectional in one use and lexicalized or derivational in another. Neither dataset's class label should overwrite the other without lexical adjudication.

The 15 Fixie derivational single-affix forms without an exact MorphyNet row match include the assimilated `in-` forms *illegal, illiterate, immature, immortal, impolite, impossible, improper, irrational, irregular, irrelevance,* and *irrelevant*, plus *embody, excellence, impress,* and *persistence*. Several are likely allomorph/orthographic alignment issues; absence of an exact string match is not evidence that the analysis is invalid. Full counts and examples are stored in `data/research/fixie_morphynet_overlap_summary_2026-12-12.json`.

## 4. Cross-dataset lineage and independence

| Dataset | Immediate source / lineage | Appropriate use | Independence rule |
|---|---|---|---|
| MorphyNet | English Wiktionary extraction and enrichment | Directed derivational candidate edges | Primary source assertion |
| Fixie lexicon | Derived from MorphyNet; Fixie-authored glosses and filters | Segmentation and affix annotation hints | Not independent confirmation of MorphyNet |
| MorphoSeg English | Wiktionary-derived morphology dataset via Zenodo DOI 10.5281/zenodo.5172856 | Alternate segmentation assertions and source/segment labels | Separate processing pipeline, but shares Wiktionary ancestry; not wholly independent lexical evidence |

The evidence system must preserve both immediate dataset provenance and upstream ancestry. A relation supported by MorphyNet and repeated in Fixie should be counted as one MorphyNet lineage plus a downstream segmentation representation, not two independent confirmations. MorphoSeg may provide a separate analysis, but its shared Wiktionary ancestry should be visible in confidence and evidence summaries.

## 5. Preliminary comparison against Boku

The pinned MorphyNet TSV was compared case-insensitively with the current research-branch Boku vocabulary and family data:

| Measure | Result |
|---|---:|
| Boku vocabulary words | 10,865 |
| Boku words appearing as a MorphyNet base or derived form | 10,294 |
| Boku vocabulary words not found in MorphyNet | 571 |
| MorphyNet edges with both endpoints in Boku vocabulary | 3,441 |
| Unique curated family forms | 254 |
| Curated family forms also found in MorphyNet | 244 |
| Unique normalized MorphyNet word pairs with both endpoints in Boku | 3,214 |
| Candidate pair groups with multiple recorded analyses | 215 |
| MorphyNet rows whose two endpoints are curated family members (any groups) | 207 |
| MorphyNet rows connecting members of the same curated group | 132 |
| Those edges with both endpoints active in Boku vocabulary | 132 |

These are coverage/matching statistics only. They do not establish that every edge is accurate, that every family form belongs in Boku, or that a source's direction is the right learner-facing derivation. The comparison uses case-insensitive exact spelling only; no stemming, spelling correction, or fuzzy matching was used. The 3,441 raw candidate rows collapse to 3,214 normalized word pairs, and 215 of those pair groups contain multiple recorded analyses (for example, different affix/POS readings for the same spelling pair). The sidecar preserves all raw rows and marks every record unreviewed. Two family forms may belong to different curated groups, so the 207 cross-family endpoint rows are not the same as the 132 rows that connect members of the same curated group.

Boku's 40 curated groups contain 254 unique forms, of which 66 are absent from active vocabulary. MorphyNet contains 244 of the 254 forms somewhere as a source or target, so the dataset can help reconcile the existing family resource. However, only 207 directed MorphyNet records connect two forms that are both in the curated family membership set. This reinforces that shared group membership and a directed derivation edge are different concepts.

The full source-quality metrics are preserved in `data/research/morphynet_source_quality_summary_2026-12-12.json`. The research branch now contains the row-preserving candidate sidecar at `data/research/morphynet_boku_candidate_edges_2026-12-12.json` and the 571-word coverage gap list at `data/research/boku_words_not_covered_by_morphynet_2026-12-12.json`. Both are research-only; every edge is unreviewed and absence from MorphyNet is not an error. The repository's existing MorphyNet pilot audit already identifies useful relations and questionable forms. Preserve that pilot and all family research notes; this dataset pivot supersedes their priority, not their evidence.

## 6. Conflicts and failure modes to handle

1. **Derivation versus inflection:** Fixie explicitly includes -s, -ed, -ing, and comparative -er inflections. These must not be inserted into a derivational lemma graph as new derivational lexemes.
2. **Segmentation versus relation:** a segmentation such as base + suffix does not automatically prove that the base word is the immediate lexical parent or that the derived spelling deserves a dictionary entry.
3. **Layered morphology:** carefully = care + -ful + -ly; the immediate parent of carefully is careful, not care. Preserve intermediate forms.
4. **Surface versus underlying spelling:** believ- + -able surfaces as believable; abdomin- + -al surfaces as abdominal. Store both forms and the spelling transformation.
5. **Multiple affix senses:** -al, -ate, -ly, -er, -y, -en, -ful, -ed, and -s can represent different functions or POS paths. Affix spelling alone is not enough to infer class.
6. **Multiple source rows per word pair:** MorphyNet's repeated pairs can carry alternative affix/POS analyses. Preserve each raw assertion.
7. **Homographs and polysemy:** a spelling-only dataset can collapse separate senses and pronunciations. Keep sense uncertainty explicit.
8. **Historical versus synchronic segmentation:** Wiktionary-derived resources may preserve etymological segments that are not transparent productive morphology for modern learners.
9. **Compounds and interfixes:** multi-base sequences are not ordinary prefix-root-suffix derivations. Store compound components and linking material separately.
10. **Lexical quality:** rare, technical, archaic, proper-name, abbreviation, and malformed-looking entries need dictionary and usage review.
11. **Version mismatch:** MorphoSeg's README frontmatter, prose, file list, and archive contents do not describe one unambiguous snapshot. Do not proceed until the split manifest is reconciled.

## 7. Existing Boku pipeline and assets to reuse

The research branch already contains substantial infrastructure that should be extended rather than replaced:

- `scripts/generate_word_families.py` parses the six-column MorphyNet derivational TSV and maps N/V/J/R to noun/verb/adjective/adverb. Other tags, including U, become unknown. It rejects malformed forms and self-links from its candidate output, and deduplicates identical relation signatures while retaining source row numbers.
- `scripts/validate_word_family_candidates.py` cross-checks candidate forms against ESDB/SCOWL and WordNet POS/sense evidence. It flags possible inflectional suffixes and POS disagreements, but it does not fully resolve homographs or prove direct derivation.
- `scripts/audit_morphynet_source_base_anomalies.py` checks suspicious source-base patterns against OEWN while preserving pending human decisions.
- `docs/DIRECTED_WORD_FAMILY_SCHEMA.md` already defines POS-specific lexical nodes, directed edge evidence, relation subtypes, explicit family boundaries, and the distinction between family membership and direct derivation.
- `data/research/family_boundary_decisions.json` is an intentionally empty human decision ledger. Keep it unchanged until a reviewer makes explicit evidence-backed decisions.

The existing generator excludes some malformed/self-link rows from its candidate output. The new raw MorphyNet audit sidecars deliberately preserve all uploaded source rows and separately flag the 18 blank-base rows and four self-edges. Future pipeline stages must retain this raw-evidence layer even when a candidate is rejected from the normalized graph.

The legacy word-family workflow has been changed to manual dispatch only so dataset research commits do not automatically restart the old broad workflow. Run #1298 was already running at the time of the direction change; the available GitHub connection has no cancellation action. Its active step is the pair-level Linguabase evidence audit, and no further manual family runs will be started.

## 8. Licensing and attribution audit

All three datasets declare or are reported under **Creative Commons Attribution-ShareAlike 3.0 (CC BY-SA 3.0)**. The licence permits commercial reuse, but requires appropriate attribution, a link to the licence, notice of modifications, preservation of relevant notices, and ShareAlike for adaptations. It also prohibits additional legal or technological restrictions that prevent recipients from exercising the licensed rights. CC BY-SA 3.0 distinguishes a collection from an adaptation: a collection of separate works is not automatically an adaptation, while an adaptation of a source must be distributed under the same or an allowed compatible ShareAlike licence. Whether Boku's proposed integrated database is a collection, adaptation, or a mixture of separately licensed components must be reviewed rather than assumed. Before distributing any combined dataset, preserve notices, cite every source, link the licence, identify modifications, and ensure each adapted component is licensed appropriately. Do not add downstream restrictions that conflict with the licence.

### Required source credits

- **MorphyNet:** Batsuren, Khuyagbaatar; Bella, Gábor; and Giunchiglia, Fausto (2021), “MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology,” Proceedings of SIGMORPHON 2021, pp. 39–48, DOI 10.18653/v1/2021.sigmorphon-1.5. Project: https://github.com/kbatsuren/MorphyNet. Source data extracted from English Wiktionary. Licence: CC BY-SA 3.0.
- **Fixie English Morpheme Segmentation Lexicon:** Fixie Tools (2026), Version 1.0, DOI 10.5281/zenodo.24264741. Credit Fixie Tools and MorphyNet (Batsuren et al., 2021), because the segmentations derive from MorphyNet. Fixie-authored affix glosses should be attributed to Fixie Tools. Licence: CC BY-SA 3.0.
- **MorphoSeg English:** Brown, David West (2025), browndw/morphoseg-en, Hugging Face dataset. Also cite the upstream Prazak et al. (2021) Wiktionary morphology segmentation dataset, Zenodo DOI 10.5281/zenodo.5172856, as instructed by the dataset card. Licence: CC BY-SA 3.0.

### Boku compatibility boundary

The Boku repository has no root LICENSE file. Its THIRD_PARTY_NOTICES.md records separate terms for other included sources, including Princeton WordNet, CMUdict, and CC BY 3.0 Google Books Ngram-derived data. A public repository does not itself establish a licence for Boku's own code or combined data. The three uploaded datasets' shared CC BY-SA 3.0 declaration does not settle how a combined Boku release should handle its other data sources. Keep the integration in a research-only sidecar and require a final licensing decision before public redistribution or deployment.

This is a source audit, not legal advice. The exact upstream Zenodo record metadata and all applicable rights should be rechecked at release time. See the official [CC BY-SA 3.0 deed](https://creativecommons.org/licenses/by-sa/3.0/deed.en) and [legal code](https://creativecommons.org/licenses/by-sa/3.0/legalcode.en).

## 9. Recommended normalized integration model

Do not replace word-families.json with a merged flat list. Extend the existing research design in `docs/DIRECTED_WORD_FAMILY_SCHEMA.md` rather than creating a competing graph model: keep lexical nodes POS-specific, keep direct directed edges separate from family membership, retain `source_evidence`, `validation`, and `review_status`, and keep explicit family boundaries in `data/research/family_boundary_decisions.json`. Create a research-only staging model with separate tables/collections:

### Lexical entries
- stable internal lexeme key
- canonical display form
- normalized lookup form
- language
- POS and POS source
- sense/definition reference when available
- Boku vocabulary membership
- learner-display eligibility and review state

### Morphological analyses
- target word/lexeme
- ordered segments
- surface segment
- underlying morpheme
- segment role (prefix, root/base, suffix, compound component, interfix, unknown)
- derivational/inflectional/etymological/compound classification
- immediate base and intermediate forms, where supported
- spelling alternation
- source assertion IDs
- analysis status and alternatives

### Relationship assertions
- source lexeme and target lexeme
- relation type (derivation, inflection, compound, variant, etymological relation, unresolved)
- source POS and target POS
- affix and affix type
- source dataset and exact source row identifier
- source revision, file hash, and source lineage
- raw source values
- review status, reviewer, and decision note

### Evidence and provenance
- dataset ID and version/revision
- file name and SHA-256
- row number or source record ID
- immediate publisher and upstream source lineage
- licence identifier and attribution text
- transformation steps and tool/script version
- whether the source is independent of other evidence already attached to the candidate

A draft JSON Schema is now stored at `schemas/dataset-morphology-source-assertion.schema.json`. It distinguishes directed relations, segmentations, and affix glosses while requiring source file hashes, record identifiers, licensing, upstream lineage, and explicit review status. This is a research staging contract, not a production schema. Preserve raw source assertions unchanged. Normalized candidate records should point back to one or more raw assertions; they must never replace them.

## 10. Deduplication and merge rules

1. Keep a raw immutable row store for each source.
2. Normalize case and Unicode only in a separate matching key. Preserve original capitalization and spelling.
3. Group likely duplicate assertions by normalized source form, target form, relation type, and POS path, but retain every original row.
4. Do not collapse rows with different affix strings, POS values, source lineages, or analyses.
5. Keep source-level assertions separate from a synthesized candidate relation.
6. Do not merge a segmentation-only assertion into a derivation edge unless a direct lexical relation is separately supported.
7. Do not convert an inflected form into a derivational lemma.
8. Do not infer immediate-base relations by skipping an attested intermediate form.
9. Treat same-spelling, different-sense candidates as unresolved until sense evidence is available.
10. Retain alternative segmentations and competing analyses in a review queue rather than choosing one silently.

## 11. Proposed validation pipeline

1. **Snapshot gate:** pin dataset revision, file hash, licence, citation, and schema.
2. **Raw parse gate:** validate file encoding, column count, types, row counts, and required fields; reject malformed rows into a parse-error report.
3. **Schema normalization:** map source-specific POS and segment-role values without discarding original tags.
4. **Lexical endpoint gate:** match exact normalized forms to Boku vocabulary; route absent words to a separate lexical-entry review queue.
5. **Relation-type gate:** separate derivation, inflection, compound, variant, and etymological segmentation.
6. **Affix alignment gate:** verify that source affix and segmentation sequence align with the surface form and underlying morpheme.
7. **Immediate-base gate:** require an explicit parent or preserve the candidate as unresolved where multiple intermediate analyses exist.
8. **Duplicate/conflict gate:** group identical assertions while preserving all raw rows; report conflicting POS, affix, direction, and segmentation analyses.
9. **Lineage gate:** prevent downstream Fixie records from counting as independent corroboration of MorphyNet.
10. **Lexical-quality gate:** flag proper names, abbreviations, rare/technical/archaic words, malformed spellings, and non-learner vocabulary.
11. **Graph gate:** test direction, orphan endpoints, cycles, alternate paths, family boundaries, and POS consistency. Cycles should be flagged for sense review, not blindly deleted.
12. **Human review gate:** only explicit decisions can promote a candidate. Uncertain relations remain quarantined.
13. **Export gate:** generate a research-only graph and reports. No production JSON migration until the complete audit passes and the user explicitly approves.
14. **Reproducibility gate:** rerun from pinned inputs and confirm stable outputs and hashes.

## 12. Immediate next work

- **Completed 2026-12-14:** Parsed all 364,153 declared MorphoSeg rows at pinned v7 revision; verified all split hashes and counts; excluded the unlisted val file.
- **Completed 2026-12-14:** Joined MorphoSeg to Boku vocabulary and 40 curated family groups; stored 9,440 schema-valid, source-attributed segmentation assertions and 33 active family coverage gaps.
- **Completed 2026-12-14:** Compared all 8,740 pinned Fixie segmentation rows against MorphoSeg. 7,566 word forms overlap; the cross-source comparison and Boku-specific review queues are persisted.
- **Completed 2026-12-14:** Built 578 Boku three-source conflict rows and a 34-item curated-family conflict queue. Shared Wiktionary/MorphyNet lineage is explicitly recorded; agreement is not treated as independent confirmation.
- **Next:** Review the 34 curated-family conflicts first, then triage the remaining 578 Boku conflicts by cause (allomorphy, spelling, segmentation depth, historical/synchronic analysis, role-label mismatch, or coverage gap).
- **Next:** Review the 33 MorphoSeg family coverage gaps and the 20 segment-role / 969 original-segment alignment mismatches; preserve raw values and do not auto-correct.
- **Completed:** Source-specific attribution and licensing manifest now records the pinned MorphoSeg revision, verified hashes, row counts and audit outputs.
- Add tests for derivation/inflection separation, surface/underlying spelling, layered derivation, duplicate pair alternatives, and unresolved analyses.

## 13. Sources

- MorphyNet repository and licence: https://github.com/kbatsuren/MorphyNet
- MorphyNet paper: https://aclanthology.org/2021.sigmorphon-1.5/
- Fixie dataset and documentation: https://ling.fixie.tools/morphology/data
- Fixie source and accuracy notes: https://ling.fixie.tools/about
- Fixie Zenodo DOI: https://doi.org/10.5281/zenodo.24264741
- MorphoSeg English dataset card: https://huggingface.co/datasets/browndw/morphoseg-en
- MorphoSeg dataset commit history: https://huggingface.co/datasets/browndw/morphoseg-en/commits/main/README.md
- Upstream Wiktionary morphology dataset: https://doi.org/10.5281/zenodo.5172856

## Decision boundary

This audit changes research direction and documents a safe integration design only. No dataset records were imported. No Boku vocabulary, POS metadata, word-family memberships, learner-facing UI, or production graph was changed. All uncertain relationships remain unapproved.
