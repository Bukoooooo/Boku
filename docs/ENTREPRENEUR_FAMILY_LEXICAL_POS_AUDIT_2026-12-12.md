# Entrepreneur family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** The five curated forms in the `entrepreneur` family.  
**Status:** Research-only lexical and POS audit. No word, POS, family membership, graph edge, human decision, or production data is approved or changed.

## Method

- Checked each curated family form against the read-only `data/research/word_family_lexical_coverage_audit.json` snapshot.
- Used Boku's recorded POS metadata as the current application state, not as proof of derivational direction.
- Cross-checked POS and meanings with Oxford Learner's Dictionaries and Cambridge Dictionary.
- Checked immediate-base and borrowing claims against the Online Etymology Dictionary and Wiktionary; used a scholarly historical extract only as supporting context.
- Kept lexical inclusion, derivational morphology, and historical borrowing as separate questions.

## Active Boku coverage

| Lemma | Active vocabulary | Boku POS | External POS corroboration |
|---|---|---|---|
| entrepreneur | Present | noun | Oxford and Cambridge: noun |
| entrepreneurial | Present | adjective | Oxford and Cambridge: adjective |
| entrepreneurship | Present | noun | Oxford and Cambridge: uncountable noun |
| entrepreneurially | Present | adverb | Cambridge: adverb |
| entrepreneurialism | Present | noun | Cambridge: uncountable noun |

**Coverage: 5/5 present.** All five active entries have POS metadata, and the recorded Boku POS agrees with the dictionary evidence.

## Lexical and morphological interpretation

### 1. entrepreneur

- POS: noun.
- Oxford traces the English word to French *entrepreneur*, from *entreprendre* (“undertake”), ultimately based on Latin *prehendere*.
- The Online Etymology Dictionary describes the English form as a reborrowing from French. Its historical borrowing path must remain distinct from English suffixal derivation.
- Treat `entrepreneur#noun` as the English lexical anchor for the later formations, not as an English derivative of `enterprise` merely because the words share historical material.

### 2. entrepreneurial

- POS: adjective.
- The Online Etymology Dictionary explicitly analyzes it as `entrepreneur + -ial` and dates the formation to 1915.
- Oxford and Cambridge independently confirm the adjective category.
- Candidate immediate base: `entrepreneur#noun`.

### 3. entrepreneurship

- POS: noun, normally uncountable in Oxford and Cambridge.
- Wiktionary gives `entrepreneur + -ship`; a scholarly historical extract also describes the form as an early-20th-century American formation by adding `-ship` to `entrepreneur`.
- Candidate immediate base: `entrepreneur#noun`.
- Keep this as a noun-forming branch from the borrowed noun. Do not attach it to `entrepreneurial` merely because it is semantically close.

### 4. entrepreneurially

- POS: adverb.
- Cambridge confirms the adverb and its meaning, “in an entrepreneurial way.”
- Wiktionary gives `entrepreneurial + -ly`.
- Candidate immediate base: `entrepreneurial#adjective`, not directly `entrepreneur#noun`.

### 5. entrepreneurialism

- POS: noun, uncountable in Cambridge.
- Cambridge confirms the noun and gives *entrepreneurship* as a synonym. Synonymy does not make the two nouns morphologically identical.
- Wiktionary gives `entrepreneurial + -ism`.
- Candidate immediate base: `entrepreneurial#adjective`.
- Preserve the semantic distinction where relevant: *entrepreneurship* commonly denotes the activity, skill, or practice of starting/running businesses; *entrepreneurialism* can denote the ability, spirit, or ideology associated with entrepreneurial conduct. The exact sense depends on context.

## Proposed review structure (not approved edges)

| Candidate directed relation | Evidence | Review status |
|---|---|---|
| entrepreneur#noun → entrepreneurial#adjective | Explicit `-ial` formation; Oxford/Cambridge POS agreement | Candidate; pending human review |
| entrepreneur#noun → entrepreneurship#noun | Explicit `-ship` formation; dictionary POS agreement | Candidate; pending human review |
| entrepreneurial#adjective → entrepreneurially#adverb | Explicit `-ly` formation; Cambridge POS agreement | Candidate; pending human review |
| entrepreneurial#adjective → entrepreneurialism#noun | Explicit `-ism` formation; Cambridge POS agreement | Candidate; pending human review |

These are research proposals only. They are not written to the approved graph, and no learner-facing WordCard family relationship is created by this audit.

## Sources

- Oxford Learner's Dictionaries: [entrepreneur](https://www.oxfordlearnersdictionaries.com/definition/english/entrepreneur), [entrepreneurial](https://www.oxfordlearnersdictionaries.com/definition/english/entrepreneurial), [entrepreneurship](https://www.oxfordlearnersdictionaries.com/definition/english/entrepreneurship).
- Cambridge Dictionary: [entrepreneur](https://dictionary.cambridge.org/dictionary/english/entrepreneur), [entrepreneurial](https://dictionary.cambridge.org/dictionary/english/entrepreneurial), [entrepreneurship](https://dictionary.cambridge.org/dictionary/english/entrepreneurship), [entrepreneurially](https://dictionary.cambridge.org/us/dictionary/english/entrepreneurially), [entrepreneurialism](https://dictionary.cambridge.org/dictionary/english/entrepreneurialism).
- Online Etymology Dictionary: [entrepreneurial](https://www.etymonline.com/word/entrepreneurial).
- Wiktionary: [entrepreneurship](https://en.wiktionary.org/wiki/entrepreneurship), [entrepreneurially](https://en.wiktionary.org/wiki/entrepreneurially), [entrepreneurialism](https://en.wiktionary.org/wiki/entrepreneurialism).
- Simon Bridge, *The Persistence of Entrepreneurship Myths; Reclaiming Enterprise* (2022), [preview extract](https://s3-euw1-ap-pe-df-pch-content-store-p.s3.eu-west-1.amazonaws.com/9781003226338/36e5f6ed-29b9-4422-9493-25c706c8b927/preview.pdf#page=14), used only for historical context on the `-ship` formation.

## Decision and data-safety statement

- All five curated forms are already active in Boku and have POS metadata.
- No new vocabulary word or POS metadata was added.
- No family edge was approved or compiled.
- No source row or existing curated family membership was altered.
- All human decisions remain pending.
- `main` and production data remain untouched.
