# Source-license compatibility and notice handling

## Pinned source licenses

| Source | Version / revision | Declared license | Required handling |
|---|---|---|---|
| MorphyNet English derivational subset | Pinned source file SHA recorded in the research artifacts | CC BY-SA 3.0 | Preserve attribution and ShareAlike obligations for adaptations. |
| Open English WordNet | 2025 core edition; commit `dc343f2683279ecbb13fab4e2fd778d7b162d287` | CC BY 4.0 plus the underlying Princeton WordNet 3.1 notice | Attribute both OEWN and Princeton; retain the pinned `WNDB_License.txt` notice. |
| Linguabase | v1.1; pinned dataset revision `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e` | CC0 1.0 as declared by the dataset | No copyright or database-right restrictions claimed by the source declaration; retain provenance and revision details. |

## Compatibility and distribution

Creative Commons distinguishes a **collection** of separate, independently identifiable works from an **adaptation/remix** that blends source material into a new work. That distinction can depend on the applicable copyright law and jurisdiction. For a collection, each source component keeps its own license and must be attributed. If the combination is an adaptation of ShareAlike material, ShareAlike applies to the adaptation and the adapter's license must be the same or compatible. CC's compatibility guidance permits BY and BY-SA material to be remixed, with the more restrictive ShareAlike terms governing the adaptation. CC BY-SA 3.0 also permits use of a later version of the BY-SA license for an adaptation.

Practical handling for Boku:

1. Keep raw source datasets and source-specific derived artifacts separately identifiable.
2. Preserve per-record source name, revision, source-row identifiers, and license provenance.
3. Keep the MorphyNet-derived relationship data under its applicable ShareAlike obligations if it is an adaptation.
4. Retain OEWN attribution and the Princeton WordNet 3.1 notice with OEWN-derived material.
5. Do not apply Boku's website-code license automatically to third-party data.
6. Before distributing a merged data artifact, determine whether it is a collection or an adaptation and confirm the correct adapter's license. Obtain legal review if the intended distribution model is unclear.

## Correct OEWN notice file

The workflow now downloads the exact `WNDB_License.txt` from the pinned OEWN 2025 commit to `data/sources/OEWN-2025-WNDB_License.txt`. The separate `data/sources/WordNet-LICENSE.txt` is the Princeton WordNet 3.0 notice used with the independent WordNet 3.0 validation source. It is not a substitute for the OEWN 2025 / WordNet 3.1 notice.

## References

- MorphyNet source and license: https://github.com/kbatsuren/MorphyNet
- Open English WordNet 2025 release: https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition
- Pinned OEWN license notice: https://raw.githubusercontent.com/globalwordnet/english-wordnet/dc343f2683279ecbb13fab4e2fd778d7b162d287/WNDB_License.txt
- Linguabase dataset card: https://huggingface.co/datasets/linguabase/linguabase
- Creative Commons guidance on collections, adaptations, and compatibility: https://creativecommons.org/course/cc-cert-edu/unit-4-using-cc-licenses-and-cc-licensed-works/4-4-remixing-cc-licensed-work/
- Creative Commons BY-SA compatibility list: https://creativecommons.org/compatible-licenses/

This is a research note, not legal advice. No production data or website licensing decision is made by this audit.
