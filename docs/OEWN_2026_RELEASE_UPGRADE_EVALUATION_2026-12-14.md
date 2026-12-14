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


## Superseding exact release-comparison results (2026-12-14)

The two aggregate-only artifacts from runs [49230279857](https://github.com/Bukoooooo/Boku/actions/runs/49230279857) (2025) and [49230271456](https://github.com/Bukoooooo/Boku/actions/runs/49230271456) (2026) have now been downloaded and inspected.

### 2025 identity: exact match

The private snapshot at `7251b0194967b607fb8126efce2d09b7c068e7ca` is an exact byte-for-byte match to the official 2025-edition archive:
- 73/73 JSON files have matching basenames and exact SHA-256 hashes.
- All 128,009 entry keys match; all 128,009 shared entry payloads are identical.
- All 107,519 synset keys match; all 107,519 shared synset payloads are identical.
- No official-only/private-only keys and no duplicate entry or synset keys across files.

This resolves the private mirror's annual release identity: it is OEWN 2025, not an unidentified release. The documented README word count of 135,969 still differs from the exact archive's 128,009 entry keys; do not conflate these metrics. The archive identity is resolved, but the meaning of that published count discrepancy remains open.

### 2026 delta: not a drop-in replacement

The official 2026 archive has 81 JSON files, while the private 2025 snapshot has 73:
- 72 official basenames match private basenames, but none of the 72 matched files has an exact file hash match.
- The private-only file is `adv.all.json`; the official 2026 archive replaces this layout with nine adverb-category files: `adv.contrast.json`, `adv.degree.json`, `adv.domain.json`, `adv.focus.json`, `adv.frequency.json`, `adv.manner.json`, `adv.spatial.json`, `adv.speaker_oriented.json`, and `adv.temporal.json`.
- Official entry keys: 128,063; private entry keys: 128,009. There are 56 official-only keys, 2 private-only keys, 124,878 identical shared entry payloads, and 3,129 differing shared entry payloads.
- Official synset keys: 107,535; private synset keys: 107,519. There are 55 official-only keys, 39 private-only keys, 102,808 identical shared synset payloads, and 4,672 differing shared synset payloads.
- Neither archive contains duplicate entry or synset keys across its shards.

The nine new adverb shards contain 3,615 official synset records in total. The 2026 official synset count is 107,535 overall; the 2025 private snapshot has 107,519. These comparisons use canonical JSON record payloads and aggregate identifiers only; no lexical forms or synset IDs were exported.

### Decision

Keep the private 2025 snapshot unchanged as the reproducible baseline. The 2026 edition is a substantive data and schema/layout migration, not a simple patch. Before any future adoption:
1. Reconcile the 56 new / 2 removed entry keys and 55 new / 39 removed synset keys.
2. Explain the 3,129 entry and 4,672 synset payload changes at an aggregate relation/field level without exposing source records.
3. Update the parser for the new adverb shard structure and WN-LMF 1.5.
4. Measure effects on Boku's vocabulary, candidate family graph and sense evidence.
5. Update exact archive pins and notices only after explicit source-version and distribution approval.

This comparison resolves exact 2025 mirror identity but does not approve OEWN redistribution or authorize a 2026 upgrade.


## Boku vocabulary impact measured against the 2026 release (2026-12-14)

The comparison was extended to the current research-branch `vocabulary.json` (10,927 unique terms). The workflow normalizes OEWN entry lemmas, compares only aggregate counts for Boku terms, and emits no lexical forms or synset identifiers. The tested helper is `research/datasets/oewn_vocabulary_impact.py`; the successful workflow is [49231164832](https://github.com/Bukoooooo/Boku/actions/runs/49231164832), artifact ID `16724549873`.

### Entry-level impact

- 10,204 / 10,927 Boku terms have OEWN entries in both 2025 and 2026.
- 723 Boku terms have no OEWN entry in either release.
- No Boku term gained or lost entry-key coverage between the two releases.
- Across 10,450 shared Boku entry keys, 10,199 record payloads are identical and 251 differ.
- 250 Boku terms have at least one changed entry payload.

### Synset-level impact reachable from Boku terms

- All 10,204 OEWN-covered Boku terms have synset links in both releases.
- 32 Boku terms have a changed set of linked synset IDs.
- 1,158 Boku terms link to at least one synset whose payload changed.
- The official 2026 release has 31,489 unique synsets linked from Boku terms; the private 2025 snapshot has 31,492.
- 31,476 linked synsets are shared; 13 are official-2026-only and 16 are private-2025-only.
- Among shared linked synsets, 30,424 payloads match and 1,052 differ.

These are aggregate comparisons of entry and synset payloads, not a linguistic evaluation of the changed content. A changed synset payload may affect definitions, examples, membership, POS or relations; the aggregate audit does not classify which fields changed. The 1,158 affected-term count is not additive to the 250 entry-payload count because the sets overlap.

### Consequence

The 2026 upgrade would affect content connected to a substantial portion of Boku's existing vocabulary even though entry-key coverage is unchanged. Keep 2025 as the authoritative baseline. A 2026 migration would require a Boku-scoped review of the 32 link-set changes and the 1,158 terms with changed linked synset payloads, followed by field-level classification and graph-impact review. No automatic vocabulary or family changes are authorized.


## Field-level classification of Boku-scoped changes (2026-12-14)

The aggregate comparison now counts changed structural field paths without emitting source values. Successful tested run [49231403880](https://github.com/Bukoooooo/Boku/actions/runs/49231403880) produced artifact `16724328258`.

### Changed Boku entry payload paths

Across the 251 changed shared Boku entry records:
- `n.sense`: 175 records
- `v.sense`: 65 records
- `a.sense`: 38 records
- `r.sense`: 9 records
- POS-bucket-level `a`: 2 records
- POS-bucket-level `s`: 3 records

Path counts overlap only where a record has multiple changed paths; they are counts of records with a changed path, not counts of changed values. The `a` and `s` entries represent whole POS-bucket differences rather than a more specific nested field path.

### Changed Boku-linked synset payload paths

Across 1,052 changed shared synset records:
- `wikidata`: 947
- `example`: 44
- `members`: 27
- `definition`: 19
- `hypernym`: 19
- `similar`: 16
- `also`: 8
- `ili`: 6
- `entails`: 1

These path counts overlap because one synset can change in multiple fields. The dominant change is in the `wikidata` field; the audit also detects a smaller set of definition, example, membership and relation changes. This is a useful review-priority signal, not a conclusion that all 1,158 affected Boku terms have learner-visible changes. A field-level count does not evaluate the quality or appropriateness of individual changed values.

### Updated migration triage

1. Prioritize the 19 definition-path and 44 example-path changes for linguistic review.
2. Review the 27 membership changes and relation-path changes (`hypernym`, `similar`, `also`, `entails`) for family/semantic graph impact.
3. Treat the 947 `wikidata` changes and 6 `ili` changes as external-identifier/provenance review unless downstream Boku behavior depends on them.
4. Separately review the 32 terms with changed synset link sets and the 5 whole POS-bucket entry changes.

The 2025 snapshot remains the baseline. This audit does not promote the 2026 edition or alter production content.


## Upstream notice-file comparison (2026-12-14)

The official repository's `WNDB_License.txt` was compared at the exact 2025 and 2026 release commits. Both files contain 31 lines and are identical except line 5:
- 2025 tag: `Open English Wordnet 2023 Copyright 2023 by the Open English Wordnet team.`
- 2026 tag: `Open English Wordnet 2026 Copyright 2026 by the Open English Wordnet team.`

Both versions retain the CC BY 4.0 declaration and the Princeton WordNet 3.1 / Copyright 2011 notice and disclaimer. This is a source-notice comparison, not a legal conclusion. The pinned 2025 mirror's attribution package must preserve the exact 2025-era notice; do not silently rewrite its copyright year to 2025. The source-license register and regression test now record this exact notice evidence. OEWN remains `review_required`.


## Hash-only Boku migration review queue prepared (2026-12-14)

The comparison workflow now emits a separate review queue with only deterministic locator hashes, record hashes, structural changed-field paths, source release pins and blank review statuses. It contains no lexical forms, raw synset IDs or source payloads.

Successful build: [workflow 49231867561](https://github.com/Bukoooooo/Boku/actions/runs/49231867561), artifact ID `16725766471`:
- 251 entry-record review rows.
- 1,081 Boku-linked synset-record review rows (including records present in only one release).
- 32 synset-link-set review rows.
- Every row remains `needs_review`.

The artifact contains `boku-2026-impact-review-queue.json` plus the aggregate comparison report. The locator hashes are stable cross-reference keys, not anonymization or approval. This completes technical handoff preparation for a future human comparison; it does not decide whether the 2026 changes are better, suitable, or safe to import. Keep the 2025 baseline and do not change production.
