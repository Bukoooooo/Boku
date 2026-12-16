# Additional lexical-source screening — 2026-12-16

Date: 2026-12-16
Branch: `research/dataset-integration-2026-12-12`
Scope: external source discovery for vocabulary expansion, definitions and learner metadata. Research only; no records approved or imported.

## Executive finding

A focused search identified one promising small, explicitly CC BY 4.0 learner-vocabulary source and two larger dictionary-style sources whose share-alike and upstream dependencies make them less suitable as simple add-ons. None has been ingested or compared row-by-row with Boku.

## EnglishCue learner datasets — promising, not yet verified

Primary pages:
- Vocabulary by topic and level: https://englishcue.app/datasets/english-vocabulary-by-topic
- Verb forms: https://englishcue.app/datasets/english-verb-forms
- Dataset index: https://englishcue.app/datasets

The publisher states that its vocabulary-by-topic dataset contains 2,525 rows with word/phrase, topic, CEFR level, POS, learner-friendly meaning, example and source URL. It explicitly declares CC BY 4.0, including commercial use, and provides an attribution line. Its verb-form dataset states 1,000+ rows with base form, third-person, past simple, past participle, -ing form, irregular flag and (where known) CEFR level and meaning, also CC BY 4.0.

Potential Boku use:
- Compare missing learner-relevant headwords and phrase candidates against Boku.
- Use topic and CEFR labels as candidate metadata, not as authoritative learner-level judgements.
- Cross-check verb paradigms and irregular-form coverage, keeping inflection tables distinct from derivational families.
- Treat definitions and example sentences as separately sourced content requiring quality and attribution checks.

Limitations:
- The download links are dynamic and point to the latest CSV/JSON; no immutable version, commit, checksum or dated archive was identified in this screening.
- The CSV payloads could not be inspected through the available text-only web retrieval path. The public page's schema and row counts are publisher claims, not a byte-level audit.
- The publisher says the rows are rebuilt from its own reference pages; exact editorial authorship and any third-party input dependencies were not established.
- Vocabulary rows include phrases as well as single words. Do not mix multiword expressions into the single-word WordCard vocabulary.
- No Boku overlap, duplicate, POS, spelling, definition or example quality audit has been run.

Disposition: high-priority follow-up for a controlled download, snapshot pin, schema/hash inspection and Boku overlap report. Not approved for import.

## Wordset dictionary — useful definition comparison, not a clean independent source

Primary repository: https://github.com/wordset/wordset-dictionary

The repository describes a final collaborative dictionary release with word-level JSON entries, multiple meanings, POS, definitions, examples, synonyms, dialect labels and contributor metadata. Its README states that the project began with Princeton WordNet and was then substantially edited by volunteers. The DataHub mirror reports about 108,000 words/phrases and 163,000 definitions under CC BY-SA 4.0, with WordNet 3.0 attribution.

Potential use:
- Definition and sense coverage comparison.
- Identify candidate headwords and alternate spellings.
- Editorial quality sampling, not automatic replacement of Boku definitions.

Risks:
- Strong WordNet lineage means it is not independent corroboration of OEWN/Princeton WordNet.
- CC BY-SA 4.0 creates separate attribution/share-alike review requirements.
- The upstream README warns that sensitive and problematic entries remain and that its editorial guidelines were not followed for every entry.
- The DataHub counts and update date are secondary-mirror claims and need direct pinned-file verification.

Disposition: optional comparison source only; not a priority for new family edges or straightforward production import.

## WortUniversum English Vocabulary Database — rich but composite/share-alike

Primary dataset: https://huggingface.co/datasets/cstr/grundwortschatz-voc-en

The dataset card reports 11,539 UK-English lemmas with definitions, IPA, inflections, examples, OEWN senses/relations, wordfreq measures, CEFR-J tags, Cambridge YLE tags, UK curriculum spelling tags, learner-error pairs and dialect spelling variants. It declares an effective CC BY-SA 4.0 licence.

Potential use:
- Benchmark Boku's primary-school and A1–B2 learner vocabulary coverage.
- Compare CEFR-J, curriculum and learner-error tagging.
- Evaluate spelling and inflection coverage.

Risks:
- The declared output licence is CC BY-SA 4.0 and the data are a composite of Wiktionary, OEWN, wordfreq, CEFR-J, Cambridge YLE, UK DfE lists, Norvig, Wikipedia, SCOWL and other sources.
- It substantially overlaps sources already in Boku's research inventory, so it is not independent evidence.
- The dataset's definitions and examples have mixed provenance, including generated examples; each field must retain source/method distinctions.
- The 11,539 lemma count is not a claim of 11,539 words missing from Boku.

Disposition: useful benchmark candidate, but low priority for direct ingestion because it mostly repackages already-known sources and introduces a CC BY-SA 4.0 distribution model.

## Priority order

1. EnglishCue: obtain a stable snapshot and inspect actual CSV/JSON bytes; start with vocabulary and verb-form datasets.
2. WortUniversum: use only as a coverage/metadata benchmark if its field-level source mapping is sufficiently detailed.
3. Wordset: use as a secondary definition/sense comparison after pinning the exact upstream archive and reviewing its WordNet lineage and content risks.

## Safety boundary

- These sources do not increase Boku's approved vocabulary count.
- Do not add their reported row counts to the ESDB or MorphyNet candidate counts.
- Do not infer derivational families from co-occurrence, shared topics, synonyms, inflection paradigms or broad family claims.
- Preserve single-word lemmas, inflections, spelling variants, phrases, senses and examples as separate typed records.
- No raw third-party dataset payloads were committed.
- No candidate was approved or imported.
- No changes were made to `main`, production vocabulary, family files, deployment or the live website.
