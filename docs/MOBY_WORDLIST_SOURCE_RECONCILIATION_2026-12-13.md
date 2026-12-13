# Moby Word II input-list reconciliation

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Scope: compare the recovered Tushar/Dwyl input list with the documented Moby Word II single-word list. This is provenance research only; it does not clear rights or approve production use.

## Pinned input under review

The recovered Tushar `words.txt` is byte-identical to `dwyl/english-words` at revision `37e6fe53d6a3c14f5a2864285f82f1cacc74915f` (Git blob SHA `57afd41899b593a8795d6fd3c798266bca0ccea4`; 4,862,976 bytes). It contains 466,547 non-empty entries and 466,544 distinct entries after trimming line whitespace and lowercasing for set comparison. Three duplicate entries occur in the file.

The Tushar initial commit `bd85104c4db5e1f6a45913f4974cc323a2dee150` contains this `words.txt` alongside `exp.py`; the script reads the list and its blob is byte-identical to the later `data_maker.py`. This establishes the generator/input co-presence, not the exact historical execution environment or output archive.

## Moby single-word reference

Project Gutenberg's official Moby Word II documentation (eBook 3201) states that `single.txt` contains 354,984 single words and distinguishes it from separate acronym, common-word, compound-word, crossword, name, place and other lists. The official file directory exposes `single.txt` separately from those other files:

- Documentation: https://www.gutenberg.org/files/3201/3201-h/3201-h.htm
- Official file directory: https://www.gutenberg.org/files/3201/files/
- Official `single.txt`: https://www.gutenberg.org/files/3201/files/single.txt

For reproducible full-file set comparison, a public Moby Words II mirror was used: `elitejake/Moby-Project`, `Moby Words II/SINGLE.TXT`, Git blob SHA `a90a64b0e0d1a5920237413f88c440d51f4a37d7`, 3,712,691 bytes. The same blob is present as `fordsfords/moby_words_2/single.txt`. The mirror contains 354,984 non-empty rows and 354,983 distinct normalized entries (one duplicate). Its beginning and ending entries align with the official Project Gutenberg file as rendered by the official file endpoint. The full mirror blob was not independently hash-compared with the official Project Gutenberg endpoint, so it is treated as a reproducible mirror, not as a cryptographically verified official download.

## Set comparison

Comparison normalization: trim surrounding whitespace, lowercase, retain punctuation and internal whitespace exactly, then compare distinct strings as sets. No stemming, spelling correction, tokenization, or fuzzy matching was applied.

| Measure | Count |
|---|---:|
| Recovered Tushar/Dwyl `words.txt` rows | 466,547 |
| Recovered Tushar/Dwyl distinct normalized entries | 466,544 |
| Moby `SINGLE.TXT` rows in pinned mirror | 354,984 |
| Moby `SINGLE.TXT` distinct normalized entries | 354,983 |
| Distinct entries shared by both lists | 354,954 |
| Distinct entries only in Tushar/Dwyl list | 111,590 |
| Distinct entries only in Moby single-word list | 29 |

Arithmetic reconciles exactly:
- 466,544 Tushar/Dwyl distinct entries = 354,954 shared + 111,590 Tushar/Dwyl-only.
- 354,983 Moby single-list distinct entries = 354,954 shared + 29 Moby-only.

## Interpretation

1. The recovered Tushar/Dwyl list is **not** the Moby `single.txt` list. The difference is not explained by duplicate rows alone.
2. The 466,547-entry list must not be described as a copy of the 354,984-entry single-word subset. Its byte-identical upstream file is described by the Dwyl README as extracted from an InfoChimps/Moby source, but that attribution does not prove that every entry belongs to the Moby single-word file.
3. The 111,590 Tushar/Dwyl-only distinct entries and 29 Moby-single-only distinct entries are aggregate comparison results. Raw lexical forms were not written to the public repository or artifact.
4. This comparison does not determine whether the Tushar/Dwyl-only entries came from other Moby categories, later additions, transformation, or a different extraction. The original InfoChimps spreadsheet/archive and the exact Dropbox output archive remain unverified.
5. The Project Gutenberg documentation lists several other Moby files separately. A complete category-union comparison is a separate follow-up; it must account for file encodings and preserve the distinction between single words, compounds, acronyms, names, crossword entries and other categories.
6. No rights conclusion is changed. The Moby/Grady Ward public-domain grant and Project Gutenberg header/credit request remain subject to qualified review, and the Dropbox-origin generated dictionary corpus remains gated.

## Next safe research steps

- Obtain and hash the original InfoChimps spreadsheet/archive or a fully verified copy of the original Moby category archive.
- Reconcile each source category separately against the recovered Tushar input using exact normalized set membership, with encoding and duplicate rules recorded.
- Keep any unmatched counts aggregate-only; do not export lexical forms, definitions or private source rows.
- Preserve the current manifest's unresolved rights state until a qualified reviewer confirms the grant, header/credit conditions and downstream corpus rights.

This note supplements, and does not replace, the Moby count-discrepancy entry in `THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md` and the legacy source manifest.


## Complete Moby word-category union follow-up (superseding the single-list-only scope)

The follow-up comparison was expanded to the **15 separate Moby Word II word-list files**, excluding `USACONST.TXT` because it is constitutional text rather than a word-list category. The public Moby mirror is pinned to `elitejake/Moby-Project` commit `0a780d8d6a83909f9538b01aba8c6848b6689935` (2023-03-17). The repository keeps both the human-readable `Moby Words II/` files and original-filename `.untouched/mwords/` copies; the official Project Gutenberg documentation and file directory identify the same Moby Word II release and separate category files.

The 15 files were read as text; `COMPOUND.TXT` was fetched as base64 and decoded byte-for-byte before line parsing because the GitHub text endpoint rejects its non-UTF-8 encoding. The recovered Tushar/Dwyl list and each Moby file were normalized by trimming surrounding whitespace and lowercasing. Punctuation and internal whitespace were preserved. The comparison uses exact normalized set membership only.

| Measure | Count |
|---|---:|
| Tushar/Dwyl input rows | 466,547 |
| Tushar/Dwyl distinct normalized entries | 466,544 |
| Moby word-list files compared | 15 |
| Distinct entries in the union of all 15 Moby lists | 601,642 |
| Distinct entries shared by Tushar/Dwyl and the Moby union | 466,049 |
| Tushar/Dwyl entries absent from every compared Moby word-list category | 495 |
| Moby-union entries absent from Tushar/Dwyl | 135,593 |
| Tushar/Dwyl entries shared with Moby categories other than `SINGLE.TXT` | 111,095 |

The Tushar/Dwyl list therefore has **99.89% distinct-entry coverage** in the union of the 15 Moby word-list files (466,049 / 466,544). Of the 111,590 Tushar/Dwyl entries that were absent from the Moby single-word list, 111,095 occur in other Moby categories; 495 are not found in any of the 15 compared categories. The earlier single-list comparison remains valid, but its 111,590 difference must not be described as unexplained once the other Moby categories are included.

Per-file row / unique-entry / Tushar-overlap counts:

| Moby file | Rows | Unique normalized entries | Overlap with Tushar/Dwyl |
|---|---:|---:|---:|
| ACRONYMS.TXT | 6,213 | 5,691 | 5,604 |
| COMMON.TXT | 74,550 | 73,548 | 59,023 |
| COMPOUND.TXT | 256,772 | 253,275 | 120,438 |
| CROSSWD.TXT | 113,809 | 113,809 | 113,807 |
| CRSWD-D.TXT | 4,160 | 4,160 | 4,160 |
| FICTION.TXT | 467 | 467 | 0 |
| FREQ-INT.TXT | 1,001 | 1,001 | 0 |
| FREQ.TXT | 1,002 | 901 | 899 |
| KJVFREQ.TXT | 1,185 | 1,185 | 0 |
| NAMES-F.TXT | 4,946 | 4,945 | 4,940 |
| NAMES-M.TXT | 3,897 | 3,897 | 3,896 |
| NAMES.TXT | 21,986 | 21,974 | 21,966 |
| OFTENMIS.TXT | 366 | 366 | 364 |
| PLACES.TXT | 10,196 | 10,196 | 10,196 |
| SINGLE.TXT | 354,984 | 354,983 | 354,954 |

These per-file overlaps are not additive: Moby categories overlap one another. The union count is computed using distinct normalized entries across all 15 files. The Project Gutenberg `USACONST.TXT` file is deliberately excluded from the word-list union because it is the Constitution, not a lexical category.

## Updated interpretation

- The complete category comparison strongly corroborates the Dwyl README's attribution of the recovered list to the Moby/InfoChimps source family: 99.89% of its distinct entries are present in the union of the pinned Moby Word II word-list files.
- The 111,590 entries absent from `SINGLE.TXT` are largely explained by the other Moby categories, particularly the compound, crossword and common-word files. The exact source file/category for a term is not unique because categories overlap.
- The remaining 495 unmatched distinct entries are not assigned an origin. They may reflect additional source material, transformations, or a version/format difference; the comparison alone cannot distinguish these possibilities.
- This is strong set-level corroboration, not byte identity between the Tushar list and the Moby archive, and not proof that every downstream generated dictionary record came solely from Moby.
- Raw lexical forms and unmatched terms were not committed, printed or uploaded. Only aggregate counts and pinned source identifiers are recorded.
- No rights state changes. The Moby/Grady Ward grant, Project Gutenberg header/credit request, Tushar downstream generator lineage and unverified Dropbox output archive remain subject to qualified review.

The remaining technical follow-up is to investigate the 495 aggregate-only unmatched entries without exporting their forms, and to obtain/hash the original InfoChimps spreadsheet/archive or exact original Moby archive if available. No production import, merge, deployment or `main` write is authorized.


## Primary-source grant and header/credit evidence (2026-12-13)

The official Project Gutenberg Moby Word II Etext record (https://www.gutenberg.org/files/3201/3201-h/3201-h.htm) states that the documentation, software and/or database are public-domain material by grant from Grady Ward in January 2001. It also distinguishes the 354,984-entry `single.txt` file from separate common-word, compound, crossword, acronym, name, place and other lists. The preserved dwyl Moby header repeats the public-domain-by-grant statement and the separate category inventory (https://github.com/dwyl/english-words/blob/37e6fe53d6a3c14f5a2864285f82f1cacc74915f/word_list_moby_README.txt).

The pinned Infochimps metadata (https://github.com/infochimps-labs/wukong-example-data/blob/master/text/word_list-moby_all/infochimps_word-list---350000-words.icss.yaml) reproduces Grady Ward's grant statement and records a Project Gutenberg request to include its header file or the schema-file credit. It also embeds historical Project Gutenberg header/small-print text. The Tushar copy of `words.txt` omits that header. The source documents therefore provide positive evidence of the original Moby grant and a distinct attribution/header request, but the legal effect of that request for Boku's transformed downstream use is not decided here.

The 15-category set comparison remains the strongest available composition evidence: 466,049 of 466,544 distinct Tushar/Dwyl entries occur in the pinned Moby category union, with 495 unmatched. This does not establish byte identity with the original Moby archive, explain the 495 entries, or prove that every generated dictionary record came solely from Moby. The original Infochimps spreadsheet/archive, exact Dropbox output archive and generation-time NLTK WordNet corpus remain unverified. Keep the Tushar and Simple English Dictionary source-chain rights state at `data_chain_rights_confirmation_required`; no licence or notice status is upgraded by this evidence review.
