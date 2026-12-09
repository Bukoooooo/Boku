# Boku Project Checkpoint

Checkpoint date: 2026-12-09
Repository: https://github.com/Bukoooooo/Boku
Default branch: `main`
Checkpoint baseline commit: `3dd3d341b04ccee9c49d6d66a1f2ffdd42518c5c`
Recovery branch: `backup/pre-expansion-2026-12-09`

## Purpose

This file records the known-good project state before the next large vocabulary and word-family expansion. Update it whenever a major phase is completed so work can resume after a conversation or session interruption.

## Current project structure

- `index.html`: main application, interface, and client-side behavior.
- `vocabulary.json`: locally bundled dictionary entries.
- `word-metadata.json`: syllable and part-of-speech metadata.
- `word-families.json`: curated word-family groupings and links.
- `sw.js`: service worker and offline cache configuration.
- `manifest.webmanifest`: installable web-app metadata.
- `README.md`: project overview and vocabulary data-source notes.
- `THIRD_PARTY_NOTICES.md`: third-party data and license notices.

## Dataset snapshot

Counts were calculated from the files on the default branch at the checkpoint baseline.

| Measure | Baseline |
|---|---:|
| Vocabulary entries | 9,614 |
| Unique vocabulary words | 9,614 |
| Word metadata records, excluding the `_sources` key | 10,428 |
| Vocabulary words with metadata | 9,614 |
| Word-family groups | 40 |
| Unique words across all family groups | 254 |
| Family words also present in vocabulary | 188 |
| Family words not currently in vocabulary | 66 |

The family-word mismatch is an important expansion task. A family relationship should not automatically be treated as proof that a form is a valid dictionary headword. Candidate forms need lexical verification before inclusion.

## Offline cache snapshot

- Service-worker cache name: `spelling-trainer-v49`.
- The current cache list includes the main app, vocabulary, metadata, family data, manifest, and icon paths.
- Any change to offline data or app assets must be checked against the service-worker cache list and cache version.

## Recovery procedure

1. Open the recovery branch `backup/pre-expansion-2026-12-09` to return to the exact pre-expansion baseline.
2. Treat the baseline commit above as the reference point for comparisons.
3. Make substantial changes in a separate working branch where practical.
4. Validate JSON syntax, word counts, family links, metadata coverage, and offline loading before merging.
5. Record each completed phase, source, license, and known limitation in the project documentation.

## Working rules for future expansion

- Preserve the existing hand-curated entries and user-edited chunks.
- Keep true pronunciation-based syllables distinct from learner-created visual chunks.
- Keep parts of speech explicit and avoid assigning a form a part of speech without evidence.
- Link only genuine morphological or lexical family members. Do not group words merely because they share a spelling sequence.
- Track the source and license for every imported dataset.
- Do not replace the live app or large data files without a recoverable Git commit.
- After changing offline assets, update and test the service-worker cache version.
- Maintain a dated research log so interrupted work can resume without repeating research.

## Word-family generator v1 checkpoint

- Generator: `scripts/generate_word_families.py`
- Tests: `tests/test_word_family_generator.py`
- Pipeline documentation: `docs/WORD_FAMILY_PIPELINE.md`
- CI workflow: `.github/workflows/word-family-generator.yml`
- Primary source: MorphyNet English derivational TSV, kept separate from inflectional data.
- Outputs: review-only candidate JSON and Markdown audit report uploaded as a GitHub Actions artifact.
- Generator behavior: deduplicates identical relationships while preserving source-row provenance; retains directed edges, POS, morphemes, source evidence, and SHA-256; flags missing lexical verification, POS ambiguity, oversized components, and multiple Boku bases.
- Safety: existing vocabulary, metadata, curated families, `index.html`, and `main` are not modified by the generator.
- Latest full CI run at this checkpoint: successful (tests, syntax check, full MorphyNet candidate generation, and artifact upload).

## Next planned phase

Inspect the generated candidate artifact and its audit counts. Review the highest-risk components and lexical candidates against independent dictionary evidence before approving any import. Keep the candidate database separate from production files until the review and combined-dataset licensing decision are complete.
