# Etymology-DB integration plan — 2026-12-14

## Upstream facts

The upstream project is [droher/etymology-db](https://github.com/droher/etymology-db). Its README states:

- The downloadable relation snapshot was last generated 2023-12-05.
- It contains 4.2+ million etymological relationships connecting 2.0+ million terms across 3,300+ languages/dialects.
- It contains 31 relation types and preserves nested relationship structure.
- The project explicitly warns that records are parsed from semi-structured Wiktionary etymology templates and have not been systematically validated.
- Data is CC BY-SA 3.0; code is Apache 2.0.
- The upstream README provides separate Gzipped CSV and Parquet downloads.

The private `Gwizdo/Boku-Datasets` mirror contains only `wiktionary_codes.csv` for this collection. The official upstream GitHub release `2023-12` (tag commit `35bf42b`) also publishes `etymology.csv.gz` and `etymology.parquet` as release assets. The preferred acquisition path is the pinned GitHub release asset `https://github.com/droher/etymology-db/releases/download/2023-12/etymology.csv.gz`, with the language-code map fetched from the same upstream commit. No Etymology-DB relationship coverage is included in the completed Boku audit until the asset is downloaded, checksummed, and parsed.

## Why this source must not be imported as one generic word-family list

Etymology-DB records several distinct concepts:

- Derivational formation: `derived_from`, `has_prefix`, `has_suffix`, `has_affix`, `has_prefix_with_root`, `has_suffix_with_root`, `back-formation_from`.
- Compounding and word formation: `compound_of`, `blend_of`, `clipping_of`, `abbreviation_of`, `initialism_of`.
- Historical/etymological relations: `inherited_from`, `borrowed_from`, `learned_borrowing_from`, `semi_learned_borrowing_from`, `orthographic_borrowing_from`, `unadapted_borrowing_from`, `calque_of`, `semantic_loan_of`, `doublet_with`, `etymologically_related_to`, `cognate_of`, `named_after`, `is_onomatopoeic`.
- Structural nodes: `root`, `group_affix_root`, `group_related_root`, `group_derived_root`.

These relations are not interchangeable. In particular, borrowed forms, cognates, historical ancestors, and structural group nodes must not be presented as ordinary English derivational family members.

## Required acquisition controls

1. Obtain the official upstream CSV or Parquet export from the README's download links. Do not use an unverified third-party mirror as the authoritative source.
2. Record the upstream repository commit, dataset generation date, exact download URL, file size, SHA-256, and retrieval date.
3. Keep the original data immutable. Never commit the raw multi-million-row payload to the Boku application repository.
4. Inspect the schema and nullability before parsing. Preserve `term_id`, `related_term_id`, `lang`, `related_lang`, `reltype`, `position`, `group_tag`, `parent_tag`, and `parent_position`.
5. Normalize language names/codes using the source's language mapping, not string guesses. Restrict the first Boku comparison to English terms and English related terms; retain cross-language relations in a separate etymology view only if needed.
6. Keep derivational, inflectional, compounding, borrowing, inheritance, cognate, and structural relations in separate buckets.
7. Preserve nested groups and relation direction. Do not flatten multi-part compounds or historical chains into arbitrary pairwise word-family edges.
8. Run aggregate overlap against Boku and existing MorphyNet/CatVar/Linguabase sources. Because these resources all draw on Wiktionary or overlapping lexical resources, do not treat overlap as independent validation.
9. Keep uncertain, malformed, or unsupported relations in a review queue. No automatic vocabulary or family import.
10. Before redistribution, apply CC BY-SA 3.0 attribution and share-alike requirements to adapted data. The Apache 2.0 code license does not change the data license.

## Proposed Boku use

The first pass should create a metadata-only English relation inventory and a separate candidate queue. It should not change `vocabulary.json`, `word-families.json`, the live site, or `main`.

Candidate relations likely useful to a derivational family graph include `derived_from`, `has_prefix`, `has_suffix`, `has_affix`, `has_prefix_with_root`, `has_suffix_with_root`, and selected `back-formation_from` / `compound_of` / `blend_of` records. Every relation still requires POS, sense, direction, spelling, and provenance checks.

Historical relations such as `borrowed_from`, `inherited_from`, and `cognate_of` should remain available as etymology metadata, not silently become spelling-family links.

## Exit criteria for this source

- Exact upstream snapshot pinned and checksummed.
- License and attribution record complete.
- English-only relation counts and relation-type counts produced.
- Cross-source overlap and duplicate lineage measured.
- Structural groups preserved.
- Candidate queue generated without raw payload publication.
- Human review rules and automated tests pass.
- No production data or website changes.


## Acquisition complete — 2026-12-14

The official GitHub release asset was acquired and audited successfully. The README's OneDrive share link was not usable from the runner and returned an HTML/interstitial response, so the workflow now uses the official versioned GitHub release asset directly.

Pinned source:
- Release tag: `2023-12`
- Full upstream commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`
- Release asset URL: `https://github.com/droher/etymology-db/releases/download/2023-12/etymology.csv.gz`
- Size: 143,436,769 bytes
- SHA-256: `e36eba331b73075fd74c8281b96eb3b31bebc510dad091ddeb815453a49d594d`
- Data license: CC BY-SA 3.0

Measured snapshot:
- 4,222,599 relation rows; 0 malformed rows.
- 30 relation types present in the actual export (the README describes 31).
- 2,212 distinct language-name values in the term-language column.
- 926,694 English term rows and 360,838 unique English term surfaces.
- 615,503 English-English relation rows and 311,123 English cross-language relation rows.
- 9,691 unique English term surfaces overlap Boku vocabulary or curated family words.
- 221,558 review-only candidate relation rows and 161,604 unique candidate term surfaces.

The source's `lang` and `related_lang` columns contain language names, not just ISO codes. The audit now supports both names and the pinned language-code mapping. The README's 4.2+ million relation description is consistent with the measured 4,222,599 rows; the repository About metadata's smaller 3.8 million figure is not the measured count for this release.

## Relation classification and MorphyNet comparison

The review queue separates:
- Lexeme derivation: `has_prefix_with_root`, `has_suffix_with_root`, and `back-formation_from`.
- Affix-component edges: `has_prefix`, `has_suffix`, `has_confix`, and `has_affix`. These link words to affixes/bound forms, not necessarily lexical base words.
- Word formation: compounds, blends, clippings, abbreviations, and initialisms.
- Ambiguous `derived_from`.
- Historical/semantic relations such as borrowing, inheritance, cognates, doublets, and semantic loans.
- Structural nodes remain separate and are not candidate lexical words.

The pinned MorphyNet comparison uses normalized undirected lexical pairs:
- MorphyNet: 222,603 unique undirected pairs.
- Etymology-DB lexeme-derivation: 211,663 pairs; 195,244 shared (92.24%), 16,419 Etymology-DB-only, and 27,359 MorphyNet-only.
- Etymology-DB word formation: 63,966 pairs; 1,091 shared (1.71%).
- Ambiguous `derived_from`: 129 pairs; 0 shared.
- All comparable Etymology-DB lexical pairs: 275,573; 196,194 shared (71.19%).
- Affix-component edges: 280,558 unique edges, excluded from lexical-pair comparison.

Both sources derive from Wiktionary. Their overlap measures redundancy and coverage, not independent corroboration or proof of a valid derivational family. The high overlap is a warning not to count Etymology-DB and MorphyNet as two independent votes. The 16,419 source-only lexeme-derivation pairs remain research leads, not approved additions.

The full audit and comparison passed in [workflow #27](https://github.com/Bukoooooo/Boku/actions/runs/49203942683). The artifact (ID `16713477323`, SHA-256 `d7edb8294cc0e433073fbf24f1939f6ae541a74d85df03c6ec20813c37b6c1bc`) contains the metadata-only candidate queue, summary, language-code map, checksum, and MorphyNet comparison. The raw release asset is not committed or uploaded.

## Remaining work and safety boundary

1. Build a source-aware candidate shortlist from the lexeme-derivation category, with the exact relation type and anchor-family membership retained.
2. Reconcile the 16,419 Etymology-DB-only pairs and 27,359 MorphyNet-only pairs as source-difference queues, not independent evidence.
3. Review candidate POS, senses, spelling, direction, lexicalization, and learner suitability before proposing any family change.
4. Keep word formation, affix components, ambiguous `derived_from`, and historical/semantic etymology separate from ordinary derivational families.
5. Preserve CC BY-SA 3.0 attribution and share-alike obligations for any adapted/redistributed data.

The workflow and tests are in `.github/workflows/etymology-db-acquisition-audit.yml`, `research/datasets/audit_etymology_db.py`, `research/datasets/compare_etymology_morphynet_pairs.py`, and their tests. Automatic import remains disabled. No production vocabulary, family data, website, or `main` changes were made.


## Current workflow ownership and verification

The canonical acquisition/reconciliation workflow is `.github/workflows/etymology-db-acquisition-audit.yml`. It already performs the official release download, obtains the language map from the same pinned upstream commit, audits the full snapshot, compares lexical relation pairs with MorphyNet, builds Boku-anchored source-difference queues, and cross-checks a compact curated-family shortlist against Open English WordNet.

A redundant simplified workflow was briefly added during a later continuation and then removed to avoid duplicate downloads and duplicate audit runs. The canonical workflow remains the only Etymology-DB acquisition workflow. Its successful run [49206938176](https://github.com/Bukoooooo/Boku/actions/runs/49206938176) produced artifact ID `16715013331` (SHA-256 `151432392cfa32cc7dc3fb4b07d7794378e951d728a3b37303f0dfe726c0f5fd`). The refreshed run completed successfully after the subsequent candidate-ranking quality-control changes. Later successful runs also completed the focused top-32 pack and Linguabase familiarity enrichment; see the results below.

The 238-row compact source-only family review list contains 21 strongest direct-relation-plus-full-POS leads (11 direct anchor-pair matches, 10 family-base matches), 11 partial-POS relation leads (2 anchor-pair and 9 family-base), 36 headword-and-full-POS-only leads, 14 partial-POS headword-only leads, 3 headword/POS mismatches, 4 headword rows without comparable POS, 2 direct-relation rows with POS mismatch or unavailable evidence, and 147 rows without an OEWN headword or relation match. These are ranked review leads only. Etymology-DB itself supplies no candidate POS, so its four OEWN-attested rows still lack comparable POS or direct OEWN derivation-pair evidence.

The source-only comparison yields 16,419 Etymology-DB-only lexeme-derivation pairs and 27,359 MorphyNet-only pairs within the compared lexeme-derivation category. Both are Wiktionary-derived. "Source-only" means absent from the other normalized source pair set, not independently verified or automatically suitable for Boku.

No raw source archive is committed or uploaded. Candidate queues and artifacts remain research-only; automatic import is disabled, and no production vocabulary, family data, website, or `main` changes were made.


## OEWN synset-gloss evidence enrichment — 2026-12-14

The source-only family-review pipeline now downloads both OEWN entry shards and the companion noun/verb/adjective/adverb synset shards. The evidence extractor joins entry-sense `synset` IDs to synset gloss records, preserving POS, sense ID, synset ID, derivation targets, and up to three definitions per sense. It falls back to inline entry glosses when present. The workflow verifies that synset shards exist before extraction.

Verified in [workflow #49207843911](https://github.com/Bukoooooo/Boku/actions/runs/49207843911), successful:
- 45 synset files inspected.
- 107,519 synsets with gloss or example metadata available in the pinned mirror.
- 3,473 candidate/anchor/family-base sense records with definitions in the 238-row review packet.
- 91 review rows with candidate-side definitions.
- All 238 review rows have at least one definition among candidate, matched anchor, or curated family base.
- No examples were present in the selected sense/synset records.

This corrects a limitation in the earlier evidence packet, which had 0 definitions because only entry shards were downloaded. The new packet is still contextual evidence, not sense identity proof or derivational approval. OEWN and Princeton WordNet attribution remains required.

Latest artifact: ID `16715572121`, 19.1 MB, SHA-256 `62a364d2d42557314eef61bbc6f8e4804f0fbfc27978d94d8679a5fb01e5da71`, expires 2026-12-28. It includes the full attributed review queues and the enriched `source-only-family-review-evidence-packet.csv`. No raw Etymology-DB archive is included.


## Hyphenated-compound queue correction — 2026-12-14

A review of the first 238-row compact shortlist found that hyphenated expressions such as `know-it-all`, `co-responsibility`, and `write-off` had been treated as ordinary single-token candidates. This was unsafe for a shortlist explicitly intended for single-word derivational family links.

The source adapters now distinguish:
- `single_token`
- `multiword` (whitespace-separated)
- `hyphenated_compound` (internal hyphen or common Unicode hyphen/dash)
- `affix_or_bound_form`

Both Etymology-DB and MorphyNet hyphenated candidates are preserved in their full queues but assigned `manual_hyphenated_compound_review` priority and excluded from the compact single-token family-review template. Leading/trailing bound forms remain separately classified.

Verified by successful [workflow #49208625835](https://github.com/Bukoooooo/Boku/actions/runs/49208625835):
- Etymology-DB-only pair queue: 4,529 pairs, including 201 hyphenated pairs in manual review.
- MorphyNet-only pair queue: 11,058 pairs, including 427 hyphenated pairs in manual review.
- Compact shortlist reduced from 238 to 221 rows: 65 Etymology-DB and 156 MorphyNet.
- 5 Etymology-DB and 12 MorphyNet hyphenated rows were removed from the compact list; none of the 21 strongest direct-relation/full-POS leads were affected.
- The OEWN-ranked evidence packet now covers 221 rows; 86 rows have candidate-side definitions, all 221 have at least one candidate/anchor/family-base definition, and 3,183 sense records carry definitions.

The full test suite for the Etymology-DB pipeline passed, and the separate MorphyNet family-queue tests passed. The workflow artifact is ID `16715058662`, SHA-256 `cebddc0561bd749ba10fea23d7a0a95fa87879a7d52f155a1bc59a56ec228cb8`, expires 2026-12-28.

This is a review-quality safeguard, not a linguistic rejection. Hyphenated forms may be legitimate lexical items, but they need separate compound/orthographic review before they can be linked as ordinary derivational family members.


## OEWN adjective POS equivalence correction — 2026-12-14

A second POS audit found that MorphyNet's `J` category was mapped to the set `{a, s}` and the previous comparison incorrectly required both OEWN labels to be present. In OEWN, `a` (adjective) and `s` (satellite adjective) are alternative realizations of the adjective category. The comparison now treats each source POS category as satisfied when any valid OEWN equivalent is present; additional OEWN POS values do not invalidate a match. If a candidate has multiple source POS categories, each category still needs at least one corresponding OEWN POS.

The shared helper is used by both candidate ranking and source-only OEWN cross-checking, and by the curated-family group index. Regression tests cover `J` with `a`, `J` with `s`, mixed `J;N`, and genuinely partial `J;N` evidence. The Etymology audit workflow now also runs the shared ranking-helper tests.

Verified in successful [workflow #49209382437](https://github.com/Bukoooooo/Boku/actions/runs/49209382437):
- Compact review rows: 221.
- Direct OEWN relation plus full POS: 32 rows (19 family-base links, 13 anchor-pair links), up from 21.
- The 11 former partial-POS relation leads are now full matches.
- 77 MorphyNet rows have a full POS match overall; 1 row remains partial because source POS is `N;V` while OEWN only attests `N`.
- The source-only POS status counts are 77 full matches, 1 partial, 5 mismatches, 135 no OEWN headwords, and 3 not-comparable Etymology-DB rows.

The remaining partial row is `believing`; it is not promoted into the 32 relation/full-POS set. The correction changes evidence classification only, not source relation records or production vocabulary.


## Focused top-32 human-review pack — 2026-12-14

A separate builder now extracts only rows in the two strongest OEWN evidence bands:
- `anchor_pair_relation_and_pos_match`
- `family_base_relation_and_pos_match`

The builder validates that each row has a direct OEWN relation either to its known anchor or to its curated family base, and a full POS match. This distinction matters: `succession` and `successive` have direct family-base relation evidence even though the OEWN candidate/anchor pair field is not set. The summary reports the two priority bands separately from overlapping relation-evidence counts.

The latest successful [workflow #49210450269](https://github.com/Bukoooooo/Boku/actions/runs/49210450269) produced:
- 32 focused review rows, all MorphyNet-derived.
- 13 anchor-pair priority rows and 19 family-base priority rows.
- 30 rows also have a direct candidate/anchor relation; 19 have direct family-base relation evidence.
- 23 unique curated family bases represented.
- 32/32 have full POS matches and direct OEWN relation evidence.
- 0 review decisions filled; automatic import remains disabled.

The CSV retains candidate, anchor, family base, POS, relation, source attribution, OEWN synset gloss context, and blank human decision fields. It is a review template, not an accepted family patch.

Artifact ID `16716077739`, 19.2 MB, SHA-256 `e2b3f7164a7a27c47365a807eed51496e854a577f0d863f68656b66a7d595323`, expires 2026-12-28. The focused file is `top-oewn-family-review-pack.csv`.


## Linguabase familiarity enrichment — 2026-12-14

The full 221-row OEWN sense-evidence packet is now enriched with Linguabase vocabulary-core v1.1 metadata from the pinned mirror revision. The enrichment preserves candidate spelling and adds core presence, familiarity score/rank, MWE flag, word count, and CC0 attribution. It does not change relation priority or any review decision.

Verified by successful [workflow #49211000818](https://github.com/Bukoooooo/Boku/actions/runs/49211000818):
- 221 review rows enriched, 216 unique candidate words.
- 96 unique candidate words present in Linguabase core.
- 100 review rows have at least one candidate core match; 121 do not.
- Etymology-DB: 7/65 rows match core.
- MorphyNet: 93/156 rows match core.
- Focused top-32 pack: 30/32 rows match core; `acceptation` and `informatory` do not.

The Etymology-DB core matches include `counteractive`, `inactivate`, `differential`, `interactivity`, `comfortability`, `diff`, and `macromanagement`. This illustrates why the signal is weak: a core hit can be an abbreviation or a rare/specialized form. Core presence is not proof of standardness, derivation, POS, sense, or learner suitability; non-match is not rejection.

The latest artifact is ID `16716786465`, 19.3 MB, SHA-256 `8f12ad6d54563f6c69d081ef251df51d01e077a97f0247c78d52588ae8f4be6f`, expires 2026-12-28. It includes `source-only-family-review-evidence-with-linguabase.csv` and the focused `top-oewn-family-review-pack.csv`. All review decisions remain blank; automatic import is disabled.

The 65 Etymology-DB-only curated-family leads are summarized in [docs/ETYMOLOGY_DB_ONLY_FAMILY_LEADS_TRIAGE_2026-12-14.md](../../docs/ETYMOLOGY_DB_ONLY_FAMILY_LEADS_TRIAGE_2026-12-14.md). Seven have Linguabase-core matches, three have OEWN headwords, and none have a direct OEWN derivation-pair match. Their POS remains unverified because Etymology-DB supplies no POS; they remain deferred and are not in the focused top-32 pack.
