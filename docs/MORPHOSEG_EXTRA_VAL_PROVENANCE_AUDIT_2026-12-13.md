# MorphoSeg extra validation-file provenance audit

Date: 2026-12-13  
Private dataset revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Audit run: `49054494670`

## Expanded file-history result

The audit now calls Hugging Face `get_paths_info(..., expand=True)`. The expanded metadata resolves the last-commit information for all five tracked files:

| File | Last commit | Last commit date |
|---|---|---|
| train-00000-of-00001.parquet | `7251b0194967b607fb8126efce2d09b7c068e7ca` | 2026-12-12 13:54:27 UTC |
| validation-00000-of-00001.parquet | `7251b0194967b607fb8126e7ce2d09b7c068e7ca` | 2026-12-12 13:54:27 UTC |
| test-00000-of-00001.parquet | `7251b0194967b607fb8126efce2d09b7c068e7ca` | 2026-12-12 13:54:27 UTC |
| val-00000-of-00001.parquet | `7251b0194967b607fb8126efce2d09b7c068e7ca` | 2026-12-12 13:54:27 UTC |
| README.md | `7251b0194967b607fb8126efce2d09b7c068e7ca` | 2026-12-12 13:54:27 UTC |

All five files therefore share the same repository snapshot commit. The commit metadata does not distinguish the extra `val` file from the three named official splits, and cannot establish that the file was part of the upstream official release. The README mentions a validation split in general but does not name `val-00000-of-00001.parquet`.

## Structural and content overlap evidence

The extra file has 28,398 rows and only two columns, `word` and `segments`. The official train, validation and test files each have seven columns, including role labels, original segments, source and subcategory.

- Exact row-hash overlap with the union of official splits: 2,115 rows.
- Rows not found in any official split by exact (word,segments) match: 26,283.
- Unique words in the extra file: 28,388.
- Unique words absent from all official splits: 997.
- Unique words present in official splits but with no exact segmentation match: 25,272.
- Only 2,119 unique words have any exact segmentation match; one word has both a matching and an alternate segmentation.

These figures establish that the extra file is not a simple copy or exact union of the official splits. They do not establish whether the extra rows are valid alternate analyses, an earlier/later dataset version, or an unofficial export.

## Decision

Keep the extra `val` file excluded from all production and training inputs. Continue using only the three README-named official splits. Reconsider the extra file only if the upstream maintainer confirms its release role and supplies provenance or documentation that explains its distinct schema and alternate segmentations.

The expanded metadata improves the audit trail but does not remove the provenance blocker. No lexical rows were exported and no production data was modified.
