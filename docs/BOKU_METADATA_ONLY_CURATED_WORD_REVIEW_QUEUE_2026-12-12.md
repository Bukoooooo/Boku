# Boku metadata-only curated-word review queue

**Date:** 2026-12-12  
**Inputs:** `vocabulary.json`, `word-metadata.json`, and `word-families.json`.  
**Status:** Research-only. No active vocabulary or metadata was changed.

## Finding

Five words occur in curated family membership groups and have POS/syllable metadata, but have no row in active `vocabulary.json`:

| Word | Curated family | POS metadata | Syllables | Evidence / review note |
|---|---|---|---:|---|
| differ | differ | verb | 2 | Common verb; historically from Old French *differer* and Latin *differre*. Check whether it was intentionally omitted or accidentally removed. |
| rely | rely | verb | 2 | Common verb; from Old French *relier*, ultimately Latin *religare*. The curated family uses it as the base for *reliable*. |
| wonderful | wonder | adjective | 3 | Common adjective; Old English wonder + -ful. Curated family also includes *wonderfully* and *wonderment*. |
| knowledge | know | noun | 2 | Common noun; Old English *cnawlece*, with an obscure second element. Curated family includes *knowledgeable*. |
| knowledgeable | know | adjective | 4 | Valid adjective; source records an older “capable of being known” sense and a later “having knowledge” sense, probably a new formation. |

## Why these five deserve a separate check

- All five already have POS and syllable metadata, unlike 61 other curated words missing from both the active vocabulary and metadata.
- All five occur in curated family groups, so their absence from active vocabulary may affect family navigation or word-card lookup.
- The metadata source identifies POS as based on Princeton WordNet 3.1, with manual tagging for common function words. It does not explain why these five have metadata but no active vocabulary row.
- This is not proof that the words were accidentally deleted. They may have been deliberately excluded from the active dictionary.

## Review recommendation

Check repository history and the current vocabulary inclusion policy before restoring any of these words. If approved, each needs its complete vocabulary record (definition, syllables, POS, licensing/provenance, and any required display metadata), not merely a word string. Do not infer or create a derivational edge from curated family membership alone.

Sources: [differ](https://www.etymonline.com/word/differ), [rely](https://www.etymonline.com/word/rely), [wonderful](https://www.etymonline.com/word/wonderful), [knowledge](https://www.etymonline.com/word/knowledge), [knowledgeable](https://www.etymonline.com/word/knowledgeable).

