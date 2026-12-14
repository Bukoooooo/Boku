# Dataset register reconciliation checkpoint

Date: 2026-12-13
Branch: `research/dataset-integration-2026-12-12`
Scope: cross-document evidence reconciliation only.

## Result

The review queue index, human decision register, human action register, execution plan, completion criteria, final gate audit and progress report were compared. The substantive queue counts and unresolved decision states are compatible when their scopes are kept distinct. Queue counts are not additive: several audits intentionally inspect overlapping source rows for different reasons.

No private source queue was processed. No reviewer was assigned. No human disposition, rights clearance, audience approval, product-owner decision or production authorization was created.

## Evidence references refreshed

| Evidence | Current verified reference | Interpretation |
|---|---|---|
| Eight-source manifest validator | [49091058439](https://github.com/Bukoooooo/Boku/actions/runs/49091058439), 19 tests passed | Latest duplicate-key, malformed-structure and source-ID validation checkpoint |
| Legacy manifest validator | [49091035088](https://github.com/Bukoooooo/Boku/actions/runs/49091035088), 7 tests passed | Latest legacy manifest validation checkpoint |
| Private decision validator | [49127750860](https://github.com/Bukoooooo/Boku/actions/runs/49127750860), 23 tests passed | Decision-record format, privacy, source-queue identity, path safety and malformed-schema rejection |
| Private review batch integrity | [49127560953](https://github.com/Bukoooooo/Boku/actions/runs/49127560953), 15 tests passed | Batch/source-queue reconciliation, inventory integrity and malformed-metadata type rejection |
| Historical interim integrated graph | [49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475) | Later superseded by post-CatVar-correction run 49105409561 below |
| Clue bundle preview | [49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445) | 60,097 pending bundles; 17,176 locator/hash-only review items |
| Group resource preview | [49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049) | 465,485 resources; zero structural queue items; all remain audience-review pending |

The action register's older integrated graph reference 49061565381 and decision-validator reference 49071808033 are historical checkpoints, not the latest evidence. The final gate audit's earlier branch count of 1,244 ahead / 31 behind is superseded by the current compare below.

## Queue interpretation cross-check

- The queue index reports separate scopes for general normalization (2,758), Etymology-DB (9,319), Linguabase semantic tables (32,264), duplicate payloads (27,185), duplicate headwords (13,009), clue audit (15,295), clue-bundle preview (17,176), segmentation roles (1,786), and derivation conflicts (4,606).
- These counts must not be summed. The duplicate-headword audit is a narrower overlapping view; the semantic, definition, clue and payload queues cover different reasons and may refer to overlapping records.
- The 14,561 sense-association rows blocked by duplicate inventories are not proven mismatches. The 4,214 unmatched labels are a separate count against unambiguous inventories.
- The 17,176 clue-bundle review items are locator/hash-only. The 60,097 emitted clue bundles are a separate total and remain audience-review pending.
- The 465,485 group resources have zero structural queue items, but this is not content approval. All remain `needs_review`.
- The action register's 64 rows without usable clues reconcile to 23 core plus 41 full-tier rows. This is a quality metric, not an additional review queue.

## Decision-state cross-check

The decision register's HD-01 through HD-11 remain open or safely constrained as written. The action register's LIC-01 through LIC-06, LEX-01 through LEX-09 and PROD-01 through PROD-03 remain unresolved. No register entry was changed to accepted, cleared, approved or complete based on automated checks.

## Current branch isolation

GitHub compare against `main` at the start of this documentation reconciliation: **1,248 commits ahead, 31 behind**, status `diverged`. The subsequent documentation reconciliation commits are additional branch-only commits. The branch remains `research/dataset-integration-2026-12-12`. No merge, rebase, deployment, production import or `main` write was performed.

## Project status

The overall research project estimate remains **80%**. Automated research-completion gates remain **10/10 passed**. The remaining 20% is not a CI backlog: it depends on controlled linguistic/content review, qualified rights and distribution decisions, and product-owner approvals. Production readiness is not claimed.


## Integrated reconciliation refresh (2026-12-13)

The previous integrated graph reference above is now superseded by post-CatVar-correction run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), which completed all normalization, graph, endpoint and relation-pair comparison steps successfully. Its aggregate-only artifact (ID `16673827488`) was downloaded and inspected: exactly three JSON summary reports, no raw lexical forms, source payloads or underlying hash arrays. The verified result is 4,628,037 unique exact edges (3,973,513 candidate; 654,524 review; zero accepted/rejected), with CatVar absent from graph source breakdown and still withheld pending OSL-1.1 review. Endpoint comparison: 143,357 general non-target English forms, 155,998 Etymology-DB forms, 89,101 overlap. Strict typed relation-pair overlap with each general source remains zero; endpoint overlaps remain manual-review leads only. See the final artifact inspection in `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md`.

The research branch compare was refreshed after documentation updates: **1,614 commits ahead, 46 behind**, status `diverged`. The branch remains isolated. No human queue was processed and no human, legal, audience, product-owner or production decision was inferred. Overall project estimate remains **80%**.


## Latest branch isolation and research evidence refresh (2026-12-13)

Live compare after this documentation pass: **1,384 commits ahead and 36 behind** `main`, status `diverged`. The branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred.

The current integrated checkpoint remains successful run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), with its aggregate-only artifact inspected. The focused CatVar/export-policy workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) also passed. CatVar is excluded from graph JSONL and fingerprint arrays; no runtime override exists.

The WordNet evidence review remains unresolved. The pinned `moos/wordnet-db` package identifies WordNet 3.1 data and embeds the 3.1/2011 notice in eight of nine database/index files, while its root LICENSE is headed WordNet 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. Keep `release_version_reconciliation_required` pending qualified review; no rights status changed.

Overall project estimate remains **80%**. Automated research gates remain **10/10 passed**; controlled human review, rights/distribution decisions and product-owner approvals remain separate outstanding dependencies.

## Private-review validator refresh (2026-12-13)

The decision validator's latest schema-hardening run [49127750860](https://github.com/Bukoooooo/Boku/actions/runs/49127750860) passed 23 tests. The batch integrity verifier's malformed-metadata hardening run [49127560953](https://github.com/Bukoooooo/Boku/actions/runs/49127560953) passed 15 tests. Both updates are format/privacy safeguards only; no private queue was processed and no reviewer disposition was created. Current graph evidence remains post-CatVar run 49105409561. Overall research estimate remains 80% and all human, rights, audience and owner decisions remain open.


## WordNet reconciliation correction (2026-12-14)

Replaced the prior summary's suggestion that Princeton's published WordNet 3.0 license text supports an intentional 3.1 pairing. The upstream package evidence remains internally inconsistent: WordNet 3.1 data and embedded 3.1/2011 notices versus a root LICENSE headed WordNet 3.0/2006. The NLTK registry is corroboration, not proof of Boku's historical archive. The source remains `release_version_reconciliation_required` pending qualified review. No rights clearance or owner decision was inferred.

## MorphyNet / CogNet dependency register note (2026-12-14)

MorphyNet English remains `rights_review_pending`. The paper documents CogNet-based derivation enrichment; CogNet v2 declares CC BY-NC-SA 4.0 while MorphyNet declares CC BY-SA 3.0. The exact CogNet snapshot and affected rows are not identified, and the English TSV has no row-level provenance. UniMorph's derivation reformat shares the MorphyNet lineage; Fixie may inherit dependent segmentation material. This is an open rights issue, not a source-status upgrade or legal finding. Keep all three source partitions distinct and maintain LIC-14.

## CogNet v2 upstream source-chain note (2026-12-14)

CogNet v2's source chain includes UKC, PanLex, Etymological WordNet and Wiktionary. The paper states that about 500,000 words were retrieved from PanLex; PanLex's official database licence is CC BY-NC-SA 4.0 and requires written permission for commercial use. UKC aggregates many wordnets and Wiktionary-derived resources. The historical UKC/PanLex snapshots and per-record provenance are not pinned. LIC-15 is open; do not treat CogNet's aggregate licence declaration as proof that every upstream component is independently cleared.

## CogNet v2 / PanLex / UKC source-rights note (2026-12-14)

CogNet v2's named upstream chain includes UKC, PanLex, Etymological WordNet and Wiktionary. PanLex's current database-level page declares CC BY-NC-SA 4.0 and requires written permission for commercial use, while PanLex's 2014 paper and assimilation principles describe CC0 for snapshots/assimilated facts and source-specific rights that may limit reuse. The exact PanLex snapshot and source IDs used by CogNet are unknown. The paper itself gives inconsistent approximate PanLex input counts (500,000 in Section 5; 800,000 in Section 10). A later 2023 UKC English catalogue record declares CC BY-NC-SA and lists multiple provenance sources, but it is not the 2021 UKC snapshot used by CogNet v2. LIC-15 remains open; do not treat these later sources as exact historical provenance.
