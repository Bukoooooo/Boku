# Boku curated-family missing-word review queue

**Date:** 2026-12-12  
**Input comparison:** `word-families.json` versus `vocabulary.json`, cross-referenced with the 31 named-family seed audits.  
**Status:** Research-only review queue. This document does not add words to the active vocabulary or approve graph edges.

## Why these 28 words are prioritized

The lexical coverage audit found 184 named-family expected lemmas absent from active `vocabulary.json`. Of those, 28 already occur in one or more curated family membership groups in `word-families.json`. They are therefore the smallest practical first-pass review batch: the project already records them as family-membership candidates, but the active dictionary does not contain them.

Their membership does **not** prove that every word is a direct derivative of the family label. Each still needs lexical definition, POS, sense, source provenance, spelling, licensing, and immediate-base review.

## Candidate review list

| Family | Missing word | Expected POS | Relation/source caution |
|---|---|---|---|
| beauty | beautify | verb | English derivative candidate from beauty; verify the relevant lexical sense. |
| beauty | beautification | noun | Competing immediate-base analyses: beauty + -fication or beautify + -ication. Keep parent unresolved unless a lexical source settles it. |
| create | creatively | adverb | Candidate creative + -ly; check exact POS/sense record. |
| create | recreate | verb | Separate “create anew” from “refresh/restore” senses; do not collapse homographs. |
| create | recreation | noun | Distinguish leisure/refreshment borrowing history from the “re-creation” sense. |
| different | differ | verb | Historical base for different/difference, but those are French/Latin borrowings, not automatically English suffixal children. |
| nation | nationally | adverb | Candidate national + -ly; verify exact lexical row. |
| nation | internationally | adverb | Candidate international + -ly; verify exact lexical row. |
| possible | impossibly | adverb | Candidate impossible + -ly; keep sense and POS explicit. |
| employ | employ | verb / noun | The verb is borrowed from Old French; the noun is a separate French borrowing. Keep POS nodes distinct. |
| decide | indecisive | adjective | Explicit in- + decisive; not the same formation as undecided. |
| move | movable | adjective | Entered through Old French; preserve borrowing history and any later English reanalysis separately. |
| move | immovable | adjective | in- + movable; preserve the borrowed base and prefix relation. |
| form | informative | adjective | Medieval Latin borrowing from informativus, not automatically English inform + -ative. |
| form | misinformation | noun | Explicit mis- + information; immediate base is the noun information. |
| use | usefully | adverb | Candidate useful + -ly; verify exact lexical row. |
| use | uselessly | adverb | Candidate useless + -ly; verify exact lexical row. |
| use | reuse | verb / noun | Verb is re- + use; noun use is a later POS/sense branch. |
| use | reusable | adjective | Candidate re- + usable, not necessarily directly from use. |
| care | carelessly | adverb | Candidate careless + -ly; verify exact lexical row. |
| care | carelessness | noun | Old English -ness formation; modern “heedlessness” sense may be a later fresh formation. |
| help | helpfully | adverb | Candidate helpful + -ly; verify exact lexical row. |
| help | helplessly | adverb | Candidate helpless + -ly; verify exact lexical row. |
| help | helper | noun | Agent noun from help (verb), not from the noun node. |
| manage | manager | noun | Agent noun from manage (verb). |
| manage | mismanage | verb | Explicit mis- + manage. |
| manage | manageable | adjective | Explicit manage + -able. |
| write | rewrite | verb / noun | Verb is re- + write; noun use is a later POS/sense branch. |

## Review order

1. **Confirm dictionary-entry suitability first.** A candidate must be a lexical item with a definable sense, not merely a generated spelling or inflection.
2. **Resolve POS and homography.** In particular, *employ*, *recreate*, *recreation*, *reuse*, and *rewrite* need POS/sense-aware records.
3. **Preserve source history.** *Movable*, *informative*, *recreation*, and *employ* illustrate why the current English spelling may not reflect the original English formation pathway.
4. **Record the immediate base separately from the family root.** Examples include *helpful → helpfully*, *careless → carelessly*, and *usable → reusable*.
5. **Do not create production edges from this queue.** The case-study notes and primary evidence ledger remain research material until a human decision is recorded and validators pass.

## Decision boundary

This queue is a prioritized candidate list, not an import instruction. No entries were inserted into `vocabulary.json`, `word-metadata.json`, or `word-families.json`. No named-family human decisions or graph approvals were changed.
