# Linguabase word-family semantics and reuse gate

**Date:** 2026-12-11  
**Pinned source revision:** `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e`  
**Dataset release:** Linguabase v1.1 (November 2026)  
**License declared by dataset publisher:** CC0 1.0 Universal  
**Scope:** Research and import policy for Boku's morphology and vocabulary work.

## Findings

### 1. Licensing and redistribution

The Linguabase dataset card and publisher's download page identify the release as CC0 1.0, with commercial use permitted and no attribution required. This is a favorable redistribution position for Boku, subject to keeping the exact pinned source revision and its license evidence with any imported data.

- Dataset card: https://huggingface.co/datasets/linguabase/linguabase
- Publisher download page: https://www.linguabase.org/download.html
- Publisher's sample-data guide: https://www.linguabase.org/sample-data.html
- Versioned archive DOI: https://doi.org/10.5281/zenodo.20788427

The repository workflow pins a specific Hugging Face revision rather than downloading the mutable default branch. Preserve that revision and the SHA-256 checksums in all derived research artifacts.

### 2. The family table is intentionally mixed-relation

The publisher defines `word_families.relatives` as a list containing **inflections, derivations, and etymological relatives**. It is a family-membership list, not a typed, directed derivation graph. The public table example confirms that the list can mix:
- inflectional forms (e.g. `frosts`, `frosted`);
- derivational forms (e.g. `frostiness`, `defrost`);
- etymological or historically related items (e.g. `corona`, `corollary` in the `crown` family);
- multiword relatives (e.g. `elephant in the room`).

The table does not supply an explicit per-relative relation class, derivational direction, affix, morpheme boundary, POS pair, or source etymology for each individual pair. Do not convert a family membership into a direct derivational edge.

### 3. Quality signals and limitations

- v1.1 reports that 288,000 false cognates were removed from the word-family layer.
- The `core` word-family tier is described as additionally cleaned, including false-etymological-cognate removal and string-similarity filtering; it is not merely the full tier filtered by headword.
- The publisher nevertheless cautions that Linguabase is not ground truth, was built at scale with LLM assistance, and is not hand-verified end to end.
- Family membership should therefore be used as a discovery or corroboration lead, never as an automatic approval.

### 4. Correct Boku use

**Permitted research use:** lexical discovery, candidate family membership, review prioritization, finding potential missing vocabulary, and cross-checking whether two already-attested words may be related.

**Not permitted without independent adjudication:** direct parent-child edges, claims that a target was formed from a specific base, affix labels, root segmentation, POS inference, learner-facing family lists, or approval of a relationship.

For every candidate pair:
1. retain source revision, tier, exact source row number/ID, headword, relative, and original ordering;
2. keep the Linguabase relation undirected;
3. check both endpoints against Boku's canonical vocabulary and independent lexical sources;
4. compare against MorphyNet without treating shared/overlapping evidence as independent;
5. distinguish active MorphyNet matches from quarantined/review-only matches;
6. require historical/formation evidence and a separate human decision before creating a directed derivational edge;
7. route inflectional, etymological, multiword, affix-like, proper-name, and sense-ambiguous cases separately.

### 5. Existing workflow safeguards

The current research scripts preserve the source row and membership direction as a source presentation detail, but explicitly state that this does not establish derivational direction. The family membership queue prioritizes rows by Boku endpoint coverage and MorphyNet pair status. These tiers are prioritization signals only.

The vocabulary audit separately joins Linguabase's vocabulary to Boku, MorphyNet POS, WordNet POS, and SCOWL lexical attestation. Linguabase familiarity is not POS evidence, and a missing external POS match is not proof that a string is not a word.

The content-safety join retains all source label rows, flags duplicate label rows, uses an exact case-sensitive join, and keeps missing labels pending. It does not issue a safety approval. All audience-facing candidate words still require human content review.

## Decision

Linguabase is a **high-value, CC0, review-only supplemental source**. It can substantially expand discovery and lexical prioritization, but its mixed, undirected family-membership list must never be imported as a direct derivational graph. Keep the source evidence and the Boku adjudication layer separate.

No Linguabase rows, candidate edges, vocabulary entries, metadata, human decisions, or learner-facing data are approved by this document. No production files or `main` branch are changed.

## Evidence references

- Dataset card and license: https://huggingface.co/datasets/linguabase/linguabase
- Table examples and `word_families` definition: https://www.linguabase.org/sample-data.html
- Download page and CC0 statement: https://www.linguabase.org/download.html
- Pinned source revision in Boku workflow: `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e`
