# Open English WordNet 2026 release evaluation

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Status: upgrade evaluation only; no source replacement or production approval.

## Executive finding

Boku currently pins the exact Open English WordNet 2025 core archive. The upstream project released a new 2026 edition on 2026-12-11, one day before the Boku private snapshot date. The 2026 core has slightly more words and synsets but materially fewer relations than 2025. It is a candidate for a future research update, not an automatic replacement.

## Core edition comparison

| Metric | 2025 core | 2026 core | Change |
|---|---:|---:|---:|
| Words | 135,969 | 136,018 | +49 |
| Synsets | 107,519 | 107,535 | +16 |
| Relations | 355,064 | 348,517 | -6,547 |

The 2026 core adds 49 words and 16 synsets while removing 6,547 relations (about 1.84% of the 2025 relation count). This may reflect cleanup or changed relation curation; the release notes inspected do not provide a relation-by-relation explanation. A graph diff is required before choosing the newer edition.

## Plus edition comparison

| Metric | 2025 Plus | 2026 Plus | Change |
|---|---:|---:|---:|
| Words | 161,875 | 161,925 | +50 |
| Synsets | 120,564 | 120,579 | +15 |
| Relations | 419,226 | 412,661 | -6,565 |

Boku's current source uses the core edition, not Plus. The 2026 Plus edition includes selected proper names maintained in the repository's `name.*` files and uses a separate naming model. Do not import Plus or proper names as part of the core upgrade without a separate product decision.

## Exact source revisions and repository changes

- Boku-pinned 2025 upstream source commit: `dc343f2683279ecbb13fab4e2fd778d7b162d287`.
- Current 2026 upstream main commit: `31eff7383c1e4e23e795047ee6ffa5299cc21155` (2026-12-10).
- Upstream release date for 2026: 2026-12-11.
- GitHub compare: 319 commits ahead; 146 changed files (81 modified, 61 added, 5 removed).
- The 2026 source reorganizes YAML, splits adverb lexicographer files, adds proper-name files for Plus, and updates export/validation tooling.
- The 2026 release uses WN-LMF 1.5. Core excludes names; Plus includes selected names.

The Boku 2025 source audit confirms 73/73 files and 107,519 synsets. It reports 128,009 entries, while the upstream 2025 README reports 135,969 words. The synset count and exact archive hash match; the entry/word count difference remains unexplained. Treat it as a metric discrepancy to reconcile, not evidence of missing files.

## Licence and notice implications

The 2026 `LICENSE.md` continues to state that OEWN is derived from Princeton WordNet under the WordNet License and further developed under CC BY 4.0. The 2026 `WNDB_License.txt` contains the OEWN 2026 copyright notice and the Princeton WordNet 3.1 Copyright 2011 notice/disclaimer. The 2025 Boku snapshot's `WNDB_License.txt` instead carries the Open English WordNet 2023 copyright line. Boku's current `THIRD_PARTY_NOTICES.md` correctly preserves the 2025 notice; it must not be silently replaced with the 2026 notice unless the 2026 source is adopted.

The 2026 edition does not appear to change the dual-license structure, but the exact notice text and release provenance must be updated together with any source replacement. The separate `wordnet_db` 3.1 package root-LICENSE discrepancy remains a distinct issue and is not resolved by the OEWN release update.

## Required evaluation before any upgrade

1. Retrieve and hash the exact 2026 core archive; do not use the 2026 Plus archive for the default Boku source.
2. Compare the 2026 JSON schema and all source files against the pinned 2025 archive; confirm parser compatibility and the WN-LMF 1.5 implications.
3. Reconcile the 128,009 Boku entry count with the upstream 135,969 word count for the exact 2025 archive.
4. Compute a relation-level diff: additions, deletions, relation types, source synsets, and effects on Boku's 10,927-word vocabulary and curated family groups.
5. Determine whether the 6,547 relation reduction is intentional quality cleanup and whether any high-value Boku relations disappear.
6. If the 2026 edition is selected, update the source manifest, pin the exact archive SHA-256, update `THIRD_PARTY_NOTICES.md` with the OEWN 2026 notice, and rerun all dataset validation and graph audits.
7. Keep the 2025 archive available as a reproducible baseline until the 2026 comparison is reviewed.

## Disposition

- Keep the pinned 2025 edition unchanged for now.
- Treat 2026 core as a research candidate, not a replacement.
- Exclude Plus/proper names unless explicitly approved.
- Do not change `main`, production data or deployment.
- No licence status is upgraded by this report.

## Sources

- OEWN current README and release counts: https://github.com/globalwordnet/english-wordnet/blob/main/README.md
- OEWN 2025 source commit: https://github.com/globalwordnet/english-wordnet/tree/dc343f2683279ecbb13fab4e2fd778d7b162d287
- OEWN 2026 source commit: https://github.com/globalwordnet/english-wordnet/tree/31eff7383c1e4e23e795047ee6ffa5299cc21155
- OEWN release process and core/Plus separation: https://github.com/globalwordnet/english-wordnet/blob/main/RELEASING.md
- OEWN 2026 WNDB notice: https://github.com/globalwordnet/english-wordnet/blob/main/WNDB_License.txt
- OEWN licence: https://github.com/globalwordnet/english-wordnet/blob/main/LICENSE.md

## Conclusion

The 2026 core is newer and contains 49 additional words and 16 additional synsets, but it also removes 6,547 relations. It may be a quality improvement, but the graph-level impact and parser compatibility have not yet been tested. Preserve the exact 2025 source until the comparison is complete.


## Exact private-mirror comparison executed (2026-12-14)

The comparison script was run against the pinned private mirror and the official 2026 core archive in successful GitHub Actions run [49230271456](https://github.com/Bukoooooo/Boku/actions/runs/49230271456). The workflow completed all six steps, including the official archive download/checksum gate, private snapshot comparison, and aggregate-only artifact upload.

Pinned official archive integrity values checked by the workflow:
- Release: `2026-edition`
- Upstream commit: `31eff7383c1e4e23e795047ee6ffa5299cc21155`
- Archive size: 9,392,609 bytes
- SHA-256: `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597`
- Artifact ID: `16724870960`, 12,953 bytes, SHA-256 `e8876849855c17d0249f84dc89902bba637253bf97e4b924f517a056235d28eb`

The parallel 2025 baseline comparison also completed successfully in [run 49230279857](https://github.com/Bukoooooo/Boku/actions/runs/49230279857), using the pinned 2025 archive (9,986,555 bytes; SHA-256 `7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51`). Its aggregate-only artifact is ID `16724788057`, 9,022 bytes, SHA-256 `a4e5db180499f025d3d42fc533615675c26f1e28038059df513f6e6a1bb2cbe7`.

These successful runs establish that both official archives passed the exact size/SHA gates and that the comparison programs completed. The detailed aggregate JSON artifacts still need substantive interpretation before the 2026 graph diff, entry-count discrepancy, or upgrade decision can be closed. The 2025 baseline remains authoritative for the current research snapshot; no source replacement, licence upgrade, or production change is implied.
