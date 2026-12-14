# OEWN 2026 Boku-scoped impact review

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Compared branch commit: `faa2cd61ca16bd5e9a4821a0a5b82af3028f9824`  
Status: aggregate comparison complete; all record-level decisions remain pending.

## Executive result

The official Open English WordNet 2026 core archive was downloaded, SHA-256 verified, and compared with Boku's pinned private 2025 snapshot. The comparison workflow and six unit tests passed (GitHub Actions run 49231867561).

For Boku's existing 10,927-word vocabulary, OEWN 2026 does not increase or reduce entry-key coverage. Both editions contain entries for the same 10,204 Boku terms; 723 terms have no entry in either edition. However, entry payloads, linked synset payloads, and some sense-to-synset link sets differ. A locator/hash-only review queue was generated and every row remains `needs_review`.

## Reproducibility pins

- Official repository: https://github.com/globalwordnet/english-wordnet
- Official tag: `2026-edition`
- Official commit: `31eff7383c1e4e23e795047ee6ffa5299cc21155`
- Official archive: `english-wordnet-2026-json.zip`
- Official archive size: 9,392,609 bytes
- Official archive SHA-256: `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597`
- Private mirror: `Gwizdo/Boku-Datasets`
- Private revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`
- Boku vocabulary baseline: 10,927 unique normalized words

The workflow verifies the official archive size and SHA-256 before parsing. It emits only aggregate metrics and hashed locators; no lexical forms or synset identifiers are included in the uploaded artifact.

## Whole-release comparison

| Measure | Private pinned snapshot | Official 2026 core |
|---|---:|---:|
| JSON files | 73 | 81 |
| Entry top-level keys | 128,009 | 128,063 |
| Synset top-level keys | 107,519 | 107,535 |
| Duplicate entry keys across files | 0 | 0 |
| Duplicate synset keys across files | 0 | 0 |

Of the 81 official JSON files, 72 have a basename match in the private snapshot. The private snapshot has `adv.all.json`; the 2026 release instead has nine separately named adverb files. No JSON file has an exact byte-for-byte hash match.

### Entry records

- Shared keys: 128,007
- Official-only keys: 56
- Private-only keys: 2
- Shared payloads identical: 124,878
- Shared payloads different: 3,129

### Synset records

- Shared keys: 107,480
- Official-only keys: 55
- Private-only keys: 39
- Shared payloads identical: 102,808
- Shared payloads different: 4,672

These whole-release figures are not a direct count of useful Boku vocabulary additions. They include the entire OEWN resource and must not be interpreted as learner-ready vocabulary.

## Boku vocabulary entry impact

| Measure | Result |
|---|---:|
| Boku unique vocabulary words | 10,927 |
| Terms with official 2026 entries | 10,204 |
| Terms with private 2025 entries | 10,204 |
| Terms with entries in both | 10,204 |
| Terms without entries in either | 723 |
| Terms present only in one edition | 0 |
| Terms with entry-key-set changes | 0 |
| Terms with changed shared entry payloads | 250 |
| Shared entry keys | 10,450 |
| Identical shared entry payloads | 10,199 |
| Different shared entry payloads | 251 |

Changed entry-field paths (counts are path occurrences, not distinct words): `n.sense` 175, `v.sense` 65, `a.sense` 38, `r.sense` 9, `a` 2, and `s` 3. The 251 changed entry rows are retained for review; they are not automatic corrections.

## Boku-linked synset impact

- Boku terms with synset links in both editions: 10,204.
- Terms whose linked synset sets differ: 32.
- Unique linked synsets in official 2026: 31,489.
- Unique linked synsets in private 2025: 31,492.
- Shared linked synsets: 31,476.
- Official-only linked synsets: 13.
- Private-only linked synsets: 16.
- Shared linked synset payloads identical: 30,424.
- Shared linked synset payloads different: 1,052.
- Boku terms touching changed linked synset payloads: 1,158.

Changed synset-field path occurrences include `wikidata` 947, `example` 44, `members` 27, `definition` 19, `hypernym` 19, `similar` 16, `also` 8, `ili` 6, and `entails` 1. These field counts are non-exclusive: one synset can contribute more than one changed path. The `wikidata` count indicates that much of the observed metadata churn is external identifier metadata; it does not establish that all other changes are linguistically meaningful or harmless.

## Private review queue

| Queue | Rows |
|---|---:|
| Changed entry records | 251 |
| Changed or edition-specific Boku-linked synset records | 1,081 |
| Changed Boku-term synset-link sets | 32 |
| **Total review rows** | **1,364** |

The review queue stores SHA-256 hashes of Boku-term locators, entry locators, synset locators and canonical record payloads, plus changed field paths and review status. It contains no raw words or synset identifiers. The workflow explicitly asserts that every row is `needs_review`.

## Interpretation and decision

1. OEWN 2026 does not expand Boku's existing entry coverage; it is not a vocabulary-expansion event for the current Boku word list.
2. It does change some entry and synset records, and 32 Boku terms have different synset-link sets. These changes need record-level linguistic/editorial review before any source switch.
3. Most counted synset field changes concern `wikidata` metadata. Review should distinguish metadata-only changes from definitions, examples, members and semantic relation fields.
4. The whole-release relation count falls from 355,064 in the pinned 2025 edition to 348,517 in 2026, a reduction of 6,547. This Boku-scoped workflow does not yet explain the global relation reduction. A relation-level graph diff is still required before selecting the 2026 release.
5. The private 2025 snapshot's 128,009 entry keys differ from the upstream 2025 README's 135,969-word figure. The 2026 comparison does not resolve that pre-existing metric discrepancy.
6. Keep the exact 2025 archive as the reproducible baseline. Treat 2026 core as a candidate for further evaluation only. Do not import OEWN Plus/proper names.
7. Preserve the 2025 and 2026 source notices separately. Any future source replacement must update the manifest, pinned archive hash, attribution/notice text and parser validation together.

## Next research tasks

- Build a relation-level 2025-to-2026 diff, classifying added/removed relations by relation type and measuring impact on Boku-linked synsets.
- Split the 1,081 synset review rows into metadata-only versus definition/example/member/semantic-relation changes, without exposing raw lexical values in public artifacts.
- Validate whether all 32 changed link sets arise from intentional sense curation, entry schema changes, or synset movement.
- Reconcile the 2025 upstream word-count versus private entry-key discrepancy using exact archive and parser semantics.
- Keep all review rows private and pending until an authorized human reviewer inspects the pinned source records.

## Safety state

- Research branch only; no changes to `main`.
- No production vocabulary, WordCard data, or live website changes.
- No source edition replacement or licence clearance.
- No automatic acceptance/rejection of any review row.
- No raw private dataset payloads or lexical forms in the public repository or uploaded artifact.

## Verification

- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/49231867561
- Workflow commit: `faa2cd61ca16bd5e9a4821a0a5b82af3028f9824`
- Job: `compare` (success)
- Unit tests: 6 passed
- Aggregate-only artifact: `boku-oewn-release-comparison`
