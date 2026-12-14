# MorphoSeg historical `val` file provenance audit

Date: 2026-12-13  
Private dataset revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Private audit run: `49054494670`  
Public upstream: `browndw/morphoseg-en`

## Provenance result: exact upstream identity confirmed

The private dataset file:

`MorphoSeg-English/MorphoSeg English/val-00000-of-00001.parquet`

has SHA-256:

`83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb`

This exactly matches the public upstream file `data/val-00000-of-00001.parquet` in `browndw/morphoseg-en`. The upstream file page reports the same SHA-256 and 556 kB size. The file history identifies commit `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d`, dated 2025-10-25, as an upload of the `val` file. <https://huggingface.co/datasets/browndw/morphoseg-en/blob/91d52022c47ffb61509ff7e1868bb9a05dd1ab4d/data/val-00000-of-00001.parquet>

The private file is therefore not an unidentified local addition. Its upstream source identity and byte-level provenance are established.

## Why it remains a separate historical split

The upstream repository currently retains both:

- `data/val-00000-of-00001.parquet`, the historical `val` file, SHA-256 above.
- `data/validation-00000-of-00001.parquet`, the later `validation` file, SHA-256 `d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0`.

The historical `val` file was uploaded in the 2025-10-25 commit. The later `validation` file has its own upload history beginning 2025-10-26 and is updated in the current repository snapshot. The current dataset metadata/configuration names `train`, `validation` and `test`; the dataset-card prose still describes an older `train`, `val`, `test` split and older row counts. The current README does not list the historical `val` filename in its configured data files. <https://huggingface.co/datasets/browndw/morphoseg-en/blob/main/README.md> <https://huggingface.co/datasets/browndw/morphoseg-en/commits/main/data/validation-00000-of-00001.parquet>

The documentation is therefore internally inconsistent about the historical split's continuing role. The correct classification is `historical_upstream_val`, not `official_current_validation` and not `unknown_local_file`.

## Structural overlap remains material

The private audit found:

- 28,398 rows in the historical `val` file, with only `word` and `segments` columns.
- 2,115 exact row-hash matches against the union of current train, validation and test.
- 26,283 rows not found in any current official split by exact (word, segments) match.
- 28,388 unique words, of which 997 are absent from the current official splits.
- 25,272 words appear in current official splits but have no exact segmentation match in the historical file.
- One word has both a matching and an alternate segmentation.

These results show the historical file is not a simple copy or exact union of the current official splits. The alternate segmentation rows may be valid historical analyses, but they must not be silently merged into current training or evaluation data.

## Updated decision

1. Record the file as `historical_upstream_val` with its exact public upstream URL, commit and SHA-256.
2. Keep it separate from current `train`, `validation` and `test` splits.
3. Exclude it from default training, validation and production segmentation inputs.
4. Retain it as a research-only optional source for future human review of alternate segmentations.
5. A maintainer clarification is still useful to establish whether the historical split should remain available as a named legacy benchmark. It is no longer required to establish the file's provenance.

No lexical rows were exported, no canonical split was changed and no production data was modified.


## Re-run against the pinned Boku private snapshot (2026-12-14)

The provenance audit was rerun against private snapshot `7251b0194967b607fb8126efce2d09b7c068e7ca` using the explicit current-versus-historical split policy.

- Workflow: [49277597291](https://github.com/Bukoooooo/Boku/actions/runs/49277597291), successful.
- Head SHA: `7e3a2a341f9f58730b37f73b6f086f405dc754bc`.
- Aggregate artifact ID: `16748405037`; SHA-256: `ac1d49945bf2cf68de894c32e3a5afe4b77a626c18b699d5995bcc439f21f24c`.
- Exactly one historical `val` candidate was found. It remains outside the current `train`, `validation`, `test` union.
- The historical file is 28,398 rows and its SHA-256 remains `83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb`, confirming the previously established upstream identity.
- Exact (word, segments) row-hash overlap with the current official split union: 2,115 rows; 26,283 historical rows do not occur in the current split union.
- At the unique-word level, 28,388 historical words were found; 997 are absent from current official splits, 2,119 have at least one exact segmentation match, and 25,272 shared words have no exact segmentation match. One word has both a matching and an alternate segmentation.
- The pinned README mentions the word `val` but does not mention the extra filename. All five tracked files report the same private-snapshot commit as their last commit in the mirror.

The audit uses only metadata, hashes, schemas and aggregate overlap counts. No lexical rows or segmentation strings are exported. The historical file remains research-only and excluded from current training, validation, test and production inputs.
