# MorphyNet and UniMorph upstream revision reconciliation

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Private source snapshot audited by Boku: `Gwizdo/Boku-Datasets` revision `7251b0194967b607fb8126efce2d09b7c068e7ca`

## Purpose and limits

This report narrows the historical upstream revision candidates for the English MorphyNet and UniMorph files used in Boku's private research snapshot. It distinguishes a matching row count and a plausible upstream Git revision from proof of byte identity. The private dataset payload is not copied into this report. No rights status is upgraded and no source is approved for redistribution.

## 1. MorphyNet English derivations

The MorphyNet repository history identifies two relevant commits to `eng/eng.derivational.v1.tsv`:

| Commit | Date | Commit message | File Git blob SHA | Lines | Data rows |
|---|---|---|---|---:|---:|
| [`b4293fb68c540644e3963f03a9f122d00bd00012`](https://github.com/kbatsuren/MorphyNet/commit/b4293fb68c540644e3963f03a9f122d00bd00012) | 2021-08-05 | English derivations | `dfb469020f420bc1b13aefd3691605a58f4e4626` | 186,280 | 186,279 |
| [`f6cecb96a8bda785542f1c620462f0f4ca45ba86`](https://github.com/kbatsuren/MorphyNet/commit/f6cecb96a8bda785542f1c620462f0f4ca45ba86) | 2021-08-25 | coverage upgrade on English derivations | `fb0955d1a7b02f03e3e289555137d692ad972127` | 225,132 | 225,131 |

The Boku inventory reports 225,131 rows for its English MorphyNet derivation input. This exactly matches the data-row count of the 2021-08-25 revision and is inconsistent with the earlier 2021-08-05 revision's smaller 186,279-row file. The later commit is therefore the strongest currently identified historical revision candidate.

**Boundary:** matching row count does not prove byte identity, order identity or exact source revision. Boku's private source payload was not available for a direct byte-for-byte comparison in this step. The manifest currently pins the private Hugging Face snapshot but does not pin the corresponding MorphyNet Git commit. Record the later commit as a candidate, not a verified source revision.

The MorphyNet README at the later commit names English Wiktionary among its sources and declares CC BY-SA 3.0. The 2021 paper's CogNet enrichment stage remains a separate unresolved rights-chain question. The exact CogNet snapshot used by MorphyNet is not established here.

## 2. UniMorph English file-level history

The UniMorph English repository's 2023-02-16 merge commit [`66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b`](https://github.com/unimorph/eng/commit/66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b) is a useful common-tree candidate. At that commit, the following files are present:

| File | Last file-history commit identified | Date | Blob SHA at 2023-02-16 tree | Lines |
|---|---|---|---|---:|
| `eng.derivations.tsv` | [`3538b936ffa2a513d8b34b9a0780b67435069a37`](https://github.com/unimorph/eng/commit/3538b936ffa2a513d8b34b9a0780b67435069a37) | 2022-05-08 | `16f721ea85638b32cde27b20ead61365df38d078` | 225,132 |
| `eng.args` | [`16b384ff4d0db4b56f7b9bbe3ad6ecaa9c63e538`](https://github.com/unimorph/eng/commit/16b384ff4d0db4b56f7b9bbe3ad6ecaa9c63e538) | 2023-02-15 | `aa1f9e975d810038d7611e8eccf3c6145fbb3838` | 115,524 |
| `eng.segmentations` | [`2d2da0e53b03fd9604f2ec3b321002c8732aa626`](https://github.com/unimorph/eng/commit/2d2da0e53b03fd9604f2ec3b321002c8732aa626) | 2022-07-27 | `b1db231a4427de06992cbf590abc6326188dfc5b` | 649,595 |

The `eng.derivations.tsv` file in this tree has 225,132 lines, matching the MorphyNet later revision's line count. The Boku audit previously found that the UniMorph English derivation file is a near-copy/reformat of the MorphyNet derivation export. This confirms the shared derivation lineage and explains why the two files must not be counted as independent evidence.

The README at the 2023-02-16 tree states: Source: Wikipedia; License: CC BY-SA 3.0. Preserve that repository-level declaration and source attribution. UniMorph's derivation reformat remains in the shared MorphyNet derivation lineage; its inflection and segmentation files remain separate UniMorph feature lineages.

**Boundary:** the common-tree commit is a candidate snapshot, not a verified Boku upstream revision. The Boku private files were not byte-compared with the three upstream Git blobs here. The source manifest pins the private dataset snapshot but does not yet identify the exact upstream UniMorph commit.

## 3. Attribution and evidence-counting consequences

1. Keep MorphyNet English and UniMorph English derivation reformat in the same `morphynet-unimorph-english-derivations` lineage group.
2. Do not count the matching 225,131-row derivation tables as independent corroboration.
3. Keep UniMorph `eng.args` inflection paradigms and `eng.segmentations` separate from derivation.
4. Preserve the UniMorph README's Wikipedia source attribution in addition to its CC BY-SA 3.0 licence link.
5. Preserve MorphyNet's English Wiktionary provenance and its separate CogNet-enrichment review.
6. Do not replace the private Hugging Face snapshot revision with a guessed public Git revision. The exact source-file bytes must be compared before either candidate can be upgraded to verified.

## 4. Remaining work

- Obtain the exact private source files or their trusted content digests through the authorized private-data workflow and compare them with the candidate upstream Git blobs.
- If the hashes differ, identify the precise source revision or transformation rather than selecting the nearest row-count match.
- Add verified upstream commit/blob identities to the source manifest only after byte-level or equivalent provenance evidence exists.
- Keep LIC-02 and LIC-07 open for the CC BY-SA 3.0 database-rights and CogNet enrichment questions.
- Keep all human linguistic review and production gates unchanged.

## Result

The MorphyNet 2021-08-25 revision and UniMorph 2023-02-16 common-tree revision are now documented as strong historical candidates with file-level blob identities and row counts. Neither is certified as the exact upstream snapshot used by Boku. This is a provenance narrowing milestone, not a rights clearance or production approval.
