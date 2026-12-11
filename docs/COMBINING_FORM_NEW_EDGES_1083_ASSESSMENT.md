# New combining-form edge assessments: workflow #1083 additions

**Date:** 2026-12-11  
**Input:** workflow #1083 artifact `16509815774`  
**Ledger:** `data/research/combining_form_edge_decisions.json`

## Reconciliation

The previous research ledger contained 319 assessed combining-form edges. The current #1083 queue contains 330. Comparing exact edge IDs shows that all 319 prior IDs remain and 11 new IDs were added.

The 11 new entries have now received preliminary, source-linked assessments in the research ledger:
- **5** `likely_valid_combining_form_compound`
- **6** `needs_sense_review`
- **0** human decisions entered
- **0** edge approvals
- **0** production approvals

The 11 entries are added with their exact MorphyNet edge IDs, source/target lemmas, source rows, rationale, and assessment URLs. All human review fields remain pending and both approval fields remain false.

## Five direct combining-form candidates

| Source → target | Form | Evidence |
|---|---|---|
| `pathogenic → cytopathogenic` | `cyto-` | Dictionary.com explicitly gives `cyto- + pathogenic`: https://www.dictionary.com/browse/cytopathogenic |
| `theism → monotheism` | `mono-` | Etymonline explicitly gives `mono- + -theism`: https://www.etymonline.com/word/monotheism |
| `phoneme → morphophoneme` | `morpho-` | Dictionary.com explicitly gives `morpho- + phoneme`: https://www.dictionary.com/browse/morphophoneme |
| `phonemic → morphophonemic` | `morpho-` | Dictionary.com gives `morph(eme) + -o- + phonemic`; Collins defines the specialist adjective: https://www.dictionary.com/browse/morphophonemic and https://www.collinsdictionary.com/us/dictionary/english/morphophonemic |
| `phonemics → morphophonemics` | `morpho-` | Collins explicitly gives `morpho- + phonemics`: https://www.collinsdictionary.com/dictionary/english/morphophonemics |

These remain preliminary candidates, not approved edges.

## Six edges retained for sense/layer review

| Proposed source → target | Form | Why it is not auto-approved |
|---|---|---|
| `theist → monotheist` | `mono-` | Etymonline gives the immediate formation as `monotheism + -ist`: https://www.etymonline.com/word/monotheist |
| `theistic → monotheistic` | `mono-` | Etymonline gives the immediate formation as `monotheist + -ic`: https://www.etymonline.com/word/monotheistic |
| `theism → polytheism` | `poly-` | Etymonline and Oxford trace the word through French to Greek `polytheia/polytheos`; the relation to standalone English `theism` is a historical constituent issue: https://www.etymonline.com/word/polytheism and https://www.oxfordlearnersdictionaries.com/definition/english/polytheism |
| `theist → polytheist` | `poly-` | Etymonline gives the immediate formation as `polytheism + -ist`: https://www.etymonline.com/word/polytheist |
| `theistic → polytheistic` | `poly-` | Wiktionary gives `poly- + theistic`, while the family also has a layered `polytheism → polytheist → polytheistic` path. Immediate parent needs adjudication: https://en.wiktionary.org/wiki/polytheistic |
| `gnostic → telegnostic` | `tele-` | Collins treats *telegnostic* as a derived form of *telegnosis*, whose formation is `tele- + -gnosis`; other sources give `tele- + gnostic`. Preserve the competing segmentation for sense review: https://www.collinsdictionary.com/dictionary/english/telegnosis and https://bigdict.org/define/t/telegnostic |

## Main finding

A word can visibly contain a combining form and still not be directly derived from the MorphyNet source lemma. The monotheist/polytheist adjective and agent-noun cases demonstrate why Boku must distinguish:
- a combining-form construction;
- an immediate derivational parent;
- a historical/Greek constituent;
- a later layered derivation.

The ledger now records that distinction without making human decisions. The next pipeline run should compile 330 entries with 318 likely-valid preliminary assessments and 12 sense-review cases, while retaining 330 pending human decisions and zero approvals.
