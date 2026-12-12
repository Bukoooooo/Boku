# Moby-Dick Reading Library Glossary Audit

Date: 2026-12-12
Repository: https://github.com/Bukoooooo/Boku
Research branch: `research/moby-dick-reading-library-2026-12-12`
Baseline: `main` at `0f0f96d01d38cfa806ff9b3550865b77b8f26e63`

## Scope

Enrich the existing Moby-Dick book collection in `novel-glossaries.json`. This is not a new feature. The Reading Library already displays book-specific terms, original learner definitions and reading notes, progress tracking, and a link to the universal WordCard.

The current Moby-Dick collection has eight entries: harpoon, cetology, leviathan, spermaceti, whaleman, gambol, maelstrom, and ominous.

## Discovery source

CliffsNotes, “Full Glossary for Moby-Dick”:
https://www.cliffsnotes.com/literature/m/mobydick/study-help/full-glossary-for-mobydick

Use this page only as a discovery/checklist source. Do not copy its definitions, explanatory wording, selection structure, or other editorial text into Boku. It is a copyrighted secondary study guide. Each candidate must be independently checked against the public-domain novel and an appropriate dictionary/lexical source. Boku definitions and book-context notes must be newly written.

Primary text for context checking:
https://www.gutenberg.org/ebooks/2701

## Candidate terms identified for independent verification

These are candidates, not approved imports. The source page contains a mixture of general vocabulary, nautical terminology, historical objects, archaic forms, proper names, quotations, and context-specific senses.

### General literary vocabulary
abashed, abated, ablutions, abstemious, allured, anathema, anomalous, apothecary, apotheosis, aspersion, audacious, celerity, circumambulate, confabulation, cozening, cupidity, dyspeptic, effulgent, elucidate, erudite, eschewed, extant, facetiousness, fallacious, fetid, flouts, hap, heterogeneous, ignominy, impunity, incorrigible, ineffable, inexorable, insatiate, inscrutable, intrepid, inveterate, legerdemain, magnanimous, malignity, momentous, monomaniacal, oblique, oblivious, obsequious, obstreperous, omniscient, ostensible, ostentatious, palpable, peremptory, perfidious, pilfer, poltroon, prating, prescience, primogeniture, prodigious, progeny, pugnacious, puissant, punctilious, rapacious, repugnance, sagacious, sinecure, staid, stolid, superfluous, supplication, surmise, tacit, timorous, transient, tremulous, turbid, ubiquitous, unctuous, vacillate, vainglorious, venerable, verdigris, vicarious, vicissitude, volition, weal, wont.

### Nautical and whaling vocabulary
aft, athwart, ballast, binnacle, boom, bowsprit, bulwarks, Cape-Horner, fathom, forecastle, frigate, helm, jacks, larboard, lee, mainyard, maw, mizzen shrouds, packet, scuttle, scuttle-butt, shiver, shoal, smack, starboard, stunsail, taffrail, tar, tierce, transom, try pots, watch, yaw.

### Historical, material-culture, and specialist vocabulary
affidavit, auger, buckler, bumpkin, cataract, citadel, crucible, decanter, epaulet, festoon, furlong, hoe-cake, hustings, labyrinth, lucifer, mace, paregoric, quohog, sceptre, skrimshander/scrimshaw, spermaceti (already in Boku), vermicelli, whelp, whist.

## Exclusions and cautions

- Do not add proper names, place names, religious figures, biblical quotations, Latin quotations, or multiword allusions as ordinary vocabulary entries without a separate, deliberate content model.
- Exclude or separately review phrases such as “brace of dandies,” “for the nonce,” and “warp and woof.” Avoid duplicate variants and duplicate entries.
- Preserve spelling variants and historical forms only when their form and role in the novel are confirmed.
- The source's gloss can be context-specific, dated, simplified, or inaccurate. In particular, do not blindly adopt its glosses for words with multiple senses (for example, “heterogeneous,” “salt,” “spliced,” “pod,” “prairie,” and “maw”).
- “Jaundice” is a medical term and needs a current independent definition if retained.
- Treat sensitive or sexual content as an editorial decision, not an automatic import.
- Do not infer that every candidate is sufficiently important for a learner's book list.

## Required validation before editing production data

1. Check each candidate against the Gutenberg text for occurrence, spelling, and local context. Record chapter/location when feasible.
2. Check whether the candidate is already present in `vocabulary.json`, and whether it has complete `word-metadata.json` coverage (POS and syllable count).
3. For missing dictionary headwords or metadata, place candidates in a separate review queue. Do not fabricate metadata or silently add incomplete WordCards.
4. Write original, concise learner definitions and original “In this book” context notes. Do not paraphrase CliffsNotes line by line.
5. Prefer a useful balanced list: literary vocabulary plus nautical/whaling terms, with clear labels or tags if the current schema is extended.
6. Run the existing Reading Library tests. They require every book entry to exist in the dictionary and metadata, and copyrighted works to remain limited curated selections.
7. Update the service-worker cache version only if an offline-cached asset changes.
8. Keep all changes on this research branch. Do not merge, publish, or modify `main` without explicit approval.

## Existing Boku integration contract

Each book entry currently uses:
- `word`
- `definition` (original learner-friendly definition)
- `context` (original book-specific note)
- `syllables`
- `pos`

The Reading Library opens the universal WordCard by word. Existing tests enforce dictionary and metadata coverage for every glossary entry.

## Next work

Build an automated candidate validator against the public-domain Moby-Dick text and Boku's dictionary/metadata files. Produce a machine-readable report separating:
- already-covered candidates,
- candidates missing from the dictionary,
- candidates missing POS or syllable metadata,
- multiword/proper-name/non-lexical exclusions,
- candidates needing human lexical/context review.

Only after that audit should a reviewed selection be added to the existing Moby-Dick book record.
