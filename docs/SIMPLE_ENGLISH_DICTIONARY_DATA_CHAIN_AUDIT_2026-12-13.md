# Simple English Dictionary data-chain provenance audit

**Date:** 2026-12-13  
**Branch:** `research/dataset-integration-2026-12-12`  
**Status:** Evidence audit only. Not legal advice, a licence compatibility opinion, or redistribution clearance.

## Scope

This audit follows the existing Boku legacy-source entries for `nightblade9/simple-english-dictionary` and `tusharlock10/Dictionary`. It checks what the pinned upstream repositories actually document about the dictionary data, not just their repository-level licence labels.

## Reproducible source evidence

### Repackaging repository: nightblade9/simple-english-dictionary

Reviewed commit: `f862723761f803c1f4dbc9ac1e632a07dbcc8255`.

- The root `LICENSE` is MIT, copyright 2021 nightblade9.
- The README says the files are output files from `tusharlock10/Dictionary`, uploaded to Dropbox.
- It identifies the Dropbox archive as `data.7z` and attributes the Dropbox upload to the Tushar repository, with a parenthetical Stack Overflow reference.
- It describes the repository's `data/` directory as the individual raw files from Tushar, broken out by letter, and the `processed/` files as merged/filtered versions.
- The README explains the repackaging and filtering workflow, but does not identify the original dictionary publisher, original licence, source edition, or rights basis for the individual entries.

Pinned files:
- [README at reviewed commit](https://github.com/nightblade9/simple-english-dictionary/blob/f862723761f803c1f4dbc9ac1e632a07dbcc8255/README.md)
- [MIT LICENSE at reviewed commit](https://github.com/nightblade9/simple-english-dictionary/blob/f862723761f803c1f4dbc9ac1e632a07dbcc8255/LICENSE)

### Referenced repository: tusharlock10/Dictionary

Reviewed commit: `feb3a96c0c32c82bf24d633f628e18839d88a3e6`.

- The root `LICENSE` is MIT, copyright 2019 Tushar Jain.
- The README at the reviewed commit contains only the heading `# Dictionary`; it does not document the source, author, edition, compilation method, or licence of the dictionary entries.
- The repository-level MIT licence therefore provides evidence about the repository's declared terms, but the reviewed README does not explain whether the author created all entry content, had permission to redistribute it, or included third-party material under separate terms.

Pinned files:
- [README at reviewed commit](https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/README.md)
- [MIT LICENSE at reviewed commit](https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/LICENSE)

## Findings and limits

1. The chain from Boku's named Simple English Dictionary source to the Tushar repository and then to a Dropbox-hosted archive is documented by the repackaging README.
2. The MIT notices and copyright lines at both GitHub repositories are verified at the pinned commits.
3. The reviewed Tushar README does not establish the provenance or rights of the dictionary-entry corpus.
4. The reviewed Simple English Dictionary README does not establish the provenance or rights of the underlying entries either. It documents copying, merging and filtering, not authorship or licensing of the source corpus.
5. The referenced Stack Overflow URL is a secondary pointer in the README, not a substitute for an identifiable upstream dataset licence or creator declaration. The available evidence in this audit does not establish the identity or licence of the original corpus.
6. A repository-level MIT declaration should not be silently interpreted as proof that every third-party entry in a data archive is owned by the repository author or can be relicensed under MIT. This is an unresolved provenance question, not a finding that infringement occurred.

## Required disposition

- Keep both legacy manifest entries at `data_chain_rights_confirmation_required`.
- Retain both repository-level MIT notices and identify the full repackaging chain in Boku's notices.
- Do not describe the Dropbox-origin corpus as independently verified MIT data.
- Do not redistribute, republish, or use this corpus in a public data package until the original corpus source and rights basis are documented or qualified review confirms the applicable grant.
- If the original source cannot be identified, record the data chain as unresolved rather than inferring permission from repository visibility, a Dropbox link, or the MIT files.

## Evidence needed to close the gate

A satisfactory follow-up should establish, with primary evidence:

- the original dictionary's publisher/creator and source title or edition;
- the exact archive/file version that was uploaded to Dropbox;
- the terms under which the original entries were created and distributed;
- whether the Tushar repository author had authority to grant MIT terms over the data, including any third-party content;
- whether the Simple English Dictionary repackaging author received or relied on that grant; and
- whether Boku's specific use and redistribution are covered, including any required attribution or notices.

A written statement from the relevant data author/rightsholder with a clear description of the corpus and rights scope, or a traceable original licence/source archive, would materially improve the evidence. A bare repository-level MIT badge is insufficient to close the corpus provenance question.

## Relationship to existing records

This audit supplements:
- `data/research/legacy_third_party_source_manifest_2026-12-13.json`;
- `docs/DATASET_LICENSE_REVIEW_2026-12-13.md`;
- `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md`.

No manifest rights status is upgraded by this report. No raw dictionary data, production content, website file, or `main` branch file was changed.


## Exact archive locator and secondary-link check (2026-12-13)

A fresh read of the pinned repackaging README exposed the exact external locators, which should be preserved in the evidence chain:

- Dropbox archive URL recorded by the README: https://www.dropbox.com/s/qjdgnf6npiqymgs/data.7z?dl=1
- Stack Overflow pointer recorded beside it: https://stackoverflow.com/a/54982015/

The README presents Stack Overflow only as the context for the Dropbox upload ("c/o Stack Overflow"). The link is not itself a dataset licence or a primary declaration of authorship. The current public lookup did not return a verifiable answer body for that exact Stack Overflow answer ID, so this audit does not infer what it contains or treat it as corroboration. The Dropbox URL identifies an archive locator, but a locator alone does not establish the archive's creator, edition, date, contents integrity, or redistribution terms. The archive's original data source and rights chain therefore remain unresolved.

Follow-up evidence should prioritize an independently verifiable copy/hash and metadata for the exact `data.7z` archive, plus a primary statement or original licence from the corpus creator/rightsholder. If the archive cannot be obtained and matched to the files in the Tushar repository, document that gap rather than treating the two repositories' MIT files as sufficient evidence.


## Independent public reference to the same Dropbox archive (2026-12-13)

A separate Stack Overflow answer (question 66639014, answer 66715411) independently links the exact Dropbox URL recorded in the Tushar generator and Simple English Dictionary README. It describes the archive as the Tushar dictionary data and reproduces the entry structure at a high level. This corroborates that the Dropbox URL was publicly circulated as the Tushar dictionary download, but it is not the exact Stack Overflow answer ID cited by the Simple English Dictionary README (54982015), and it does not identify the original corpus creator, source edition, or data licence. It is secondary provenance evidence only.

The public lookup attempted to open both the exact Dropbox URL and the README-cited Stack Overflow answer URL, but this research interface returned an inaccessible/internal-error response for each. That result is a limitation of this lookup path, not proof that either URL is unavailable to ordinary users. No archive bytes were obtained, no checksum or archive inventory was established, and no claim is made about the archive's current availability or contents. Keep the Dropbox-origin corpus at `data_chain_rights_confirmation_required`.

Evidence: [independent Stack Overflow answer 66715411](https://stackoverflow.com/a/66715411); [exact Dropbox archive locator](https://www.dropbox.com/s/qjdgnf6npiqymgs/data.7z?dl=1).
