# Additional lexical-source screening, part 2 — 2026-12-16

Date: 2026-12-16
Branch: `research/dataset-integration-2026-12-12`
Scope: learner-focused vocabulary, word-list attestation and synonym resources.
Disposition: research only. No external dataset payloads were ingested, no words or relations were approved, and no production files were changed.

## Executive findings

Four additional resources were inspected at their project/repository pages. One (Openjam) is a potentially useful enrichment dataset; one (English OpenList) is a large attestation index but not a clean new-word source; one (Word Atlas) has a useful learner-oriented shape but explicitly AI-generated, not fully manually reviewed content; one (Carryword English Vocabulary) is a small synonym-only resource with a young, AI-assisted curation process.

## 1. Openjam — high-priority enrichment candidate, provenance/version audit required

Repository: https://github.com/amirj4m/openjam
Attribution register: https://github.com/amirj4m/openjam/blob/main/ATTRIBUTION.md
Integration guide: https://github.com/amirj4m/openjam/blob/main/INTEGRATION.md
Pinned file tree observed on 2026-12-16 (main branch, no immutable commit pinned in this screen):
- `data/json/words_en.json` (14,328,482 bytes; blob 49cea038ea5c208aa9f1fb9b3162560bf301ea2a)
- `data/json/phonetics.json` (3,701,280 bytes; blob dbc43e3bedbd78eec61189ca9b1553ef03269edd)
- `data/json/word_forms.json` (1,932,459 bytes; blob cc329988d0109a4b4eecd50a6ba5a49c81ba7e48)
- `data/json/word_categories.json` (5,055,560 bytes; blob 2842e966b096b6f03fc695a12cbc8414ceadf802)
- `data/json/categories.json` (3,902 bytes; blob e528b598073a14864065c376c3917b31138acf45)
- `data/json/translations_fa.json` (10,957,695 bytes; blob eb662763758d7cee4650c2bc967ecfd2c8be01c4)

The integration guide identifies dataset v0.7.0 and reports 19,282 English lemmas, 32,609 senses, 14,857 inflected forms, IPA for 17,359 entries (90% coverage), 35 topical categories and 12 category groups. It describes sense-level English definitions and example sentences, US audio, and Persian translations. The actual schema also defines `word_forms` and the repository contains a `word_forms.sql` / JSON file, although the SQL data README's file inventory omits it and still labels the words/translations files as “coming in v0.1.0”. This documentation drift needs resolving against the exact v0.7.0 files. This could enrich Boku's sense/POS/example/phonetics/inflection/topic metadata, and the Persian translations are a possible future optional layer, not a reason to add Arabic now.

The repository declares MIT for code/data/audio. Its attribution register says Princeton WordNet 3.1 is used for word list, senses and POS; initial Persian translations come from the author's Jamlex seed; later translations are AI-generated and human-reviewed by a native speaker. The integration guide separately says translations were generated with Claude Haiku 4.5 and are not yet human-reviewed, creating a material version/status inconsistency. The attribution register also calls v0.1.0 planned, while the integration guide describes v0.7.0. The same guide lists CEFR/frequency ranks as future/TBD sources in the attribution note, although v0.7.0 describes them as present. These claims need reconciliation against a pinned release and actual files.

Disposition: prioritize a pinned release and row-level schema/provenance/quality audit. Use only fields with verified source and release scope. Do not assume the README's MIT statement alone resolves all third-party contributions; obtain qualified review of the WordNet-derived fields and source-specific notices. Keep translations separate and do not rely on the contradictory human-review claim. No import approval.

## 2. English OpenList — useful attestation cross-check, not a new dictionary

Dataset: https://huggingface.co/datasets/ryanjosephkamp/english-openlist

The current dataset viewer reports approximately 344,830 rows. Its card describes about 345,000 validated English words and a larger candidate pool, with per-word source attestation against Wiktionary, WordNet, SCOWL, LibreOffice dictionaries, ENABLE and wordfreq. The schema has a word, length, `attested_by`, and optional source/date fields; it does not provide definitions, POS, pronunciation, etymology or frequency. The maintainer's own contribution is MIT, but the dataset explicitly does not relicense its source material. Its notices retain the source-specific terms: Wiktionary CC BY-SA 4.0/GFDL, Princeton WordNet licence, SCOWL notice, LibreOffice en_GB LGPL, ENABLE public domain and wordfreq CC BY-SA 4.0.

The methodology also records that some first-build words have no named source, and 29,126 synthetic words are listed by none of the six attestation sources. Therefore "validated" in the dataset title must not be interpreted as every row being independently dictionary-attested. A conservative comparison should use only records with non-empty `attested_by`, preserve each named source, and exclude records whose sources/rights are not suitable.

Disposition: useful as a second attestation matrix and candidate-discovery audit, not as a source to add 345,000 words. Much of its source set overlaps Boku's existing ESDB/SCOWL, WordNet and Wiktionary research, so it is not independent evidence.

## 3. Word Atlas — useful learner dataset, but AI-generated content needs review

Repository: https://github.com/designfuchen/word-atlas
Dataset: `data/word-atlas.json` (8,100,013 bytes; observed blob 080a07202e35f054d34489c4d197974eee97241e) and `data/word-atlas.csv` (5,319,719 bytes; observed blob 7cafc5684ce61cfd4bf6f413cb033be64acd4a2a).
Dataset guide: https://github.com/designfuchen/word-atlas/blob/main/docs/dataset.md

The project advertises 7,298 IELTS-oriented words, 19 topic groups, UK/US audio and examples. Its README states that vocabulary text, illustrations and audio are CC BY 4.0, with attribution to "Word Atlas contributors（词光）"; code is MIT. The README explicitly warns that text and illustrations were AI-generated, audio synthesized, and the full collection has not been manually reviewed; definitions, examples and pronunciation may contain errors. It is not an official IELTS list.

Schema inspection found that each Word Atlas record includes 1–3 POS-tagged senses, English definitions, examples, collocations, a `fam` word-family array, synonyms, antonyms, estimated CEFR level and topic. The `fam` field makes it a potentially useful source of candidate family edges for cross-checking, but its AI-generated and not fully manually reviewed status means it cannot be treated as verified morphology. Disposition: possible benchmark for topic coverage and learner-facing metadata, and a low-confidence family-candidate source after a manual sample. Do not use its definitions, examples, pronunciations or family edges as authoritative without validation. Its advertised 7,298 rows are not 7,298 new words for Boku.

## 4. Carryword English Vocabulary — small synonym comparison resource

Repository: https://github.com/carryword/english-vocabulary

The current repository reports 2,138 sense-level entries, all marked `verified:true`, with headword, sense label, POS, plain-English definition, difficulty tier, synonyms and optional related terms. It declares MIT and provides JSON/CSV. Its README says the content began as AI-assisted drafts, passed automated checks and per-entry semantic audits, and still recommends independent review before production. The repository currently shows only two commits and one star, so maturity and maintenance history are limited.

Disposition: potential small synonym/sense comparison set for Boku's future word-relations layer, not a source for derivational families. Do not interpret synonym or related-term edges as morphological family relations. Independent sampling and source provenance review required.

## Comparative priority

1. **Openjam:** strongest new enrichment potential for POS/senses/examples/phonetics/inflections/topics, but first reconcile release, provenance and translation-review contradictions.
2. **English OpenList:** useful attestation cross-check only; filter to named-source attestations and do not treat it as a new 345k headword import.
3. **Word Atlas:** useful learner-vocabulary/topic benchmark; AI-generated content requires human validation.
4. **Carryword:** small future synonym QA resource only; not morphology.

## Non-negotiable data boundaries

- Keep lemma/headword, inflection, spelling variant, phrase, sense, synonym, semantic association and derivational relation as distinct record types.
- Never convert synonym, topic or inflection links into word-family edges.
- Never accept a dataset's `verified` flag or marketing label as a substitute for Boku's own review.
- Do not add published row counts across sources; overlaps and different record units make that arithmetic invalid.
- No raw third-party data payloads were committed in this screening.
- No candidate words, definitions, pronunciations or relations were approved or imported.
- No changes to `main`, production vocabulary, family files, deployment or the live website.
