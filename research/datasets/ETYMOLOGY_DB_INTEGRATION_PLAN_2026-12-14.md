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


## Snapshot-count discrepancy to resolve during acquisition

The upstream repository's README download section describes 4.2+ million relationships, 2.0+ million terms, and 3,300+ languages/dialects, while the repository's About metadata describes 3.8 million entries, 1.8 million terms, and 2,900 languages. The release page identifies the December 2023 snapshot as tag `2023-12` at commit `35bf42b`. Treat the published counts as approximate and inconsistent metadata, not as expected row-count assertions. The acquisition audit must calculate exact row, term, language, and relation-type counts from the pinned file itself and preserve the discrepancy in its provenance report.


## Acquisition status — blocked by upstream download access

The streaming audit implementation and synthetic tests are now in the research branch:
- \`research/datasets/audit_etymology_db.py\`
- \`research/datasets/test_audit_etymology_db.py\`
- \`.github/workflows/etymology-db-source-audit.yml\`

The workflow attempts the official README CSV share link, verifies the gzip payload, downloads the language-code map at pinned upstream commit \`35bf42b\`, and then creates an attributed English-English Boku crosswalk. The first download attempt failed because the OneDrive share API returned HTTP 401 and the short-link fallback returned HTTP 403 from the GitHub Actions runner. The CSV was therefore not acquired, and the parser has not yet been run against the real 4.2M-row source.

Do not treat the synthetic test fixture as real dataset coverage. The actual Etymology-DB relation counts, English coverage, relation-type counts, and Boku overlap remain unknown until the official CSV or Parquet file is accessible. The workflow is retained for a future retry; no third-party mirror has been substituted and no Etymology-DB rows have been imported.


## Acquisition implementation status — 2026-12-14

A dedicated GitHub Actions workflow now acquires the official `2023-12` CSV release asset from GitHub, validates the gzip signature and stream, downloads `wiktionary_codes.csv` from the pinned upstream commit, and runs the review-only English crosswalk audit. It uploads only the attributed candidate queue, aggregate audit summary, language-code map, and SHA-256 record; the 143 MB raw release asset remains in the ephemeral runner and is not committed or uploaded.

The first attempt through the README's short OneDrive share URL returned an HTML/interstitial response rather than gzip data. The workflow correctly rejected it before parsing. The acquisition workflow was then changed to use the exact official GitHub release asset URL. This is the preferred, directly versioned source path. The workflow run must pass before any source-coverage claims are added.
