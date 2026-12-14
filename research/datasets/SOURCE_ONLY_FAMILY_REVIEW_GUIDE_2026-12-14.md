# Source-only family review guide — 2026-12-14

## What to review

Use `source-only-family-review-oewn-priority.csv` from the latest Etymology-DB audit artifact. It contains 221 single-token candidate/anchor pairs linked to an existing curated Boku family base, ordered by OEWN evidence.

The first 32 rows are the strongest direct-relation/full-POS review leads (19 direct family-base matches and 13 direct anchor-pair matches):
- Priority 1: direct OEWN derivation relation to a curated family base and a full POS match.
- Priority 2: direct OEWN derivation relation to the Boku anchor and a full POS match.

The remaining rows are still available for review but have weaker or incomplete lexical/relation evidence. In particular:
- Etymology-DB contributes 65 rows, but only 3 candidates have OEWN headwords, none with comparable POS or direct OEWN derivation-pair evidence.
- MorphyNet contributes 156 rows, with OEWN headword/POS and relation evidence varying by row.
- Bound forms, multiword candidates, and hyphenated compounds are excluded from this compact shortlist and remain in the full source-only queues.

## Decision values

- `accept_derivational`: accept only after confirming a useful synchronic derivation.
- `reject_inflection`: reject an inflectional or grammatical form.
- `reject_non_derivational`: reject an etymological, semantic, orthographic, or otherwise unsuitable relation.
- `reject_lexical`: reject an unsuitable/non-English/non-standalone lexical item.
- `ambiguous`: retain because the evidence is mixed; explain why.
- `defer`: retain because a specific piece of evidence is missing.

## Required fields

For every decided row:
- `review_decision`
- `reviewed_by`: reviewer identifier/handle
- `reviewed_at`: ISO 8601 timestamp, for example `2026-12-14T12:30:00Z`

For `accept_derivational`:
- `accepted_family_base` must be one of the row's `curated_family_bases`.
- `decision_evidence` must explain the derivation and evidence, including POS, affix/morpheme, spelling, sense, and why the form is not merely an inflection.
- If a MorphyNet possible-inflection flag is present, set `override_inflection_flag=true` and explain the override in `reviewer_notes`.

For rejection decisions, provide evidence or reviewer notes. For `ambiguous` and `defer`, reviewer notes are required. Do not mark a candidate accepted just because OEWN contains its headword or a derivation edge.

## Evidence interpretation

- OEWN headword presence is lexical attestation, not proof of the candidate's relation to the Boku family base.
- OEWN derivation edges are useful separate relation evidence, but can connect different senses or lexicalized forms.
- A full POS match means every source candidate POS category is represented in OEWN; it does not prove sense identity. For MorphyNet adjective POS `J`, either OEWN `a` (adjective) or `s` (satellite adjective) satisfies the category; both are not required. Extra OEWN POS values do not invalidate a match.
- A partial POS match means only some candidate POS values are represented; explain the mismatch before accepting.
- A POS mismatch requires explicit explanation and should normally be rejected, deferred, or marked ambiguous unless strong evidence resolves it.
- Etymology-DB does not provide candidate POS. Its three OEWN-attested rows therefore remain POS-not-comparable.
- MorphyNet and Etymology-DB share Wiktionary lineage. Their overlap is not independent corroboration.
- MorphyNet English derivations have a possible CogNet v2.0 enrichment dependency under CC BY-NC-SA 4.0. The exact affected rows are not identified; this guide supports local review only and does not authorize public redistribution. The near-identical UniMorph derivation export is not a clean independent substitute.
- No common inflection-pattern flag is only a heuristic result, not proof of derivation.

## Validation

After editing the ranked CSV, save the completed decisions as a CSV and run:

```bash
python research/datasets/validate_source_only_family_review.py \
  --decisions path/to/completed-source-only-review.csv \
  --etymology-db path/to/etymology-db-only-pair-priority.csv \
  --morphynet path/to/morphynet-only-pair-priority.csv \
  --summary path/to/source-only-review-validation.json
```

The validator checks the exact source/pair against the current curated-family shortlist, supported decisions, accepted family base, evidence, reviewer identity/timestamp, and inflection overrides. A valid decision file remains a review proposal only.

## Production boundary

This review process does not edit `vocabulary.json`, `word-families.json`, the website, or `main`. Any later production proposal requires a separate explicit approval and its own validation.


## Sense-context evidence packet

The latest audit artifact also includes `source-only-family-review-evidence-packet.csv`. It joins each shortlisted candidate, matched anchor, and curated family base to OEWN sense records and their synset definitions. It preserves sense IDs, synset IDs, POS, and OEWN derivation targets.

In the latest successful run:
- 221 review rows were enriched.
- 86 rows had candidate-side OEWN definitions.
- All 221 rows had at least one definition among candidate, anchor, or family-base senses.
- 3,183 candidate/anchor/family-base sense records carried definitions.
- No examples were available in the selected records.

Use the definition packet to inspect possible sense differences, not to infer that two words share a sense or that a derivation is valid. The 32 highest-priority direct-relation/full-POS rows remain the first review leads, but every row requires human linguistic review. Preserve OEWN and Princeton WordNet attribution.

## Preliminary triage notes

A separate model-assisted, non-binding triage of the 21 strongest relation-plus-full-POS leads is documented in [docs/SOURCE_ONLY_FAMILY_TOP21_TRIAGE_2026-12-14.md](../../docs/SOURCE_ONLY_FAMILY_TOP21_TRIAGE_2026-12-14.md). It distinguishes 17 new-headword candidates from 4 existing Boku words that need family-link review. It does not fill or replace the human decision CSV.


## Hyphenated compound safeguard

The latest source-only audit classifies hyphenated forms separately from ordinary single-token words. They remain in the full review queues but are demoted to `manual_hyphenated_compound_review` and excluded from the compact single-word shortlist. In the current source-only pair queues this affects 201 Etymology-DB pairs and 427 MorphyNet pairs. The correction removed 5 Etymology-DB and 12 MorphyNet rows from the compact shortlist; none of the 21 strongest relation-plus-full-POS leads were removed.

## Expanded 32-lead triage

The current model-assisted review notes are in [docs/SOURCE_ONLY_FAMILY_TOP32_TRIAGE_2026-12-14.md](../../docs/SOURCE_ONLY_FAMILY_TOP32_TRIAGE_2026-12-14.md). They include the 11 candidates promoted after the adjective/satellite-adjective POS correction. The older top-21 note is retained as a historical pre-correction snapshot.

The one remaining partial-POS headword-only row is `believing`: MorphyNet supplies `N;V` with a possible-inflection/gerund flag, while OEWN attests only `N` and has no direct derivation-pair match. It is already in Boku and is excluded from the top-32 pack; treat it as a gerund/inflection review, not an automatic family addition.


## Focused 32-row review file

The latest audit artifact also contains `top-oewn-family-review-pack.csv`, a focused 32-row template. It includes only direct OEWN relation evidence to either the known anchor or curated family base, plus a full POS match. It retains synset context and all blank human-decision fields. In the verified run, the pack contains 13 anchor-pair priority rows and 19 family-base priority rows, covering 23 curated family bases. No decisions are filled.

Use this file for the first review pass; use the 221-row file when broader lower-priority review is needed. The focused pack is still not an approved patch and must not be imported automatically. See [workflow #49210450269](https://github.com/Bukoooooo/Boku/actions/runs/49210450269).


## Linguabase core familiarity signal

The latest artifact adds Linguabase core v1.1 metadata to the 221-row evidence packet. It matches 96 of 216 unique candidate words and 100 review rows:
- Etymology-DB: 7 of 65 rows have a core match.
- MorphyNet: 93 of 156 rows have a core match.
- The focused top-32 pack has 30 core matches; `acceptation` and `informatory` are the two without a core match.

This is a weak editorial/familiarity signal, not a correctness or learner-level label. A core match does not prove a word is common, standard, derivational, or suitable; absence from core does not prove a word is invalid. Preserve the CC0 1.0 source attribution and version metadata.

The enriched 221-row file is `source-only-family-review-evidence-with-linguabase.csv`; the focused 32-row pack also carries the same metadata.

The 65 Etymology-DB-only curated-family leads are analyzed separately in [docs/ETYMOLOGY_DB_ONLY_FAMILY_LEADS_TRIAGE_2026-12-14.md](../../docs/ETYMOLOGY_DB_ONLY_FAMILY_LEADS_TRIAGE_2026-12-14.md). Only 7 match Linguabase core, 3 have OEWN headwords, and none have a direct OEWN derivation-pair match; keep them deferred pending POS and lexical verification.
