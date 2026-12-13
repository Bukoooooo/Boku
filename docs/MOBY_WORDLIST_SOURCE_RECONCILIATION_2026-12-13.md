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
