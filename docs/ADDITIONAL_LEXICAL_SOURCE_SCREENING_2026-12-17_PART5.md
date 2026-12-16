# Additional morphology-source screening, part 5 (2026-12-17)

## OpenGloss v2.4 inflections: high-value comparison candidate, not a vocabulary import

**Source:** https://huggingface.co/datasets/mjbommar/opengloss-v2.4-inflections  
**Release family:** OpenGloss v2.4, 2026-11 correction  
**Dataset card inspected:** 2026-12-17  
**Declared licence:** CC BY 4.0, with additional Princeton WordNet 3.0 notice obligations for the WordNet-derived partition.

The inflections export reports **160,707 rows**:
- 97,308 lemma rows
- 18,746 derivation rows
- 17,602 plural rows
- 6,108 present participle rows
- 5,996 past-tense rows
- 5,723 third-person singular rows
- 5,703 past-participle rows
- 1,838 comparative rows
- 1,683 superlative rows

It is a flat surface-form to headword/POS lookup, with fields form, form_normalized, lexeme_id, headword, tier, pos, and relation. The file has two Parquet shards, reported at 3.6 MB total. The card says 160,707 rows cover 91,382 lexemes with at least one row. These counts are rows/forms, not new dictionary headwords.

### Quality and scope findings

The publisher describes a substantial November 2026 correction. An independent reviewer sampled 200 rows from the previous revision and found 121 (60.5%) false or malformed; the publisher says every row was then checked and only those passing its deterministic gates were kept. The retained rows must pass a WordNet 3.0 headword/POS check; regular forms must follow standard spelling rules and occur at least three times in a 552-million-word public-domain/public-record text sample; irregular forms must appear in WordNet exception lists; and derivations must have a WordNet derivational or pertainym pointer plus a shared stem prefix. A fresh blind sample of 60 retained rows reportedly scored 60 OK, 0 marginal, 0 wrong.

This makes the corrected inflection partition a useful candidate for form normalization and paradigm cross-checking. The sample is still small, publisher-reported, and not a guarantee for each row. The dataset itself says most retained inflections are regular and irregular coverage is limited to WordNet-listed forms.

**Do not treat the derivation relation as approved morphological family evidence.** Its gate includes a shared stem prefix, which is not sufficient on its own to establish a morphological relationship, and its derivational pointer comes from WordNet. Keep those rows as review candidates, and require independent linguistic validation plus POS/sense alignment. The lemma rows likewise do not represent novel vocabulary.

### Provenance and licence controls

The card says the whole release is CC BY 4.0 and explicitly identifies **40,643 of 160,724 lexemes** as Princeton WordNet 3.0-derived tier-5 entries. Preserve OpenGloss attribution and the Princeton WordNet notice for that partition. OpenGloss is not independent corroboration for those WordNet-derived records. Its broader content is synthetic and model-written; the card warns it is not corpus-transcribed or lexicographer-checked and may contain confident errors. It reports model-judge scores for sampled dictionary content, which are not per-record guarantees.

The inflections dataset card is part of a family of 16 related datasets. Do not mix row counts between the inflections export, lexicon, senses, relations or other companion datasets. The card's current visible viewer preview displays about 161k rows, while the detailed 2026-11 section reports 160,707; the detailed figure is the documented dataset statistic, but should be verified against a pinned Parquet snapshot before a production comparison.

### Recommended Boku use

1. Prioritize a pinned download and exact SHA-256 for the two Parquet shards.
2. Compare only lemma, plural, tense/participle, comparative and superlative rows initially against Boku's current word and inflection records.
3. Keep inflected forms as forms attached to a lemma, not separate WordCards by default.
4. Audit duplicate normalized forms, POS ambiguity, irregular coverage, spelling variants and multiword records.
5. Keep derivation rows in a separate review queue. Do not auto-accept them or count them toward family totals.
6. Track the WordNet-derived partition and required notices independently.

**Assessment:** high_priority_inflection_cross_check; derivation_rows_review_only; no_vocabulary_import. No payload was downloaded, row-count-verified or compared with Boku in this screen. No records were accepted or imported. No changes to main or the live site.

## Sources
- OpenGloss v2.4 inflections dataset card: https://huggingface.co/datasets/mjbommar/opengloss-v2.4-inflections
- OpenGloss paper: https://arxiv.org/abs/2511.18622
- Princeton WordNet licence notice is quoted and discussed in the dataset card's sources/licences section.
