# Dataset integration progress

**Last updated:** 2026-12-12  
**Research branch:** `research/word-family-expansion-2026-12-09`  
**Overall progress:** **27%**  
**Mode:** Dataset integration; manual word-family expansion is paused.

## Direction change and preservation

- Manual individual-family investigations are no longer the active work queue.
- Existing family audits, source notes, evidence ledgers, graph outputs, and human-review decisions are preserved in the branch.
- The legacy word-family generator workflow has been changed to manual dispatch only, so ordinary research-document pushes will not automatically restart it.
- Run #1298 was already in progress when the direction changed. The available GitHub connection exposes workflow status and logs but no cancellation action. It has not been deleted or overwritten. No further manual family runs will be started.
- `main` remains unchanged. All new research remains on `research/word-family-expansion-2026-12-09`.

## Task tracker

| Task | Status | Progress |
|---|---|---:|
| 1. Pause manual family investigations and preserve findings | Automatic push trigger paused; one pre-existing run remains in progress | 90% |
| 2. Inspect all three datasets and documentation | MorphyNet and Fixie inspected; MorphoSeg README/schema inspected; Parquet row parsing pending | 65% |
| 3. Audit licensing and attribution | Declared licences and attribution requirements recorded; combined-release compatibility review remains | 70% |
| 4. Analyse formats, coverage, quality and limitations | MorphyNet and Fixie content profiled; MorphoSeg binary analysis pending | 50% |
| 5. Compare with Boku vocabulary, families and morphology data | MorphyNet comparison complete; Fixie/MorphoSeg row-level joins pending | 40% |
| 6. Identify overlap, missing data, conflicts and unsupported relations | Initial cross-source and Boku coverage findings recorded | 35% |
| 7. Design safe combination and deduplication | Initial normalized model and merge rules drafted | 35% |
| 8. Preserve attribution and evidence per relationship | Provenance requirements and file hashes recorded; manifest/pipeline implementation pending | 40% |
| 9. Produce integration plan and validation pipeline | Initial plan drafted; automated validators not yet implemented | 35% |
| 10. Keep uncertain relationships in review queue | Policy specified; source-level queue generation pending | 20% |

## Completed findings

- MorphyNet uploaded TSV: 225,131 rows; six fields; 2,189 additional rows repeat base/derived pairs with alternative recorded analyses.
- MorphyNet-to-Boku exact case-insensitive coverage: 10,294 of 10,865 Boku vocabulary words appear as a source or target form; 571 are not found.
- 3,441 MorphyNet edges have both endpoints in active Boku vocabulary. They remain candidate edges, not approvals.
- 244 of the 254 unique curated family forms appear somewhere in MorphyNet.
- Fixie segmentation CSV: 8,740 unique word forms; affix CSV: 171 sense/class records and 152 distinct labels; compact lexicon: 8,740 analyzed words, 18,280 known words without complex analyses, and 2,195 known words whose analyses are not shipped.
- Fixie is derived from MorphyNet and cannot be treated as independent confirmation of MorphyNet-derived relations.
- MorphoSeg current upstream metadata describes 364,153 examples, but the README body still reports the earlier 275,836-example split. The uploaded archive contains an extra `val` Parquet file not declared by current metadata.
- All three resources declare CC BY-SA 3.0; attribution and share-alike obligations must be preserved. Boku's overall data licence remains a separate unresolved issue.

## Blocking items

1. Install/use a Parquet-capable environment to inspect all MorphoSeg splits and the extra val file.
2. Reconcile the exact MorphoSeg version, split manifest, and dataset-card mismatch.
3. Perform exact word-level and relation-level joins for Fixie and MorphoSeg against Boku.
4. Separate true independent evidence from shared Wiktionary/MorphyNet lineage.
5. Implement the research-only normalized tables, source manifests, conflict reports, and review queues.

## Next checkpoint

Complete MorphoSeg row-level parsing and cross-dataset overlap analysis before any candidate edge export. No production import is authorized by this progress report.
