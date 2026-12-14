# Boku third-party notice and upstream licence gap audit

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Scope: public repository notice coverage for third-party data already identified in the Boku README and research source manifest.

This is a provenance and documentation audit, not a legal opinion or licence compatibility determination.

## Findings

### 1. Top English word lists

- Boku README identifies `david47k/top-english-wordlists` as the redistributed compilation source for Google Books Ngram English frequency ordering.
- The upstream README explicitly says the compilation is licensed under Creative Commons Attribution 3.0 Unported (CC BY 3.0).
- Reviewed upstream default-branch commit: `b7585f32cee8e140001054ad5b0bbf373245c360` (2020-07-06).
- The repository root did not expose a separate `LICENSE` file at the reviewed ref; the README itself supplies the CC BY 3.0 declaration.
- Resolved on this research branch: the CC BY 3.0 attribution and source revision are now included in `THIRD_PARTY_NOTICES.md`.

Action completed on the research branch: `THIRD_PARTY_NOTICES.md` now identifies the compilation repository, the upstream Google Books Ngram dataset (English 20120701, years 1950-2012), the CC BY 3.0 licence link, and Boku's derived frequency-ordering use. The exact upstream repository and reviewed commit are retained.

### 2. Simple English Dictionary

- Boku README identifies `nightblade9/simple-english-dictionary` as the source of dictionary definitions and says its data files are repackaged from `tusharlock10/Dictionary`.
- Reviewed `nightblade9/simple-english-dictionary` default-branch commit: `f862723761f803c1f4dbc9ac1e632a07dbcc8255` (2024-07-08).
- That repository has a root MIT `LICENSE` (copyright 2021 nightblade9). Its README explicitly says its data files are output files from the `tusharlock10/Dictionary` repository, which were uploaded to Dropbox.
- Reviewed `tusharlock10/Dictionary` default-branch commit: `feb3a96c0c32c82bf24d633f628e18839d88a3e6` (2020-01-06). GitHub identifies the repository's root licence as MIT.
- The upstream data README is minimal and does not separately explain the origin or rights of the imported dictionary corpus.
- Both repository-level MIT notices have now been added to `THIRD_PARTY_NOTICES.md` on this research branch. The separate unresolved issue is whether the Dropbox-origin dictionary corpus itself is fully covered by those repository-level licences.

Caution: the presence of an MIT licence in both repositories is evidence about those repository distributions, but it does not by itself settle the provenance or copyright status of every upstream dictionary entry repackaged from Dropbox. Keep the two repositories and their commits in the provenance record. A rights reviewer should confirm the scope of the MIT grants for the bundled data before the dictionary dataset is treated as cleared for redistribution.

Documentation action completed on the research branch: both repository attributions, both MIT notices and the repackaging chain are now described in `THIRD_PARTY_NOTICES.md`. The remaining task is rights confirmation for the underlying Dropbox-origin corpus. Do not attribute the dictionary corpus solely to nightblade9.

## Simple English Dictionary WordNet dependency refinement (2026-12-15)

The pinned Tushar Dictionary generator directly queries `nltk.corpus.wordnet` and writes synset definitions, examples, POS, lemma names, antonyms and hypernym-derived context into JSON records. NLTK's standard `wordnet` package is Princeton WordNet 3.0, but the exact historical NLTK runtime/corpus archive and the Dropbox output archive are not pinned. The MIT repository notices therefore do not independently settle the extracted corpus rights or Princeton notice obligations.

Tushar repository issue #2, opened 2023-05-16, asks whether the data source is compatible with the repository MIT licence. It remained open with no public comments when checked on 2026-12-15. This is not a legal answer. Keep both dictionary sources at `data_chain_rights_confirmation_required`.

Detailed evidence and safeguards: `docs/SIMPLE_ENGLISH_DICTIONARY_WORDNET_DEPENDENCY_AUDIT_2026-12-15.md`.

## Repository-level gap

- The research branch has no root `LICENSE` file at the inspected ref.
- `THIRD_PARTY_NOTICES.md` currently contains notices for pysyllables/CMU pronunciation-derived syllable counts, syllpos/Brown POS wordlists, and Princeton WordNet lexical POS data.
- The Simple English Dictionary/Tushar Dictionary repository notices are now present; corpus-rights confirmation remains pending.
- The eight private dataset licences and obligations are separately tracked in `data/research/dataset_source_manifest_2026-12-12.json`; this notice audit does not replace that per-assertion source provenance.

## Remaining actions after notice additions

1. Ask the project owner/qualified rights reviewer to confirm the scope of the MIT repository grants and the underlying Dropbox-origin corpus in the Simple English Dictionary/Tushar repackaging chain. The Moby-derived wordlist lineage and count discrepancy are documented separately in `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`.
2. Keep the `syllpos` Brown-derived wordlists at `data_chain_rights_confirmation_required`; its MIT notice covers code, not automatically the extracted Brown Corpus wordlists. CMU-derived pronunciation counts remain a separate lineage.
3. Review whether the absence of a root project licence is intentional. Do not create a blanket project licence or imply that it relicenses third-party data.
4. Keep CC BY-SA 3.0 and OSL 1.1 dataset partitions separately attributed; this report does not clear those sources for redistribution.
5. Preserve the WordNet 3.1 data / Princeton WordNet 3.0 notice evidence, but obtain qualified review of attribution and notice treatment under Boku's selected distribution model.

The CMU, top-English and two Simple English Dictionary repository notices were added to `THIRD_PARTY_NOTICES.md` on the research branch after verification. No third-party source data or production dictionary content was changed.


### WordNet release/licence reconciliation

The `moos/wordnet-db` README explicitly says the package contains WordNet 3.1 core database files (and shows library version 3.1.13), while the repository's bundled `LICENSE` is headed **WordNet Release 3.0** and reproduces the Princeton University WordNet 3.0 notice. The package README says the package code is MIT and points to the separate Princeton notice for the data. Boku uses the WordNet lexical index data, not the package code as a separately distributed software dependency. Keep the data under the Princeton notice, do not apply the package MIT licence to the database, and request confirmation from the source maintainer or rights reviewer about the 3.1 data/3.0 notice pairing. The discrepancy remains open.

## Machine-readable notice and rights-state reconciliation (2026-12-13)

The legacy third-party source manifest was compared directly with the active `THIRD_PARTY_NOTICES.md`. All seven manifest entries have `notice_status: present`, and each source is identifiable in the notice file. This confirms notice-file coverage only; it does not establish that every underlying data corpus is cleared for redistribution.

| Source | Notice state | Rights state | Remaining interpretation |
|---|---|---|---|
| top-english-wordlists | present | notice_present | CC BY 3.0 attribution is recorded; preserve upstream compilation and Google Books Ngram provenance. |
| pysyllables | present | notice_present | MIT notice is present; CMU-derived syllable data has its separate upstream notice. |
| CMU Pronouncing Dictionary | present | notice_present | Custom redistribution conditions and disclaimer are present. |
| syllpos | present | notice_present | Existing MIT notice remains present. |
| Simple English Dictionary | present | data_chain_rights_confirmation_required | Repository-level MIT notices do not independently clear the Dropbox-origin corpus. |
| Tushar Dictionary | present | data_chain_rights_confirmation_required | Underlying dictionary-entry provenance and rights remain unconfirmed. |
| wordnet-db | present | release_version_reconciliation_required | Boku README identifies WordNet 3.1 while the included Princeton notice is headed WordNet Release 3.0. |

The manifest validator's latest regression run [49091035088](https://github.com/Bukoooooo/Boku/actions/runs/49091035088) passed 7 tests. The manifest intentionally keeps `notice_status` separate from `rights_status`; no rights status was upgraded by this cross-check. No licence file, production data, website content or branch merge was changed.


## Validator coverage hardening (2026-12-13)

A cross-manifest validator audit found that the research-source validator pinned each source's `licence_id`, and the legacy validator checked notice markers and rights states, but neither also pinned the human-readable licence declaration. A description could therefore drift while its stable identifier or notice marker still passed.

The validators now compare the exact reviewed licence declaration for all eight research datasets and all seven legacy sources. Regression tests deliberately mutate each source's licence description and require validation failure. The legacy notice validator also checks source-specific repository links and key licence/notice text, including both the WordNet 3.1 data identification and the separately reproduced WordNet Release 3.0 notice. Regression tests remove every declared marker in turn and require validation failure. The research manifest workflow passed with 20 tests; the legacy manifest workflow passed with 9 tests. The legacy fixture was aligned with the reviewed source-specific declarations after its first test run exposed the fixture mismatch. These checks improve manifest integrity only: they do not establish legal compatibility, grant rights clearance, or upgrade any source's rights status.


## Legacy source identity pinning (2026-12-13)

The legacy source validator now pins the exact upstream repository URL and reviewed 40-character revision for each of the seven bundled/legacy sources. This prevents a manifest edit from silently switching the reviewed source repository or commit while retaining a syntactically valid SHA. Regression tests mutate both fields for every source and require validation failure. The first workflow run used the prior fixture version and failed because its generic example URLs/revisions no longer matched the newly pinned identities; the fixture was then updated to use the reviewed manifest identities. The corrected workflow [49096784071](https://github.com/Bukoooooo/Boku/actions/runs/49096784071) passed all 10 tests. This pins provenance references; it does not re-fetch upstream content, certify legal rights, or resolve the WordNet data/notice release discrepancy.


## Eight-source research manifest identity pinning (2026-12-13)

The eight-source validator now pins each source's reviewed name, attribution declaration and lineage group, in addition to its licence name and identifier. It also pins the exact recorded upstream snapshot fields for Etymology-DB (repository, commit, Parquet SHA-256, byte count and row count) and Open English WordNet (2025 edition, commit and archive SHA-256). Regression tests mutate each declaration and each pinned snapshot field and require validation failure. The corrected workflow [49096952076](https://github.com/Bukoooooo/Boku/actions/runs/49096952076) passed all 22 tests. This protects the reviewed manifest from silent metadata drift; it does not independently re-download the private dataset, re-verify upstream licence grants, or clear any review gate.


## Research-source disposition pinning (2026-12-13)

The eight-source validator now also pins each dataset's reviewed research disposition. This prevents a manifest edit from silently changing a source from a review-pending or specifically qualified state to an unqualified status such as `approved`. The regression test attempts that mutation for all eight sources. Workflow [49097047509](https://github.com/Bukoooooo/Boku/actions/runs/49097047509) passed all 23 research manifest tests. The legacy source identity validator remains green at [49096784071](https://github.com/Bukoooooo/Boku/actions/runs/49096784071), with 10 tests passed. These are integrity checks on documented dispositions, not legal or linguistic approval.


## Private research snapshot identity pinning (2026-12-13)

The eight-source validator now pins the private Hugging Face repository name, exact dataset revision and audit date in the manifest snapshot block. This prevents a valid-looking but different 40-character revision from silently replacing the dataset snapshot that was inspected. Regression tests mutate each snapshot identity field and require validation failure. Workflow [49097129119](https://github.com/Bukoooooo/Boku/actions/runs/49097129119) passed all 24 research manifest tests. This is a manifest consistency safeguard; it does not independently retrieve or re-audit a new private revision.


## Notice-file CI trigger coverage (2026-12-13)

A workflow trigger audit found that the legacy notice validator ran when its manifest, validator or tests changed, but not when `THIRD_PARTY_NOTICES.md` itself changed. That left a gap where an edit could remove a required notice marker without automatically running the check. The legacy workflow now includes `THIRD_PARTY_NOTICES.md` in its push path filters. The workflow triggered on the workflow-file change and passed [run 49097233017](https://github.com/Bukoooooo/Boku/actions/runs/49097233017), including all 10 tests. Future notice-file edits on this research branch will trigger the validator. This is CI coverage, not a change to notice content or rights status.


## Legacy rights/notice disposition pinning (2026-12-13)

The legacy validator now pins both `rights_status` and `notice_status` for all seven sources. In particular, the two Dropbox-origin dictionary repositories remain gated for data-chain rights confirmation, and WordNet remains gated for its data-release/notice-version reconciliation. Regression tests attempt to change every source's rights or notice disposition and require validation failure. The corrected workflow [49097385693](https://github.com/Bukoooooo/Boku/actions/runs/49097385693) passed all 11 tests. An initial test fixture mutation used `notice_present` for a source already carrying that status; the fixture was corrected to a genuinely different allowed status and the rerun passed. No source rights were cleared.


## Duplicate declaration integrity checks (2026-12-13)

A further review found that the research manifest validator compared UniMorph's feature-specific lineage declarations through a dictionary and compared Etymology-DB relation-label arrays through sets. Those comparisons could silently accept repeated entries when the set of distinct values was unchanged. The validator now rejects duplicate or non-string UniMorph feature declarations and duplicate/non-string Etymology-DB symmetric and structural relation labels. Regression tests exercise both duplicate cases. The research manifest workflow [49098193051](https://github.com/Bukoooooo/Boku/actions/runs/49098193051) passed all 26 tests. This is a manifest-integrity improvement only; it does not change source lineage, licence status, or review disposition.


## Normalizer attribution and CatVar export-gate reconciliation (2026-12-13)

A cross-check found normalizer attribution strings had drifted from the reviewed source manifest, and the general normalizer exposed a runtime environment-variable override for CatVar JSONL export despite CatVar's pending OSL 1.1 review disposition. Attribution constants have been aligned with the manifest; Etymology-DB data/code licensing remains explicitly split; UniMorph's dataset-level lineage remains `mixed` with explicit feature-specific lineage on every assertion call. The CatVar runtime override has been removed and its graph assertion kinds are unconditionally withheld by the export policy. Focused policy tests passed in [49098770775](https://github.com/Bukoooooo/Boku/actions/runs/49098770775). Full details and current integrated-workflow status are recorded in [the normalizer provenance and export-gate audit](NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md). No licence status or release approval changed.


## WordNet 3.1 data / 3.0 notice evidence refresh (2026-12-13)

A direct source-file comparison now narrows the existing WordNet discrepancy:

- Boku `main:word-metadata.json` identifies the POS source as Princeton WordNet **3.1** in both `_sources.partsOfSpeech` and `_sources.partsOfSpeechWordNet` (file blob `e81eab01d0dd5ba106d930a83ea929957392fc04`).
- Boku `main:THIRD_PARTY_NOTICES.md` labels the data WordNet 3.1 but reproduces a notice headed **WordNet Release 3.0** (blob `3f3f9d88f95dd699a0704c5f83ca54a4d476960e`).
- The reviewed upstream `moos/wordnet-db` revision is `9e5cbc56523450c50d6655c8ba47bcb9fabf7935` (2019-12-31). Its README says the package contains WordNet 3.1 core database files downloaded from Princeton's current-version page and shows `version: '3.1'` / package `3.1.14`. The upstream `index.js` also sets `exports.version = '3.1'`.
- At that same upstream revision, `package.json` declares the wrapper package as MIT, while its separate `LICENSE` file begins `WordNet Release 3.0` and reproduces the Princeton WordNet 3.0 notice. The upstream README itself distinguishes the MIT package from the Princeton database notice.

**What this establishes:** Boku's metadata and the upstream package identify the database as WordNet 3.1; the notice text distributed beside it is explicitly the WordNet 3.0 notice. It does not establish that the actual database files are WordNet 3.0, nor that the 3.0 notice is legally sufficient for the 3.1 data. The package's MIT declaration must not be treated as an MIT licence for Princeton's database.

**Next evidence needed:** written clarification from the upstream package maintainer and/or Princeton rights contact identifying the correct licence/notice applicable to WordNet 3.1 and whether the bundled 3.0 notice is intended to cover it. Until then, preserve the existing notice, keep the release-version reconciliation gate open, and do not upgrade the source's rights status or publish a new data package on the assumption that the mismatch is harmless.

Source references:
- [Boku word metadata](https://github.com/Bukoooooo/Boku/blob/main/word-metadata.json)
- [Boku third-party notices](https://github.com/Bukoooooo/Boku/blob/main/THIRD_PARTY_NOTICES.md)
- [wordnet-db README at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/README.md)
- [wordnet-db package.json at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/package.json)
- [wordnet-db index.js at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/index.js)
- [wordnet-db bundled LICENSE at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/LICENSE)

This is provenance evidence only, not legal advice or rights clearance.


## Princeton license-scope clarification from official documentation (2026-12-13)

A follow-up review of Princeton's current WordNet license page refines the interpretation above. Princeton states that its license is available as the `LICENSE` file in **any downloaded version** of WordNet, and the page publishes the text titled **WordNet 3.0 license**. The upstream `moos/wordnet-db` README identifies its database files as WordNet 3.1 and explicitly points to its bundled Princeton LICENSE; its bundled file is headed WordNet Release 3.0. This means the 3.0 title is the name/version of the published license text and is not, by itself, evidence that the database files are actually 3.0 or that the upstream package paired the wrong notice with 3.1 data.

Current best-supported interpretation: Boku's POS data are identified as WordNet 3.1, and the WordNet 3.0 license text appears to be the Princeton notice intentionally supplied for downloaded WordNet versions, including the 3.1 database package. Do not describe the data as WordNet 3.0. Keep the source attribution and exact Princeton notice. The legacy manifest's formal rights state remains unchanged pending the project's qualified review; this research note is not a legal opinion or a rights-status upgrade.

Primary evidence:
- [Princeton WordNet license page](https://wordnet.princeton.edu/license-and-commercial-use): says the license is available as the `LICENSE` file in any downloaded WordNet version and publishes the WordNet 3.0 license.
- [wordnet-db README at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/README.md): identifies the core DB files as WordNet 3.1 and points to the Princeton LICENSE.
- [wordnet-db LICENSE at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/LICENSE): reproduces the WordNet Release 3.0 text.
- [Boku word metadata](https://github.com/Bukoooooo/Boku/blob/main/word-metadata.json): identifies the POS data source as WordNet 3.1.

This narrows the previous release/notice concern: it is a version-label distinction in the license text, not proof of a mismatched dataset release. The formal rights-review gate is retained conservatively.


### WordNet evidence supersession (2026-12-13)

The WordNet row above and the earlier statement that the data/notice discrepancy remains unresolved are superseded by the source-chain refinement recorded in `docs/DATASET_LICENSE_COMPATIBILITY_REVIEW_2026-12-13.md`. Boku identifies WordNet 3.1 data; the reviewed upstream package identifies its database files as 3.1 and supplies Princeton's WordNet Release 3.0 license text; Princeton's official license page says the license file is supplied with downloaded WordNet versions. This supports an intentional pairing, not proof of a wrong data release. Retain the Princeton data notice and do not apply the wrapper's MIT package licence to the database. Keep qualified rights review pending; no rights status is upgraded.


## Syllpos Brown Corpus data-chain clarification (2026-12-13)

A source-level recheck refines the earlier syllpos notice assessment:

- The pinned `mewo2/syllpos` revision is `768ded57432b8f1724fa42f7b851b73bcfbf7456`. Its recursive Git tree contains `LICENSE.md` (blob `99687e878e39f18f5ca5816a3f564b410409ef33`), not a root file named `LICENSE`.
- The exact `LICENSE.md` text says, "This code is licensed under the MIT License" and reproduces Martin O'Leary's 2015 MIT notice. This verifies a code licence, not necessarily a licence for every data file in the repository.
- The pinned README says the wordlists are "taken from" the Brown University Standard Corpus of Present-Day American English. It separately says the syllable counts are taken from CMU Pronouncing Dictionary pronunciations.
- The Brown Corpus Manual (Francis and Kucera, revised 1979) states that copies of corpus tapes are not to be made for use outside the holding institution without written permission, and restricts reproduction of corpus samples. This is a primary historical source, but it does not by itself settle the legal status of the much smaller extracted wordlists in `syllpos`.
- Boku's previous notice wording said both the syllpos code and wordlists were MIT-licensed. That wording overstates the evidence. The active notice now limits the MIT statement to the repository code and explicitly leaves Brown-derived wordlist rights unresolved.

**Disposition:** `syllpos` now has `rights_status: data_chain_rights_confirmation_required` while its notice remains present. The validator and its fixtures pin this disposition. Do not redistribute the Brown-derived wordlists until a qualified reviewer confirms the applicable rights or an appropriate permission is obtained. The separate CMU-derived syllable-count chain remains documented under the CMU redistribution notice; no conclusion about the Brown wordlist rights is inferred from the CMU terms.

Evidence:
- [Pinned syllpos README](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/README.md)
- [Pinned syllpos LICENSE.md](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/LICENSE.md)
- [Pinned syllpos repository tree](https://github.com/mewo2/syllpos/tree/768ded57432b8f1724fa42f7b851b73bcfbf7456)
- [Brown Corpus Manual, revised 1979](https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM)
- [CMUdict upstream LICENSE at reviewed revision](https://github.com/cmusphinx/cmudict/blob/74790861f652b15e4ac49015a90074ad62a27690/LICENSE)

This is a source-provenance correction, not legal advice or rights clearance.


## Google Books Ngram source-terms cross-check (2026-12-13)

The top-English compilation's provenance has now been checked against Google's own Ngram Viewer documentation:

- At the pinned `david47k/top-english-wordlists` revision `b7585f32cee8e140001054ad5b0bbf373245c360`, the README identifies Google Ngram English dataset version 20120701 and states that the compilation is licensed under CC BY 3.0.
- Google's official Ngram Viewer information page identifies the English 2012 dataset by persistent identifier `googlebooks-eng-all-20120701` and says Ngram Viewer graphs and data may be freely used for any purpose, with acknowledgement of Google Books Ngram Viewer and a link to the Ngram Viewer appreciated.
- The upstream wordlist README also cautions that the lists may require filtering for a particular use. This is a data-quality warning, not a licence restriction.

**Disposition:** retain the CC BY 3.0 attribution for the top-English compilation and acknowledge Google Books Ngram Viewer as the underlying source. The official Google statement provides direct support for the source's stated broad reuse position. The manifest's `notice_present` status is unchanged; this evidence does not grant a Boku-wide licence or affect the separate rights gates for other sources.

Evidence:
- [Pinned top-English README](https://github.com/david47k/top-english-wordlists/blob/b7585f32cee8e140001054ad5b0bbf373245c360/README.md)
- [Google Books Ngram Viewer official information and release notes](https://books.google.com/ngrams/info)

This is a source-terms evidence update, not legal advice or a blanket clearance of other datasets.


## Current-state reconciliation after syllpos rights correction (2026-12-13)

The earlier machine-readable notice/rights table in this audit is a historical snapshot and is superseded for `syllpos` by the later Brown Corpus source-chain finding above and the current legacy manifest. The current disposition is:

| Source | Current rights state | Current notice state |
|---|---|---|
| top-english-wordlists | `notice_present` | present |
| Simple English Dictionary | `data_chain_rights_confirmation_required` | present |
| Tushar Dictionary | `data_chain_rights_confirmation_required` | present |
| pysyllables | `notice_present` | present |
| CMU Pronouncing Dictionary | `notice_present` | present |
| syllpos / Brown-derived wordlists | `data_chain_rights_confirmation_required` | present |
| wordnet-db | `release_version_reconciliation_required` | present |

The `syllpos` validator expectation and every test fixture that asserts its rights disposition now use the data-chain confirmation gate. This corrects a stale test-fixture expectation left behind after the status change; it does not alter the status back to `notice_present`. The MIT code notice remains present, while the Brown-derived data rights remain unresolved.


## pysyllables to CMUdict direct-input provenance (2026-12-13)

A source-chain check of the pinned pysyllables revision `e1950ac306975f5d197bca7ad5ed9b0c680b0fb2` found that its README describes a syllable-count dictionary derived from CMU pronunciations, but its generation script reveals the direct input:

- `scripts/download_syllable_counts.sh` downloads `https://raw.githubusercontent.com/Alexir/CMUdict/master/cmudict-0.7b`.
- `scripts/prepare_syllable_counts.py` counts phoneme tokens whose final character is a stress digit and emits the bundled `pysyllables/syllable-counts.txt`.
- The exact historical direct-input file is pinned to Alexir/CMUdict commit `19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa`, with GitHub blob SHA `7efeb18b5bd77083f7b0db67f9133f3fbac453eb`. Its header identifies Carnegie Mellon University copyright and includes CMU source/binary redistribution conditions.
- The Alexir repository has a separate root BSD-3-Clause licence file. Its repository-level licence is not substituted for the CMU terms embedded in the dictionary data file.
- The previously recorded `cmusphinx/cmudict` revision remains canonical project context, but it was not the URL directly used by the pinned pysyllables generation script.

The legacy manifest now records this actual direct-input file snapshot under the CMU source record, and the validator pins the repository, revision, path, blob SHA and generation-script URL. The active notice distinguishes the direct mirror from canonical project context and explains that the script's `master` URL is mutable. No rights status was upgraded: this provenance correction is not a legal opinion or redistribution clearance. Future regeneration should use an explicitly pinned input commit rather than the mutable script URL.


## syllpos generator and dual-source data lineage (2026-12-13)

The pinned `syllpos` `generate.py` script was inspected directly. It imports `nltk.corpus.brown` and `pronouncing`, calls `pronouncing.init_cmu()`, derives syllable counts from `pronouncing.pronunciations`, and groups `brown.tagged_words()` into POS/syllable wordlists. This confirms that the generated wordlists combine Brown Corpus lexical/POS material with CMU pronunciation-derived syllable counts. The generator does not declare or lock versions for NLTK, the Brown corpus download, or `pronouncing`, and does not pin a CMUdict file revision. Therefore the exact generation environment is not reproducible from the pinned syllpos repository alone.

The manifest and active notice now identify the generator script and dual-source lineage. The MIT licence remains a code licence only. Brown-derived wordlist rights remain `data_chain_rights_confirmation_required`; CMU pronunciation attribution/redistribution terms remain separately documented. No rights clearance or automatic data approval is inferred.


The combined CMUdict and syllpos source-chain validation workflow [49117993453](https://github.com/Bukoooooo/Boku/actions/runs/49117993453) passed. The source-provenance validator returned valid and all 13 manifest tests passed, including exact-input and generator-script mutation tests. Earlier intermediate runs failed first on notice-marker wording and then on a fixture missing the newly required syllpos script field; both were corrected before this passing run.


## WordNet 3.1 embedded data notice reconciliation (2026-12-13)

The pinned `moos/wordnet-db` tree was inspected beyond its README and root `LICENSE`:

- README identifies the core database as WordNet 3.1 and package version 3.1.14. `package.json` declares MIT for the Node.js package; README separately directs readers to the Princeton notice for the database.
- The pinned repository contains `WNdb-3.1.tar.gz` (9,899,949 bytes; Git blob SHA `a4e4acba2841e1245d1e88368346ff563500bca1`).
- Eight dictionary data/index files embed the Princeton terms and `WordNet 3.1 Copyright 2011` notice: `data.adj`, `data.adv`, `data.noun`, `data.verb`, `index.adj`, `index.adv`, `index.noun` and `index.verb`. `index.sense` contains index records and does not begin with that header.
- The root `LICENSE` remains headed WordNet Release 3.0 / Copyright 2006, despite the README's 3.1 description and the embedded 3.1 notices. This upstream inconsistency is not erased or silently treated as resolved.

`THIRD_PARTY_NOTICES.md` now reproduces the 3.1 / 2011 database notice actually embedded in the data files, identifies the archive blob and package version, separates package-code MIT from database terms, and flags the stale root LICENSE mismatch. The manifest records these file-level facts. The rights state remains `release_version_reconciliation_required`; this is a provenance/documentation correction, not a legal opinion or redistribution clearance.


## Tushar Dictionary generator and NLTK WordNet 3.0 lineage (2026-12-13)

A source-code inspection found a further upstream dependency not captured by the repository-level MIT notices:

- At pinned Tushar revision `feb3a96c0c32c82bf24d633f628e18839d88a3e6`, `data_maker.py` imports `nltk.corpus.wordnet as wn`, reads a local `words.txt`, and calls `wn.synsets(word)`. It derives definition text, POS, hypernym context, examples, synonyms and antonyms from WordNet synsets and lemmas.
- The pinned Tushar repository tree does not contain `words.txt`, the generated data directory, a requirements/lockfile or a pinned NLTK corpus version. Its `dictionary.py` references a Dropbox `data.7z` archive, and the Simple English Dictionary README identifies its JSON files as outputs from that Tushar repository and links the same archive.
- The pinned NLTK data registry snapshot `550b6625bcef1f2abff2ff770a5a0d272c9c6b2a` identifies the standard NLTK corpus package `wordnet` as version 3.0, with Princeton University copyright and the Princeton WordNet licence. The registry records package SHA-256 `cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59`.
- This supports WordNet 3.0 as the standard/default dependency expected by the unversioned import, but does not prove that this exact archive hash or NLTK runtime was used when the Dropbox data was generated.
- The Dropbox archive bytes were not independently retrieved or hashed in this audit. This is a verification limitation, not a claim that the link is expired.

The manifest now records the pinned generator script, the NLTK default WordNet 3.0 registry snapshot and its package checksum, and the unverified Dropbox archive reference. The active notice now includes a separate Princeton WordNet 3.0 data notice, distinct from the WordNet 3.1 database notice in the separate `moos/wordnet-db` source record. The Simple English Dictionary and Tushar Dictionary rights states remain gated. The MIT repository notices do not resolve the provenance of `words.txt`, the archive, or the generated WordNet-derived records.

Primary evidence: [Tushar data_maker.py](https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/data_maker.py), [Tushar dictionary.py](https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/dictionary.py), [Simple English Dictionary README](https://github.com/nightblade9/simple-english-dictionary/blob/f862723761f803c1f4dbc9ac1e632a07dbcc8255/README.md), [pinned NLTK data registry](https://github.com/nltk/nltk_data/blob/550b6625bcef1f2abff2ff770a5a0d272c9c6b2a/index.xml), [Princeton WordNet licence](https://wordnet.princeton.edu/license-and-commercial-use).


### Recovered Tushar `words.txt` and exact Moby source match

The source wordlist was not merely absent from the current Tushar tree. Git history allowed recovery and exact identity verification:

- Tushar's initial commit `bd85104c4db5e1f6a45913f4974cc323a2dee150` contains `words.txt` (4,862,976 bytes; Git blob SHA `57afd41899b593a8795d6fd3c798266bca0ccea4`). Tushar deleted it in commit `1025f88ba8497602f93fc1bfa476f24b11417d30`.
- That blob SHA is exactly identical to `dwyl/english-words` `words.txt` at commit `37e6fe53d6a3c14f5a2864285f82f1cacc74915f`. The files are byte-for-byte identical, not just similar word sets.
- The pinned dwyl README says it extracted the wordlist from InfoChimps' archived "Word List - 350,000+ Simple English Words" dataset and explicitly says copyright still belongs to the original source. The dwyl repository's Unlicense file therefore must not be treated as an independent grant over this source dataset.
- The InfoChimps ICSS metadata identifies the dataset as Moby Word II / Moby Words II by Grady Ward. It records that the documentation/software/database are public-domain material by grant from Grady Ward in January 2001, and separately records a Project Gutenberg request to include the full header file or the schema credit. The associated Project Gutenberg header says not to remove the header and not to edit it without written permission.
- The Tushar copy omits the Moby/Project Gutenberg header. The exact Dropbox output archive and the generated records remain unverified.

The manifest now pins both the recovered Tushar blob and the byte-identical dwyl source revision. The active notice records the Moby/Grady Ward and Project Gutenberg chain and the missing-header issue. This materially narrows provenance, but does not resolve the legal scope of the public-domain grant, Project Gutenberg attribution/header conditions, or redistribution rights in the downstream generated dictionary. Keep both Simple English Dictionary and Tushar Dictionary gated pending qualified review.


The expanded legacy-source validator workflow [49119164089](https://github.com/Bukoooooo/Boku/actions/runs/49119164089) passed. The manifest validator returned `valid: true`, and all 16 manifest tests passed, including mutation tests for the NLTK WordNet 3.0 dependency and the exact recovered Moby-derived `words.txt` blob. No redistribution clearance was granted.


Additional historical confirmation: Tushar's initial commit contains both `exp.py` and `words.txt` in the same tree. The initial `exp.py` blob (`e43bd862deadcf0e2a09fbef48f0b124f301775b`) is byte-identical to the later `data_maker.py` blob, confirming that the recovered wordlist was co-present with the generator that reads it. The manifest and validator now pin this co-presence snapshot as well as the byte-identical Moby-derived wordlist.


The final Tushar source-chain workflow [49119361520](https://github.com/Bukoooooo/Boku/actions/runs/49119361520) passed. The manifest validator returned `valid: true` and all 17 tests passed, including mutation coverage for the original generator/wordlist co-presence snapshot.


Historical NLTK registry cross-check: the NLTK `index.xml` snapshot dated 2018-10-20 (`d0704bafcaa5c189fffb53fec222b77acc9b2992`) predates Tushar's initial 2019-03-04 commit. It already lists the standard `wordnet` package as version 3.0 with Princeton copyright and MD5 `b3f38606f626e54c6f060548546f71f0`, matching the current registry. This strengthens the inference that the original unversioned `nltk.corpus.wordnet` import resolved to WordNet 3.0 at the time. It still does not prove the exact NLTK runtime or corpus archive used on the generator machine.


The historical NLTK registry evidence and Tushar generator lineage remain pinned by passing workflow [49119509245](https://github.com/Bukoooooo/Boku/actions/runs/49119509245): source validator `valid: true`; all 17 manifest tests passed. Rights clearance remains false.


Moby source-count reconciliation remains open: the recovered Tushar/dwyl `words.txt` contains 466,547 non-empty entries, while the pinned InfoChimps ICSS metadata describes 354,984 single words and the Moby Word II header separately lists additional categories such as compounds, acronyms, names and crossword entries. The original InfoChimps spreadsheet/archive payload was not retrieved for a row-by-row comparison. Therefore the exact Tushar list is proven identical to the dwyl list, and dwyl declares an InfoChimps/Moby source, but it is not proven that all 466,547 entries correspond only to the 354,984 single-word subset. This is an additional source-content reconciliation item, not a reason to infer broader rights.


The Moby count-discrepancy validation workflow [49119832037](https://github.com/Bukoooooo/Boku/actions/runs/49119832037) passed: manifest valid and all 18 tests passed, including a mutation test that prevents the 466,547 versus 354,984 count discrepancy from being silently removed.


### Moby source-list category reconciliation update (2026-12-13)

The recovered Tushar/Dwyl `words.txt` input was compared against all 15 word-list files in the pinned Moby Words II mirror `elitejake/Moby-Project` commit `0a780d8d6a83909f9538b01aba8c6848b6689935`; the Constitution text file was excluded. The union contains 601,642 distinct normalized entries, of which 466,049 are shared with the 466,544 distinct Tushar/Dwyl entries. Thus 99.89% of the recovered input occurs in the Moby word-list union and 495 entries remain unmatched. 111,095 entries that were absent from Moby `SINGLE.TXT` occur in other Moby categories. This is strong set-level corroboration of the Moby/InfoChimps attribution, but not byte identity with the original archive and not proof that all downstream generated dictionary content has the same rights. The original InfoChimps spreadsheet/archive and Tushar Dropbox output archive remain unverified. Keep the existing rights state `data_chain_rights_confirmation_required`; do not treat this evidence as legal clearance. See `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md` for exact comparison rules and per-file counts.


## Moby source reconciliation and legacy-manifest CI refresh (2026-12-13)

The Moby source-count and lineage evidence is consolidated in `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. It distinguishes the official 354,984-entry `SINGLE.TXT` subset from the 15-category Moby word-list union, records the 466,049 / 466,544 overlap and 495 unmatched distinct entries, and adds the primary Project Gutenberg public-domain-by-grant statement and Infochimps header/schema-credit request. The Tushar `words.txt` source is recovered and byte-identically matched to the pinned dwyl blob; the exact Dropbox output and historical generation environment remain unverified. No legal status changed.

The active `THIRD_PARTY_NOTICES.md` was refreshed to remove stale wording about the recovered input being unknown and to preserve the remaining generation-time corpus/archive gaps. The legacy source manifest validation workflow [49128884140](https://github.com/Bukoooooo/Boku/actions/runs/49128884140) completed successfully after the notice update; all 18 tests passed, including the exact Tushar/Moby blob, initial generator/input co-presence, Moby count-discrepancy and WordNet source-chain checks. This validates manifest and notice consistency, not legal clearance or the truth of historical generation claims beyond the pinned evidence.


## Brown Corpus restrictions and NLTK distribution classification (2026-12-13)

A primary Brown Corpus Manual copy hosted by Michigan State University reproduces the corpus's copyright restrictions. It states that the corpus selections are largely copyrighted, restricts copying corpus tapes without written permission from Brown University's Department of Linguistics, limits print-outs to bona fide non-profit research, restricts reproduction of samples beyond short fair-use extracts without individual copyright-holder permission, and requires permission for public use by commercial publishers and other non-academic organisations. It separately states that the tagged corpus is copyrighted in its entirety by W. N. Francis and Henry Kucera and that permission from a copyright holder is required before any part is reproduced in any form.

The NLTK data project's own dataset licence index classifies the `brown` and `brown_tei` packages under **Non-commercial Use Only / Educational Use**, not under its public-domain or general freely-redistributable groups. NLTK's corpus-contribution guidance also says contributors must ensure they have permission to redistribute a corpus and document that permission. This independently corroborates that the NLTK package location or NLTK software licence cannot be treated as an unrestricted grant for Brown-derived material.

For Boku, this is stronger evidence of a material restriction relevant to the `syllpos` Brown-derived POS wordlists. It does not determine whether a transformed word/tag inventory containing no corpus passages is itself within the Brown Corpus restrictions, nor does it establish a separate licence for the extracted list. Keep `syllpos` at `data_chain_rights_confirmation_required`, and do not redistribute its Brown-derived POS wordlists until the specific extraction and intended Boku use are reviewed by the rightsholder or qualified counsel. The CMU pronunciation-derived syllable counts are a distinct data chain and are not covered by this Brown finding.

Primary references:
- Brown Corpus Manual, Section 5, hosted by Michigan State University: https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM
- NLTK data dataset licence index: https://github.com/nltk/nltk_data/blob/gh-pages/DATASET-LICENSES.md
- NLTK corpus contribution guidance: https://github.com/nltk/nltk/wiki/Adding-a-corpus

This narrows the evidence gap but does not change any rights status or provide legal clearance.


## WordNet 3.1 registry corroboration and manifest validation (2026-12-13)

The NLTK data registry separately lists package id `wordnet31`, version 3.1, with Princeton's WordNet 3.1 / Copyright 2011 notice and a Princeton database licence declaration. Its `wordnet31.zip` entry provides SHA-256 `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`. This is version-specific corroboration only; it does not prove that Boku's legacy WordNet files came from that exact archive.

The pinned `moos/wordnet-db` package still identifies its data as 3.1 and embeds the 3.1/2011 notice in eight database files, while its root `LICENSE` is headed 3.0/2006. The Princeton page currently presents the 3.0 text. Boku retains the 3.1 notice in `THIRD_PARTY_NOTICES.md` and keeps the legacy source at `release_version_reconciliation_required` pending qualified review. The wrapper package's MIT code licence is not treated as the database licence.

The manifest refresh triggered workflow [49129957084](https://github.com/Bukoooooo/Boku/actions/runs/49129957084), which reported a valid manifest, seven pinned legacy sources, no rights clearance, and 18 passing tests. This is a technical consistency check only. No rights status changed.


### Brown tagged-corpus extraction path clarified (2026-12-14)

The pinned `syllpos/generate.py` was inspected directly at commit `768ded57432b8f1724fa42f7b851b73bcfbf7456`. It imports `nltk.corpus.brown`, iterates `brown.tagged_words()`, strips Brown tag suffixes, and writes wordlists grouped by POS tag and CMU-derived syllable count. The pinned README explicitly says the POS tags form part of the Brown Corpus and describes the resulting wordlists as taken from that corpus. This confirms that the POS component is extracted from Brown's tagged representation, while the syllable-count component is separately sourced from CMU pronunciations.

The Brown Corpus Manual distinguishes untagged Forms A/B from tagged Form C. Its copyright section states that the tagged corpus is copyrighted in its entirety by W. N. Francis and Henry Kucera and that permission from a copyright holder must be obtained before any part of the tagged corpus is reproduced. NLTK's current data registry separately labels its `brown` package for non-commercial use; the NLTK dataset licence index classifies `brown` and `brown_tei` as non-commercial/educational use. These statements are not interchangeable licences and should not be collapsed into an MIT grant for the `syllpos` code.

This evidence sharpens the source chain but does not decide whether the transformed word/tag inventory is legally a reproduction, whether a separate permission covers that extraction, or what rights attach to the CMU-only syllable counts. Keep `syllpos` at `data_chain_rights_confirmation_required`; preserve the separate CMU lineage and require qualified review of the Brown-derived POS wordlists before redistribution.

Evidence: [pinned syllpos generator](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py), [pinned syllpos README](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/README.md), [Brown Corpus Manual](https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM), [NLTK data registry](https://github.com/nltk/nltk_data/blob/gh-pages/index.xml), and [NLTK dataset licence index](https://github.com/nltk/nltk_data/blob/gh-pages/DATASET-LICENSES.md).

No source rights status was upgraded. No corpus payload, private lexical records, production vocabulary, main branch, merge, rebase or deployment changed.


## Syllpos historical CMU package route investigated (2026-12-14)

The pinned `mewo2/syllpos` source commit is dated 2015-10-24. Its generator imports `pronouncing`, initializes CMU pronunciations, and consumes `pronouncing.pronunciations`; it does not identify a package version or lock its dependencies. PyPI's version-specific page for `pronouncing` 0.1.2, released 2015-06-23, explicitly says that a full copy of the CMU Pronouncing Dictionary is included in that distribution. The source archive was 912.8 kB and PyPI publishes SHA-256 `9d55afd69f27e2220524af19c6dc0e781c4fccd70b2bdea510dd8551f1fe103c`. The later 0.2.0 release history says that dictionary data was removed from the package in favor of a dependency on David L. Day's `cmudict` package on 2018-07-01.

This establishes a historically available CMU-bearing package candidate that predates the reviewed syllpos commit. It does not establish that the generator installed 0.1.2, that the package archive checksum above was the actual installed distribution, or which exact CMU dictionary file/version was inside the package. The CMU data notice remains distinct from the pronouncing wrapper-code licence. The manifest now records this as `historical_candidate_not_confirmed`; it is not a new clearance or a confirmed dependency. Brown-derived POS data remains a separate dependency and its rights state remains `data_chain_rights_confirmation_required`.

Evidence: [syllpos pinned generator](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py), [syllpos pinned commit metadata](https://api.github.com/repos/mewo2/syllpos/commits/768ded57432b8f1724fa42f7b851b73bcfbf7456), [PyPI pronouncing 0.1.2](https://pypi.org/project/pronouncing/0.1.2/), and [pronouncing release history](https://pronouncing.readthedocs.io/en/latest/history.html).

No rights status changed. No raw corpus payload, private lexical record, production vocabulary, main branch, merge, rebase or deployment changed.


## Superseding WordNet 3.1 notice-chain correction (2026-12-14)

The earlier interpretation in this document that the WordNet 3.0 title may simply be the license-text version intentionally supplied for WordNet 3.1 is superseded by the later source-file inspection. The pinned `moos/wordnet-db` package identifies its database as WordNet 3.1; eight of its nine database/index files embed a Princeton WordNet 3.1 / Copyright 2011 notice, while the package root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry corroborates a 3.1/2011 notice and a package checksum, but does not prove the exact historical archive used by Boku. Princeton's official page publishes the 3.0 license text. Preserve both pieces of evidence, do not relabel the database as 3.0, and keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. The wrapper package's MIT licence is not a database licence. This correction does not change any rights status or grant redistribution permission.


## Current notice coverage and rights-state snapshot (2026-12-14)

The current legacy source manifest records `notice_status: present` for all seven reviewed legacy sources. This means the notice file has source-identifiable coverage; it does not mean that the underlying data are cleared for redistribution. Current rights states are:

| Source | Notice status | Rights status |
|---|---|---|
| top-English wordlists | present | notice_present |
| pysyllables | present | notice_present |
| CMU Pronouncing Dictionary | present | notice_present |
| Simple English Dictionary | present | data_chain_rights_confirmation_required |
| Tushar Dictionary | present | data_chain_rights_confirmation_required |
| syllpos | present | data_chain_rights_confirmation_required |
| WordNet database | present | release_version_reconciliation_required |

The Brown-derived POS data in `syllpos` and CMU-derived pronunciation counts are separate lineages. The `pronouncing` 0.1.2 distribution is recorded only as a historically plausible, unconfirmed candidate. Do not infer that it was the actual generator dependency or that its wrapper-code licence covers CMU dictionary data.

WordNet correction: the pinned `moos/wordnet-db` package identifies WordNet 3.1 data and eight of nine database/index files embed a Princeton 3.1 / Copyright 2011 notice. Its root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but not Boku's historical archive. Keep `wordnet_db` at `release_version_reconciliation_required`; the package's MIT wrapper licence is not a database licence. This current statement supersedes earlier interpretations in this report that treated the issue as only a title distinction.

The eight research datasets remain separately governed by their source-specific licences and review states. CatVar remains excluded from export pending OSL 1.1 review. Notice coverage and automated manifest validation do not substitute for qualified rights review, editorial approval, or a distribution-model decision. No rights state changed in this audit.

## Syllpos Brown and CMU dependency separation (2026-12-14)

The active `THIRD_PARTY_NOTICES.md` now states explicitly that the pinned syllpos generator has two distinct data paths: `brown.tagged_words()` supplies Brown-derived POS forms, while `pronouncing.init_cmu()` / `pronouncing.pronunciations` supplies CMU-derived syllable counts. The syllpos repository does not pin either the NLTK/Brown corpus archive or the `pronouncing` package version. PyPI `pronouncing` 0.1.2 remains a historically plausible CMU-bearing candidate only, not a confirmed installed dependency. This is separate from the pysyllables generator's directly pinned CMUdict 0.7b input.

The notice now also distinguishes the MIT licence for syllpos code from the rights position for extracted Brown data, records the Brown Corpus Manual's Form C copyright/permission statement and the current NLTK registry's non-commercial declaration, and retains `data_chain_rights_confirmation_required` for Brown-derived POS data. CMU-derived syllable counts remain a separate lineage. No rights status was upgraded and no dataset was cleared for redistribution.


## Research-dataset attribution coverage expansion (2026-12-14)

The root `THIRD_PARTY_NOTICES.md` now has a separate research-dataset attribution section for MorphyNet English, UniMorph English, Fixie, MorphoSeg English, Etymology-DB, Open English WordNet, Linguabase and CatVar. This supplements rather than replaces the seven legacy-source notices above.

The additions preserve these boundaries:

- MorphyNet, UniMorph derivation reformat and Fixie share the MorphyNet derivation lineage; Fixie is a dependent segmentation/annotation resource, not an independent derivation-edge source.
- UniMorph inflection and segmentation remain separate feature lineages.
- MorphoSeg English and Etymology-DB remain separate Wiktionary-derived partitions with distinct datasets and uses.
- Open English WordNet's README identifies both Princeton WordNet and Taboo WordNet as incorporated material. Its CC BY 4.0 notice is not treated as replacing applicable upstream notices.
- Linguabase's CC0 declaration is recorded alongside the unresolved table-level provenance of third-party inputs.
- CatVar is named for provenance transparency only and is explicitly marked withheld, not distributable.

Source links were checked against upstream public materials. Fixie's dataset page explicitly requests credit to Fixie and MorphyNet; MorphoSeg's dataset card requests credit to both the processed dataset and its Zenodo source; UniMorph's English README declares Wikipedia as source and CC BY-SA 3.0; Etymology-DB separates CC BY-SA 3.0 data from Apache 2.0 code; OEWN's README states CC BY 4.0 and identifies Princeton WordNet and Taboo WordNet material; Linguabase's current dataset documentation declares CC0 1.0.

Two exact source-revision gaps remain explicit in the notices: the MorphyNet and UniMorph English revisions corresponding to Boku's private snapshot are not yet pinned. No commit was inferred from current upstream repository history. The MorphyNet/CogNet enrichment question, the Linguabase upstream-source question, MorphoSeg source-assets rights, and all other open legal gates remain unresolved.

This closes a documentation-coverage task only. It does not change any manifest rights status, establish licence compatibility, approve redistribution, or authorize production import. No private dataset payload or production vocabulary was changed.


## Open English WordNet / Taboo Wordnet notice-chain refinement (2026-12-14)

The Boku-pinned OEWN README identifies Taboo Wordnet among incorporated material. The OEWN 2022 release notes state that the release added links and terms from Taboo Wordnet. The Taboo Wordnet repository's first-release XML file explicitly declares CC BY 4.0 in its `Lexicon` metadata, and its generator writes the same licence URL. There is no separate root LICENSE file at the inspected commit, but the XML is an explicit resource-level licence declaration.

The Taboo Wordnet paper identifies J-Lex as an input and describes researchers providing material they could not release themselves for incorporation into Japanese Wordnet. This is consistent with the Taboo resource's own CC BY 4.0 declaration but does not independently establish every underlying permission or the exact scope of Taboo-derived material in Boku's English-only OEWN subset.

The root notice now records the Taboo Wordnet citation and CC BY 4.0 resource-level declaration alongside OEWN and Princeton WordNet attribution. LIC-13 was added to the human review action register to confirm the declaration's authority/scope for the J-Lex input and identify the material present in Boku's subset. This is not a conclusion that the source is unlicensed or incompatible. The review remains open; no rights status was upgraded. See `docs/OEWN_TABOO_WORDNET_UPSTREAM_NOTICE_REVIEW_2026-12-14.md`.

## MorphoSeg raw candidate provenance gap strengthened (2026-12-14)

The source-assets dataset's first public commit (2026-03-20 13:24 UTC) predates the public `morph_parser` repository's initial commit (2026-03-20 14:16 UTC), whose tree contains only `.gitignore` and `LICENSE`. The candidate-consuming/publishing scripts appear publicly on 2026-03-23. Thus the source-assets repository's provenance statement is not backed by a publicly visible generator or source manifest at the time of publication. The raw candidate generator and original upstream source chain remain unknown; no source-assets MIT data clearance is inferred. See `docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md`.

## MorphyNet / CogNet licence caveat added (2026-12-14)

The MorphyNet notice now identifies the CogNet v2 CC BY-NC-SA 4.0 declaration, MorphyNet's separate CC BY-SA 3.0 declaration, the version-specific 3% English enrichment statistic, the lack of row-level provenance, and the conditional compatibility concern. This closes the notice-documentation gap for the known dependency but does not resolve whether the enrichment is Adapted Material or protected database extraction. LIC-14 remains open.

## CogNet v2 upstream-source notices (2026-12-14)

The root MorphyNet notice now identifies CogNet v2's UKC/PanLex/EWN/Wiktionary source chain, PanLex's current database-level CC BY-NC-SA 4.0 declaration and commercial permission requirement, the 2014 CC0 snapshot statement and source-level caveat, and the later 2023 UKC CC BY-NC-SA catalogue record. The exact 2021 snapshots and source-to-record mapping remain unresolved under LIC-15. Notice coverage is improved; this does not establish that any specific PanLex or UKC source record is present in Boku's MorphyNet-derived data.
