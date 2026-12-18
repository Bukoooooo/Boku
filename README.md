# Boku Dictionary

Learn and practise English spelling, vocabulary, word roots, prefixes, and suffixes.

## Vocabulary data

Boku's vocabulary index preserves the existing hand-curated entries and adds common English headwords with dictionary definitions. New words receive editable visual chunks when loaded; chunk boundaries are generated as a starting point and can be changed by the learner.

Data sources:
- Word-frequency ordering: [Google Books Ngram English data](https://books.google.com/ngrams), redistributed in [david47k/top-english-wordlists](https://github.com/david47k/top-english-wordlists). The word-list compilation is licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
- Dictionary definitions: [Simple English Dictionary](https://github.com/nightblade9/simple-english-dictionary), whose repository identifies its data files as repackaged from [tusharlock10/Dictionary](https://github.com/tusharlock10/Dictionary).

The vocabulary file is bundled locally as `vocabulary.json` so the dictionary works offline. Boku filters duplicate words already present in its starter vocabulary.

## App files

- `index.html`: application
- `vocabulary.json`: offline vocabulary data
- `sw.js`: service worker and offline cache
- `manifest.webmanifest`: installable app metadata
- `Bokupng.png`: Boku logo

## Browse layout

- Mobile Browse uses a compact three-column word list with 12px word labels.
- Desktop Browse keeps its separate paginated word index; selecting a word opens the universal WordCard.
- Layout regression checks cover phone, tablet, and desktop viewport widths.


<!-- temporary baseline CI trigger, no product changes -->
