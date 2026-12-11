# MorphyNet English derivational file-history and provenance snapshot

**Date:** 2026-12-11  
**Status:** upstream repository-history audit only. No Boku source data, source annotations, graph edges, or decisions are changed.  
**Boku input snapshot:** MorphyNet commit `378144f64df58c78db5245af19d16a511ccecf3a`; English TSV SHA-256 `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`.

## Verified repository history

The public upstream repository is `kbatsuren/MorphyNet`. The English derivational TSV is `eng/eng.derivational.v1.tsv`.

The GitHub commit history for this exact path returns two file-changing commits:

1. **2021-08-05, `b4293fb68c540644e3963f03a9f122d00bd00012`**, message “English derivations”. The file was added with 186,279 lines.
2. **2021-08-25, `f6cecb96a8bda785542f1c620462f0f4ca45ba86`**, message “coverage upgrade on English derivations”. The file was modified with 50,394 additions and 11,542 deletions (61,936 changed lines).

The repository's pinned 2023-04-02 commit `378144f64df58c78db5245af19d16a511ccecf3a` changes the README example table, not the English derivational TSV. The path-specific commit history contains no later TSV edit. Therefore the TSV at Boku's pinned 2023 commit is the file version last changed in the 2021-08-25 coverage-upgrade commit.

This establishes a useful snapshot lineage, but it does **not** establish when any particular anomaly first entered the file. The August 25 commit made a large-scale update, and physical row numbers are snapshot-relative. A row at line 181,953 in one version is not necessarily the same record at line 181,953 in the earlier version.

## Direct spot-check against the pinned source

GitHub's line-anchored blob view at the pinned 2023 commit returns the exact raw TSV line for row 181,953:

```text
afferentbaroafferent    baroafferent    U    U    baro    prefix
```

The same line at the 2021-08-25 file commit returns the same six fields. This confirms that this specific raw source record was already present in the 2021-08-25 version and persisted unchanged through the Boku-pinned 2023 snapshot.

At the 2021-08-05 initial-file commit, line 181,953 is instead:

```text
tectonics    seismotectonics    N    N    seismo    prefix
```

That is **not** evidence that the afferent/baroafferent record was absent in the initial version; it only demonstrates that line numbers cannot be compared across the major file revision. To establish first appearance, the complete earlier and later file blobs must be scanned by exact record content, not by line number.

## Extraction-code availability check

The MorphyNet paper cites a tool named **WiktConv** for Wiktionary conversion/extraction. A direct lookup of `https://api.github.com/repos/kbatsuren/WiktConv` returned GitHub 404 in this audit. The author's public profile and MorphyNet repository are accessible, but this lookup did not establish a public, accessible WiktConv repository, code version, or commit.

Do not infer that WiktConv never existed or that no copy exists elsewhere. The defensible status is: paper-cited tool; repository/code/version not verified from the checked public GitHub endpoint.

## What this changes in the anomaly investigation

- We now know the exact public MorphyNet file lineage and the last upstream commit that changed the English derivational TSV.
- We have confirmed at least one anomalous raw record (`afferentbaroafferent → baroafferent`) is present unchanged in the 2021-08-25 TSV and the 2023-04-02 pinned snapshot.
- We have **not** recovered the original Wiktionary revision, page wikitext, template invocation, or whether this row came from direct extraction versus cross-lingual enrichment.
- We have **not** established the first commit in which any of the 16 concatenated-source anomalies or 11 generic-placeholder records appeared.
- The 2021-08-25 commit message “coverage upgrade” is not evidence that a particular row was added by enrichment. The paper's enrichment mechanism is a separate methodological possibility, not a row-level attribution.
- The next defensible step is a content-level diff of the full August 5 and August 25 TSV blobs, followed by a historical Wiktionary revision/template lookup for any rows whose original extraction provenance can be narrowed.

## Reproducible source links

- [MorphyNet repository](https://github.com/kbatsuren/MorphyNet)
- [English derivational TSV at the Boku-pinned commit](https://github.com/kbatsuren/MorphyNet/blob/378144f64df58c78db5245af19d16a511ccecf3a/eng/eng.derivational.v1.tsv)
- [Initial English derivational TSV commit, 2021-08-05](https://github.com/kbatsuren/MorphyNet/commit/b4293fb68c540644e3963f03a9f122d00bd00012)
- [Coverage-upgrade TSV commit, 2021-08-25](https://github.com/kbatsuren/MorphyNet/commit/f6cecb96a8bda785542f1c620462f0f4ca45ba86)
- [Boku-pinned repository snapshot commit, 2023-04-02](https://github.com/kbatsuren/MorphyNet/commit/378144f64df58c78db5245af19d16a511ccecf3a)

## Decision and safety status

- Raw MorphyNet source rows changed: 0.
- Source POS values changed: 0.
- Candidate source lemmas promoted to verified source lemmas: 0.
- Proposal approvals/rejections: 0 / 0.
- Production family edges created: 0.
- Boku app files or `main` branch changed: no.
- All 188 boundary proposals remain pending.
