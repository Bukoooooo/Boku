# Boku Spelling Dictionary and Practice Tool

## Vocabulary data

Boku's vocabulary index preserves the existing hand-curated entries and adds common English headwords with dictionary definitions. New words receive editable visual chunks when loaded; chunk boundaries are generated as a starting point and can be changed by the learner.

Data sources:
- Word-frequency ordering: [Google Books Ngram English data](https://books.google.com/ngrams), redistributed in [david47k/top-english-wordlists](https://github.com/david47k/top-english-wordlists). Attribution: David47k, based on Google Books Ngram English data set version 20120701 (1950-2012). The word-list compilation is licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); Boku uses a filtered selection.
- Dictionary definitions and related lexical fields: [Simple English Dictionary](https://github.com/nightblade9/simple-english-dictionary), whose README says its data files are outputs from [tusharlock10/Dictionary](https://github.com/tusharlock10/Dictionary). Tushar's generator uses NLTK WordNet, whose corpus manifest identifies WordNet 3.0. The underlying lexical data therefore carry the Princeton WordNet terms recorded in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); the upstream extraction does not pin an exact NLTK corpus snapshot.

The vocabulary file is bundled locally as `vocabulary.json` so the dictionary works offline. Boku filters duplicate words already present in its starter vocabulary.

## App files

- `index.html`: application
- `vocabulary.json`: offline vocabulary data
- `sw.js`: service worker and offline cache
- `manifest.webmanifest`: installable app metadata
- `Bokupng.png`: Boku logo
