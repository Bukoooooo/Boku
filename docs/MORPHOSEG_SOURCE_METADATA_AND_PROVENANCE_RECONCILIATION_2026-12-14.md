# MorphoSeg source metadata and provenance reconciliation

Date: 2026-12-14  
Branch: research/dataset-integration-2026-12-12  
Status: source metadata reconciliation; no licence clearance or production approval.

## Executive finding

The Boku private dataset snapshot's three official MorphoSeg Parquet files are now confirmed byte-identical to the pinned public v7 split files in browndw/morphoseg-en. The upstream README's stated counts are stale. The public viewer also exposes source and subcategory fields with six and five distinct values respectively, while the README describes a pipeline extracting only from wiki_morph.json and does not enumerate those categories. The exact source values and their meaning need to be inspected in the pinned Boku snapshot before source-level lineage can be considered complete.

A separate browndw/morphoseg-en-source-assets repository published on 2026-03-20 exports morph_candidates and wiki_morph assets from a repository named morph-parser and carries MIT dataset metadata. A later-published public code repository, browndw/morph_parser (created 2026-03-20; inspected at main commit a1924c2da6e54ec4b5df0ab355162411efcf47e4, 2026-03-23), documents a build pipeline for the same Hub dataset and matching v7 split sizes. Its build_training_data.py requires morph_candidates.json as the primary segmentation candidate input and wiki_morph.json separately for evidence enrichment; CandidateLoader preserves source and subcategory fields. This is strong evidence that morph_candidates is an input in the documented post-v7 pipeline. However, the code repository post-dates the v7 dataset commit shown as March 16, and no build manifest ties that exact code/input snapshot to the v7 files Boku ingested. Thus exact v7 input identity remains unconfirmed. The main dataset card still describes only wiki_morph.json, so the documentation and later pipeline disagree. Neither the MIT code licence nor the source-assets dataset metadata independently clears the raw candidate data.

## Boku's pinned snapshot evidence

The Boku audit artifact for private dataset revision 7251b0194967b607fb8126efce2d09b7c068e7ca records four MorphoSeg Parquet files:

| File | Rows | Schema observation |
|---|---:|---|
| test-00000-of-00001.parquet | 36,421 | word, segments, segment_roles (null), segment_pos, original_segments, source, subcategory |
| train-00000-of-00001.parquet | 291,315 | same seven fields |
| validation-00000-of-00001.parquet | 36,417 | same seven fields |
| val-00000-of-00001.parquet | 28,398 | historical file with only word and segments |

The current official split total is 364,153 rows. The separate historical val file is already pinned by exact byte identity to upstream commit 91d52022c47ffb61509ff7e1868bb9a05dd1ab4d and SHA-256 83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb; it remains excluded from current train/validation/test.

The 2026-12-14 metadata-only provenance rerun computed SHA-256 for all three current official Parquet files and matched each exactly to the immutable upstream file hashes recorded for commit `b09130939d0e3fa453e50e80617f9383a0e6fd29`: train `71da0f94b1844029f2214b364eea6294280193849076f14001fec007670e0d6f`, validation `d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0`, and test `6268a6db402741ee8cef0c1e71fa29135d62eed4f827e2a424870ca0b196bf60`. This establishes byte identity of the three official files to that pinned v7 release. It does not establish the exact raw source inputs or build process used to generate v7.

## Public MorphoSeg metadata discrepancy

The current public Hugging Face viewer reports train 291,315, validation 36,417 and test 36,421 rows, with source having 6 distinct values and subcategory 5 distinct values. The public README still reports 275,836 examples, with train 220,668, val 27,583 and test 27,585. Its processing section says it parsed wiki_morph.json and extracted word/segments pairs. The latest visible public commit is b09130939d0e3fa453e50e80617f9383a0e6fd29, with the message "Update best recipe: v7 augmented-all-splits (train/validation/test punctuation variants, seed99 stratified)". The commit message indicates an augmented split recipe, but the README's summary counts were not brought into line with the current viewer metadata.

The six source values and five subcategory values were enumerated from the exact Boku-pinned official split files using the new metadata-only audit. All six source labels begin with wiki_morph; the additional suffixes identify compound overrides and synthetic boundary apostrophe/hyphen variants. They are not six independent external corpora. Aggregate counts across train, validation and test are recorded below. The separate historical val file has no source/subcategory fields.

## Separate source-assets repository

The browndw/morphoseg-en-source-assets dataset exports assets from the public repository browndw/morph_parser. Its manifest identifies the raw source files morph_candidates.json (81,834,070 bytes; SHA-256 4b66abbfaa6efb17b096b751a7e17196b2324a4ddbe0844eb620b6e41ad505c8) and wiki_morph.json (607,179,656 bytes; SHA-256 348d14dd1e4f43c7930cc58e741458c88c91171c7eb36eeed9c9ec5b99c87f77). Formatted exports are morph_candidates.jsonl (347,993 records; SHA-256 86072e7208d5b4e6aca0d6fd2659048722085e851b7649fe4bbe56fb61de1e53), morph_candidates.parquet (347,993 records; SHA-256 c83022c5ce2ca926108dbe339a1b7e1983bc7c4745c57ed4ad651b24e294e0cb), wiki_morph.jsonl (505,033 records; SHA-256 7991b9fffde1bc65a8c1430f05afc1af93836b78955c6c4d57b7c9b6434148f4) and wiki_morph.parquet (505,033 records; SHA-256 d91a67226c083fb72f728823c5b5d6e86529f61639823bb3f8dca3433c7cd9f9). The assets were generated 2026-03-20, and the source-assets dataset metadata declares MIT.

The later browndw/morph_parser code repository identifies the same Hub dataset and documents a v7 build pipeline that consumes morph_candidates.json as its primary segmentation input and wiki_morph.json separately as evidence enrichment. This is strong evidence for the documented post-v7 pipeline, not proof that the exact v7 files or Boku's private snapshot were built from these exact source hashes: the code repository was created four days after the v7 dataset commit and no build manifest ties the input checksums to that release. The source-assets repository's MIT metadata does not, without explicit rights evidence, establish permission for the raw data.

## Licence and attribution disposition

- The main morphoseg-en dataset card identifies Zenodo DOI 10.5281/zenodo.5172856 and states CC BY-SA 3.0 per Zenodo metadata.
- Keep MorphoSeg at its existing CC BY-SA 3.0 manifest declaration and Wiktionary lineage; do not change its rights state based on the separate source-assets repository.
- Preserve attribution to the Zenodo source and the browndw/morphoseg-en processed release.
- Do not treat the source-assets repository's MIT metadata as overriding or replacing the source dataset's CC BY-SA declaration.
- Treat morph_candidates as the primary input in the later documented build pipeline, but do not claim exact v7/Boku snapshot identity until input hashes/build provenance are reconciled.
- Keep the historical val file separate and excluded from the current official splits.

## Required follow-up

1. Completed: enumerate source/subcategory values in the exact Boku-pinned official splits; preserve the aggregate-only counts above. No raw lexical payloads were published.
2. Completed for the final dataset output: source values identify the wiki_morph lineage plus compound-override and synthetic-boundary augmentation variants.
3. Reconcile the README's 275,836/legacy split counts with the 364,153-row v7 viewer metadata and update source revision notes accordingly.
4. Compare current official split Parquet hashes against the public v7 commit to establish whether the Boku snapshot is byte-identical to that revision.
5. Still open: confirm whether the exact morph_candidates raw hash was used for v7 and Boku; reconcile its source classes against the final output's wiki_morph-plus-augmentation labels.
6. Preserve the public morph_parser repository revision a1924c2da6e54ec4b5df0ab355162411efcf47e4; identify the origin and licence of each morph_candidates source class separately from the MIT code licence.
7. Verify the Zenodo record's exact file list, authorship, licence metadata and any upstream Wiktionary dump date/version.
8. Preserve source/subcategory fields through research transformations until their provenance role is understood.

## Sources

- Main MorphoSeg dataset card: https://huggingface.co/datasets/browndw/morphoseg-en
- Main MorphoSeg viewer: https://huggingface.co/datasets/browndw/morphoseg-en/viewer/default/train
- Main dataset v7 commit: https://huggingface.co/datasets/browndw/morphoseg-en/commit/b09130939d0e3fa453e50e80617f9383a0e6fd29
- Separate source-assets dataset: https://huggingface.co/datasets/browndw/morphoseg-en-source-assets
- Source-assets manifest: https://huggingface.co/datasets/browndw/morphoseg-en-source-assets/blob/main/manifest.json
- Zenodo source cited by upstream: https://doi.org/10.5281/zenodo.5172856

## Disposition

The current Boku snapshot's official split counts match the public MorphoSeg viewer, but exact official-split file identity and source-field semantics remain unresolved. Keep the historical val file excluded. Retain the existing CC BY-SA 3.0 declaration and Wiktionary lineage pending source-level reconciliation. No new source is imported, no rights state is upgraded, and no production approval is inferred.

## Post-v7 parser pipeline reveals a primary candidate input (2026-12-14)

A review of the public repository browndw/morph_parser materially sharpens the earlier source-assets finding:

- The repository was created 2026-03-20 and was inspected at main commit a1924c2da6e54ec4b5df0ab355162411efcf47e4, committed 2026-03-23.
- Its README identifies the same Hub dataset, browndw/morphoseg-en, and reports the same v7 split sizes: 291,315 train, 36,417 validation and 36,421 test.
- The repository README's current workflow directs users to build training data from morph_candidates and use wiki_morph separately as evidence enrichment.
- morph_parser/prep/build_training_data.py requires --input pointing to morph_candidates JSON and --wiki-morph pointing to raw wiki_morph JSON for etymology evidence enrichment.
- morph_parser/prep/audit_utils.py defines CandidateLoader and copies each candidate's source and subcategory fields from the candidate JSON; build_training_data.py preserves source, subcategory, original segments and segment POS in the output Hugging Face rows.
- morph_parser/prep/publish_source_assets.py exports both morph_candidates.json and wiki_morph.json into the source-assets repository.
- The parser repository's LICENSE is MIT, but this is a software-code licence and does not by itself establish the rights in the raw candidate or Wiktionary data. The source-assets repository's MIT dataset metadata also needs an explicit scope determination.

The code repository was created four days after the v7 dataset commit shown on Hugging Face as March 16. The README states it documents the current v7 recipe and its split counts match the public v7 viewer, but no build manifest or release commit proves that this exact source-code commit and exact source asset checksums generated the v7 files Boku ingested. Therefore treat morph_candidates as a strong, documented candidate input to the v7 pipeline, not as an independently proven exact input snapshot. This supersedes the earlier weaker assumption that morph_candidates was merely a co-published, unrelated asset. The public dataset card's claim that the processed dataset is built only from wiki_morph.json is now in tension with the later source-code workflow.

The immediate next step is to enumerate the six source labels and five subcategory labels in Boku's exact pinned MorphoSeg Parquet files using the new metadata-only audit. This can identify the candidate source classes without exporting word or segmentation payloads. Then reconcile each class to the upstream source and licence, and compare the exact source-assets hashes/build manifest against the v7 release if available.


## Source-assets publisher licence metadata scope (2026-12-14)

The morph_parser/prep/publish_source_assets.py script generates the source-assets dataset card with a hard-coded front-matter field `license: mit`. The same script exports both morph_candidates.json and wiki_morph.json to Parquet/JSONL and writes a manifest containing source file paths, byte sizes, record counts and SHA-256 hashes. The manifest does not include per-file licence identifiers, copyright holders, attribution requirements or permission evidence. The source repository's LICENSE is MIT, but the publisher script does not separate software-code licensing from the licensing of the two raw data assets. This is not proof that the MIT data declaration is invalid, but it is insufficient evidence that the raw candidate and Wiktionary-derived assets are independently MIT-licensed. Treat the MIT metadata as an unresolved data-rights claim, not as clearance or a replacement for the main dataset's CC BY-SA 3.0 notice.


## Source-assets manifest hash correction (2026-12-14)

The source-assets manifest distinguishes original raw source files from formatted exports. Raw source files: morph_candidates.json (81,834,070 bytes; SHA-256 4b66abbfaa6efb17b096b751a7e17196b2324a4ddbe0844eb620b6e41ad505c8) and wiki_morph.json (607,179,656 bytes; SHA-256 348d14dd1e4f43c7930cc58e741458c88c91171c7eb36eeed9c9ec5b99c87f77). The hashes 86072... and 7991... identify formatted JSONL exports, not original raw source files. The table above is corrected to keep these identities distinct. The source manifest contains no per-file licence or attribution fields.


## Exact source/subcategory value counts from Boku's pinned snapshot (2026-12-14)

The metadata-only audit inspected only the source and subcategory columns from the three official MorphoSeg Parquet splits. No word, segment or original-segmentation payloads were included in the artifact.

| Source label | Train | Validation | Test | Total |
|---|---:|---:|---:|---:|
| wiki_morph | 273,416 | 34,171 | 34,181 | 341,768 |
| wiki_morph + compound_override | 774 | 102 | 94 | 970 |
| wiki_morph + compound_override + synthetic_boundary_apostrophe | 18 | 2 | 3 | 23 |
| wiki_morph + compound_override + synthetic_boundary_hyphen | 33 | 5 | 5 | 43 |
| wiki_morph + synthetic_boundary_apostrophe | 5,114 | 605 | 648 | 6,367 |
| wiki_morph + synthetic_boundary_hyphen | 11,960 | 1,532 | 1,490 | 14,982 |
| **Total** | **291,315** | **36,417** | **36,421** | **364,153** |

The source values therefore show one base lineage (wiki_morph) plus three transformation families: compound_override, synthetic_boundary_apostrophe and synthetic_boundary_hyphen. These families can co-occur, which is why the six source labels are combinations rather than six independent sources.

The subcategory column has 22,385 non-null values (6.15% of official rows) and 341,768 null values. Its five values are compound_override (970), compound_override|synthetic_boundary_apostrophe (23), compound_override|synthetic_boundary_hyphen (43), synthetic_boundary_apostrophe (6,367) and synthetic_boundary_hyphen (14,982). Thus the output metadata strongly supports the dataset card's Wiktionary base lineage, while making the compound overrides and synthetic punctuation variants explicit.

This does not prove the exact morph_candidates.json hash or build revision used for v7. The later morph_parser code pipeline consumes morph_candidates as the candidate input and wiki_morph as separate evidence, but the Boku output's preserved source labels are all wiki_morph plus documented transformations. This suggests the candidate file is a derived candidate inventory rather than a separate external corpus; confirm against the exact raw candidate asset before upgrading the lineage claim.


## Superseding temporal and generator-provenance correction (2026-12-14)

A closer review of the exact public `browndw/morph_parser` repository tree at commit `a1924c2da6e54ec4b5df0ab355162411efcf47e4` narrows what the later pipeline proves:

1. The Hugging Face v7 dataset commit identified in the earlier audit is dated 2026-03-16.
2. The public `morph_parser` repository's `morph_parser/prep/build_training_data.py` and `morph_parser/prep/publish_source_assets.py` are first present in commit `ddfd958568f7308955e7f4a4859e72fb642170af`, dated 2026-03-23. This is after the v7 dataset commit.
3. At the inspected `a1924c2` tree, `build_training_data.py` requires an external `--input` path to `morph_candidates.json`. `publish_source_assets.py` likewise requires external `--morph-candidates` and `--wiki-morph` inputs and only serializes, hashes and publishes those inputs. It does not generate `morph_candidates.json`.
4. `candidate_inventory.py` analyzes an already existing candidate JSON file; it is not a candidate generator. `audit_wiktionary.py` reads `wiki_morph` and an already existing candidate file for comparison; it also does not generate the candidate file.
5. The README's "Current Workflow" still refers to `src/data_prep.py`, `src/augment_edge_cases.py` and `src/merge_edge_cases.py`, but those paths are absent from the inspected repository tree. The README workflow is therefore not an executable description of the exact inspected tree.
6. No candidate-generation script, source build manifest or input lineage record tying the raw `morph_candidates.json` hash to the 2026-03-16 v7 dataset was found in the inspected tree.

**Superseding interpretation:** the March 23 code demonstrates that a later public preparation workflow consumes `morph_candidates.json` as a primary candidate input and uses `wiki_morph.json` as separate evidence. It does not prove that this workflow generated the March 16 v7 release, nor does it establish the upstream origin of the candidate JSON. The earlier phrase "strong, documented candidate input to the v7 pipeline" is too strong and is superseded. The defensible statement is that the source-assets repository published a `morph_candidates.json` asset on March 20 and later code (March 23) documents consuming such an asset; the exact generator and its relation to v7 remain unknown.

The Boku output's source/subcategory fields still show the Wiktionary-derived `wiki_morph` lineage plus compound overrides and synthetic boundary transformations. That evidence does not prove the original candidate file's complete upstream source or whether it was used in the v7 build.

**Next required evidence:** obtain the source asset's original generation command/log or build manifest, identify the script and raw inputs that produced `morph_candidates.json`, and compare those input hashes with the pinned v7 release and Boku snapshot. Until then, retain `data_chain_rights_confirmation_required` for the candidate asset and keep the source-assets MIT metadata from being treated as a rights grant. No licence or production status changes.


## Source-assets publication predates the public source-code repository contents (2026-12-14)

The public commit histories sharpen the missing-generator finding:

- The source-assets dataset's first publication commit is `6f3c670` on 2026-03-20 at 13:24 UTC; its manifest records source asset generation at 13:30 UTC on the same date.
- The public `browndw/morph_parser` repository's initial commit is `7d20df77cc2eb0d7d1f60ecfbc2f8d1df8d6a050` at 2026-03-20 14:16 UTC. Its entire tree contains only `.gitignore` and `LICENSE`; it has no README, candidate file, source data, or generation script.
- The first public code files and preparation scripts were added on 2026-03-23. The source-assets publisher script was therefore not present in the public repository when the source-assets dataset was first published.

The source-assets README's statement that the assets were exported from the `morph-parser` repository is a provenance assertion, but the public repository's initial tree does not substantiate how the raw inputs were generated or obtained. A private or local pre-publication script may have existed, but no such artifact, log or build manifest was located. Do not infer that the raw candidate file was generated from `wiki_morph.json` merely because both assets were published together or because the later pipeline consumes them together.

This further strengthens the unresolved status of `morph_candidates.json`: its exact generator, original upstream sources, input revision and rights chain are unknown. LIC-09 remains open. The later code is not evidence of the March 16 v7 build, and the source-assets MIT metadata remains insufficient to establish raw-data rights.


## Exact current official split identity confirmed (2026-12-14)

The successful private-snapshot re-audit (workflow [49277597291](https://github.com/Bukoooooo/Boku/actions/runs/49277597291), artifact `16748405037`) independently computed SHA-256 for the three official Parquet files. All three hashes match the upstream v7 hashes pinned in the source manifest for commit `b09130939d0e3fa453e50e80617f9383a0e6fd29` byte-for-byte:

| Split | Rows | SHA-256 match |
|---|---:|---|
| train | 291,315 | `71da0f94b1844029f2214b364eea6294280193849076f14001fec007670e0d6f` |
| validation | 36,417 | `d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0` |
| test | 36,421 | `6268a6db402741ee8cef0c1e71fa29135d62eed4f827e2a424870ca0b196bf60` |

Therefore the three current official splits in the Boku private mirror are byte-identical to those upstream v7 files. The historical `val` file remains a separate earlier artifact and is not part of the current official split union. This resolves the official-split file identity question, but not the remaining raw `morph_candidates` input provenance and per-source rights questions.
