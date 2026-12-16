# Additional lexical-source screening, part 3 — 2026-12-16

Date: 2026-12-16
Branch: `research/dataset-integration-2026-12-12`
Scope: learner dictionaries, definitions, frequency lists and collocations.
Disposition: research-only candidates; no payloads or records imported.

## 1. TKG English Learner's Dictionary — promising original CC0 comparison corpus

Project: https://tkgally.github.io/eex-dict/
About: https://tkgally.github.io/eex-dict/about.html
Repository named by publisher: https://github.com/tkgally/eex-dict

The publisher's latest indexed About page (run dated 2026-12-14) reports 5,097 entries, 5,097 reviewed and zero draft; 2,374 of 2,394 defining-vocabulary words have entries. The public site reports 4,197 headwords and 4,001 phrases in a separate indexed snapshot; counts are changing, so pin a repository commit/release before comparison. The data are explicitly CC0 1.0; site code is MIT. The publisher says entries are original, not copied from another dictionary, and no external word/frequency/pronunciation dataset is included or derived.

Important quality limitation: entries are drafted by language models and reviewed by other language models; the publisher explicitly says no human has checked most entries. Frequency bands are editorial estimates, not corpus counts or CEFR levels. The project has an unusually detailed review journal and run records, but multi-model review is not equivalent to human lexicographic review.

Potential Boku use:
- Candidate headword and phrase discovery.
- Compare definitions, grammar notes, collocations, inflections and learner-facing explanations.
- Identify candidate words missing from Boku, with separate treatment for phrases.
- Sample entries against independent authoritative dictionaries before any definition use.

Disposition: high-priority research-only comparison because it is self-authored CC0 data with transparent process records and no stated upstream dataset contamination. It is not automatically authoritative: human spot-checking and schema/provenance audit still required. Do not treat its frequency bands as CEFR or corpus frequency.

## 2. Nonkid open data — 5,000 common words and confused-word pairs

Project/data page: https://nonkid.com/open-data

The publisher offers:
- 5,000 common English single words, ordered by frequency, with POS, short learner-friendly definition, main meaning and example sentence.
- 2,646 commonly confused word pairs with short definitions and explanations of the distinction.

All files are declared CC BY 4.0, including commercial use with attribution. The publisher says definitions are written in plain English with AI assistance, grounded on Open English WordNet (CC BY 4.0), checked automatically for style and accuracy, and refreshed weekly. Frequency order comes from wordfreq. Mistakes are acknowledged as possible.

Potential Boku use:
- Compare common headword and POS coverage.
- Review candidate learner-friendly definition style.
- Build a confusable-word learning feature (not synonyms, antonyms or morphological families).

Risks:
- Definitions and relations are WordNet-grounded and therefore not independent corroboration of OEWN.
- AI-assisted definitions have automated rather than stated human editorial review.
- The live downloads are refreshed weekly; pin exact file bytes and checksums before use.

Disposition: high-priority candidate for vocabulary coverage and confusable-pair benchmarking; definitions require independent review. Keep confused-word pairs in their own relation type.

## 3. Lingevo OANC-derived lists — useful frequency and collocation evidence

Project: https://lingevo.com/resources/

Lingevo publishes:
- 31,754 written-frequency lemma rows with POS, raw count, per-million frequency and counts across six genres.
- 11,155 spoken word-form rows from conversation transcripts.
- Collocation/word-partner data for 6,323 headwords, with logDice and raw counts.

The publisher states that the lists derive from the Open American National Corpus (OANC), and that the OANC permits unrestricted commercial use and redistribution. Required credit includes Lingevo and OANC. The publisher explicitly warns the written corpus is small (about 3.9 million written tokens), American/journalistic, automatically tagged and not hand-checked; low counts and POS/lemma assignments need care. The spoken list includes fillers such as “uh”. It is not a derivational-family dataset.

Potential Boku use:
- Supplemental frequency evidence and genre distribution.
- Spoken-vs-written coverage comparison.
- Candidate collocations for a future collocation panel, kept separate from morphology.

Disposition: useful supplemental evidence, not a headword approval list. Verify the OANC notice and exact download snapshot; keep collocations as usage associations, not word-family links.

## Priority

1. TKG: original CC0 learner-dictionary comparison and headword/phrase candidate source, with explicit AI-only review caveat.
2. Nonkid: 5,000 common words and confusable pairs; useful for coverage and a separate confusables feature.
3. Lingevo: corpus-based frequency and collocation enrichment; not a derivational source.

## Data boundaries

- A headword count, phrase count, entry count and relation-pair count are different units and must not be added together.
- Keep phrases separate from single-word WordCards.
- Keep confused pairs and collocations separate from synonyms and derivational families.
- Model-reviewed definitions are candidates for evaluation, not ground truth.
- No raw third-party payloads were committed; no candidates were approved or imported.
- No changes to `main`, production vocabulary, family files, deployment or the live website.
