# Dataset upstream pin audit — 2026-12-14

## Purpose and scope

This audit strengthens reproducibility for the eight sources declared in `data/research/dataset_source_manifest_2026-12-12.json`. It records exact upstream repository commits and file-level Git blob IDs where verified, and distinguishes those from DOI/version citations and the pinned private mirror snapshot.

The private mirror remains pinned at:

- Repository: `Gwizdo/Boku-Datasets`
- Revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`
- Audit date recorded in the manifest: `2026-12-12`

The private mirror revision pins the reviewed collection as a whole. It does not, by itself, prove that every mirrored file is byte-identical to a current upstream file. Raw source payloads remain outside the public Boku repository.

## Verified source identities

| Source | Verified upstream identity | File-level identity | Remaining limitation |
|---|---|---|---|
| CatVar 2.1 | `nizarhabash1/catvar`, `master`, commit `849925e11458ee59c77175759a21d023698d2255` | `catvar21.signed`: `7d3c11b6e71425a35a1fba555595931ff334eedc`; `catvar2.prep.signed`: `9e51f3d3699d8c7f2666d13c98fec0e913f4f29f`; `English-Morph.txt`: `42412416fce41d6bc5e26c395e2c7c9e992334f5` | Repository snapshot is pinned, but CatVar is explicitly blocked: OSL 1.1 section 5 treats external network deployment of derivative works as distribution, and the README lists embedded components from WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, and LDOCE whose independent rights/compatibility are unresolved. No import or deployment until qualified review. |
| MorphyNet English | `kbatsuren/MorphyNet`, `main`, commit `378144f64df58c78db5245af19d16a511ccecf3a` | Derivational TSV: `fb0955d1a7b02f03e3e289555137d692ad972127`; inflectional TSV: `e6554a86035c5a68935236e650dabf97c3611054`. | MorphyNet derivation enrichment uses CogNet; CogNet v2.0 candidate archive is pinned at historical commit `819c3aeb373ec66621a7ea6b74ff082a91d8b03a` (archive Git blob `b09638b53749e78a643859e8aad63eb7970efe3d`) and declares CC BY-NC-SA 4.0. The paper reports 3% English enrichment; no per-row source flag is documented. Do not integrate the English derivation file into Boku until its non-commercial status and licence compatibility are reviewed; commercial use is not cleared. |
| UniMorph English | `unimorph/eng`, `master`, commit `66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b` | `eng`: `8eae5ed242e87e50f6bd182133277f50fe93cef3`; `eng.args`: `aa1f9e975d810038d7611e8eccf3c6145fbb3838`; `eng.derivations.tsv`: `16f721ea85638b32cde27b20ead61365df38d078`; `eng.segmentations`: `b1db231a4427de06992cbf590abc6326188dfc5b` | UniMorph's English derivation export is not independent confirmation of MorphyNet; the audited directed-pair overlap is documented separately. |
| Linguabase | Dataset v1.1 (November 2026), concept DOI `10.5281/zenodo.20788427`; exact Hugging Face commit `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e`. Previous v1.0 data commit `7530924830447516554bc9643d7b7b90ef6d3dd3`. Related-words repository release `v1.1.0`, tag commit `348785ea6e388c186eadf2b25fbd4c16131efad0`. | Related-words release asset SHA-256 values are pinned separately. | The 60-file private snapshot is not byte-identical to either release: 8 files match both, 12 match v1.1 only, 0 match v1.0 only, and 40 match neither. Treat it as a modified/mixed snapshot, not a verified v1.0 or v1.1 copy. A follow-up file-size comparison is running. |
| Fixie English Morpheme Segmentation Lexicon | Version 1.0, Zenodo record `24264741`, DOI `10.5281/zenodo.24264741`, published 2026-11-15; public mirror `rodrigolmirco/english-morpheme-segmentation`, exact commit `fd619a80317b66db947ca4a2b86b62dcb657c1ea`. | Zenodo exposes four files with sizes and MD5 checksums. The three source data files in the private mirror match the pinned Hugging Face commit byte-for-byte (workflow 49258928524). | Zenodo version/record identity and all four publisher file checksums are now pinned. All four Zenodo files were directly downloaded and byte-compared with the pinned Hugging Face release; all four matched. The source derives segmentations from MorphyNet and excludes MorphoLex-EN-only analyses. |
| MorphoSeg English | Original Wiktionary-derived release DOI `10.5281/zenodo.5172856`; processed dataset repository `browndw/morphoseg-en`, exact commit `b09130939d0e3fa453e50e80617f9383a0e6fd29`. | Train SHA-256 `71da0f94b1844029f2214b364eea6294280193849076f14001fec007670e0d6f`; validation SHA-256 `d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0`; test SHA-256 `6268a6db402741ee8cef0c1e71fa29135d62eed4f827e2a424870ca0b196bf60`. | All three canonical split files and the separately pinned historical `val` file were verified byte-for-byte against the immutable private mirror snapshot. |
| Etymology-DB | `droher/etymology-db`, release commit `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`. | Official release Parquet SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`, 140,335,454 bytes, 4,222,599 rows. Separate official CSV release integrity is also documented in the Etymology-DB plan. | Data is CC BY-SA 3.0; code is Apache 2.0. Data rights remain review-gated. |
| Open English WordNet | Official `2025-edition`, commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`. | Official archive SHA-256 `7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51`; all 73 JSON files matched the pinned private mirror byte-for-byte. | CC BY 4.0 and underlying Princeton WordNet notice obligations must be preserved. The 2026 release remains a separate migration review, not an automatic replacement. |

### MorphoSeg release-count clarification

The pinned processed dataset commit `b09130939d0e3fa453e50e80617f9383a0e6fd29` updates the canonical splits to:

- Train: 291,315 rows
- Validation: 36,417 rows
- Test: 36,421 rows
- Total: 364,153 rows

The dataset card text still contains an older 275,836-example split description. Use the exact pinned commit, split checksums, and inspected Parquet metadata above rather than that stale card count. The upstream commit message identifies the update as the v7 augmented-all-splits recipe. See the [exact Hugging Face commit diff](https://huggingface.co/datasets/browndw/morphoseg-en/commit/b09130939d0e3fa453e50e80617f9383a0e6fd29).

## Licence and redistribution gates

- CatVar remains blocked pending OSL 1.1 external-deployment and component-level provenance/legal review. Section 5 treats external network deployment of derivative works as distribution. Its embedded-source list includes WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, and LDOCE. Its WordNet-derived material must not be counted as independent WordNet evidence.
- MorphyNet, UniMorph English derivation, Fixie, and MorphoSeg share overlapping Wiktionary/MorphyNet lineage. They must not be treated as independent votes. CC BY-SA 3.0 attribution and share-alike obligations require a deliberate integration decision.
- Etymology-DB data and code licences remain explicitly separate. CC BY-SA 3.0 data obligations apply to data-derived outputs where required.
- Linguabase is CC0 1.0, but its own documentation warns that the data is not ground truth and includes noisy, sensitive, multi-word, and low-familiarity material. Audience and quality filters remain required.
- OEWN 2025 is CC BY 4.0 with underlying Princeton WordNet notice terms. OEWN 2026 remains under separate schema and semantic review.

## Current disposition

The manifest now validates the exact repository commits and file identities that were independently verified. It also records the exact DOI/version references for Fixie and MorphoSeg and the release-level assets verified for Linguabase.

**This does not mean all eight upstream distributions are fully byte-pinned or cleared for redistribution.** The remaining gaps are explicit: direct Fixie Zenodo-to-Hugging-Face byte comparison; proof of the exact CogNet snapshot used by MorphyNet; and source-specific redistribution review. All sources remain research-only unless their source-specific status and review gates say otherwise. No automatic vocabulary or family import is enabled.

## Validation

- Manifest validation and all 27 regression tests after Fixie/CogNet pin updates: [GitHub Actions run 49261738008](https://github.com/Bukoooooo/Boku/actions/runs/49261738008)
- Latest source-license register tests, including the explicit UniMorph derivation gate: [GitHub Actions run 49264185582](https://github.com/Bukoooooo/Boku/actions/runs/49264185582) (12 tests)
- Fixie Zenodo-to-Hugging-Face direct download and byte identity: [GitHub Actions run 49261258861](https://github.com/Bukoooooo/Boku/actions/runs/49261258861); [aggregate-only artifact](https://github.com/Bukoooooo/Boku/actions/runs/49261258861/artifacts/16739015446); 4/4 files matched.
- MorphoSeg private mirror byte verification: [GitHub Actions run 49254299079](https://github.com/Bukoooooo/Boku/actions/runs/49254299079)
- Result: manifest and rights gates passed; all 27 manifest regression tests and all 12 source-license register tests passed.
- Branch: `research/dataset-integration-2026-12-12`


## Follow-up: CogNet and Fixie evidence (2026-12-14)

### CogNet dependency in MorphyNet

The MorphyNet paper describes derivation enrichment using CogNet and reports a 3% English derivation increase. The paper's cited 8.1-million-pair resource aligns with CogNet v2.0. The CogNet v2.0 archive was added upstream at commit `819c3aeb373ec66621a7ea6b74ff082a91d8b03a`; the archive is 47,162,529 bytes and has Git blob `b09638b53749e78a643859e8aad63eb7970efe3d`. The current repository reference is commit `1601560b85a27bd42f1b463ccb9a2e4d2cab41d1`.

This improves the dependency pin from an unspecified CogNet reference to a strong, independently identifiable historical candidate. It does **not** prove that this exact archive was the precise file used in the MorphyNet build. The MorphyNet derivation TSV has no documented per-row CogNet-enrichment marker. CogNet is CC BY-NC-SA 4.0, so its possible contribution remains a separate redistribution gate; MorphyNet's top-level CC BY-SA 3.0 statement is not treated as overriding it.

### Fixie Zenodo record

The public Zenodo API confirms record `24264741`, version `1.0`, publication date `2026-11-15`, and CC BY-SA 3.0. Four record files expose publisher MD5 checksums and exact sizes:

| File | Bytes | Zenodo MD5 | SHA-256 (downloaded) |
|---|---:|---|---|
| `fixie-morpheme-segmentations.csv` | 434,767 | `1dd013695c252a271b922484c2fd3eb1` | `b2f0f6213cd735e0472e6fb97d6bd9c89cd3d6a56ba6ab407437775a0fbdf29f` |
| `fixie-morpheme-affixes.csv` | 11,164 | `d98ab2ab918beee32d2604007f121ce8` | `13ead6131452556e07eaa5babfd61625a623354d5cf87e0643efcc22007c7d31` |
| `morphology-lexicon.json` | 706,547 | `3dad8b302c21becba4d0f39bf6c74db4` | `5666b87c2f35d8a484a5fb3b0277c2e8922a212bb3593fc643c457201790d682` |
| `README.md` | 3,453 | `f34103b15a19f90cf85b194a4e5e759d` | `4d9f2a6df5042f6157a6166f4656092693ca53df9bcbf4c020f9344551d724c0` |

The direct download-and-byte comparison is complete: all four Zenodo files passed publisher MD5 and byte-size checks, and all four matched the pinned Hugging Face files byte-for-byte. The computed SHA-256 values above are recorded alongside the publisher MD5 values. The private mirror's three data files were separately byte-verified against that same immutable Hugging Face commit.

- Public metadata/checksum audit: [workflow 49260902210](https://github.com/Bukoooooo/Boku/actions/runs/49260902210)
- Direct Zenodo-to-Hugging-Face file-integrity workflow: [run 49261258861](https://github.com/Bukoooooo/Boku/actions/runs/49261258861); [aggregate-only artifact](https://github.com/Bukoooooo/Boku/actions/runs/49261258861/artifacts/16739015446). All 4/4 files matched.
