# Produce-family lexical coverage, POS, and layered-base audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Nine named expected forms; exact Boku coverage/POS reconciliation; historical borrowing, noun/adjective branches, and competing immediate-base analyses.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## 1. Exact Boku coverage

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| produce | noun, verb | yes | yes |
| producer | noun | yes | yes |
| product | noun | yes | yes |
| production | noun | yes | yes |
| productive | adjective | yes | yes |
| productivity | noun | yes | yes |
| reproduce | verb | yes | yes |
| reproduction | noun | yes | yes |
| reproducible | — | no | no |

**Coverage: 8/9 active, 1/9 missing.** All nine remain pending in the lexical snapshot. The missing adjective is not imported or approved by this audit.

## 2. Historical base: produce

**Produce** is a verb and noun in Boku. The verb entered English from Latin *producere* (“lead/bring forth, draw out”), built historically from Latin *pro-* + *ducere*. The noun **produce** is a separate lexical POS use and should not be conflated with the verb's inflections.

## 3. Historical borrowing branches: product, production, productive

### product

**Product** is a noun historically from Latin *productum*, the past participle of *producere*. It is related to produce through Latin derivation, not a modern English **produce + -t** formation.

### production

**Production** is a noun with a history through Latin/Medieval Latin and French. It should remain a historically borrowed noun branch. Do not force a simple English **produce + -tion** derivation solely from the modern spelling.

### productive

**Productive** is an adjective that entered through French *productif* or Late Latin *productivus*, based on the participial stem of *producere*. Its historical formation is not simply a modern English **product + -ive** operation.

### productivity

**Productivity** is a noun formed from **productive + -ity**. This is the clear modern layered path. Keep it distinct from the historical formation of productive itself.

## 4. Re- branch and competing noun pathways

### reproduce

**Reproduce** is a verb formed with **re- + produce** (“bring into existence again”), probably on the model of French *reproduire*. Its later senses include copying/representing and biological generation. Keep these senses distinct.

### reproduction

**Reproduction** is a noun with multiple senses: biological production of offspring, making copies, recorded-sound quality, and an individual copy. Its derivational history is not a single uncontested English suffix operation:

- Etymonline's entry on **reproduce** describes **reproduction** as a related form.
- Wiktionary analyzes **reproduction** as **re- + production**, making **production#noun** the immediate base.
- The broader historical French/Latin borrowing history should remain visible.

For the learner-facing directed graph, preserve **production#noun → reproduction#noun** as a supported noun-based candidate, while retaining the alternate noun-of-action/history relation. Do not automatically assert **reproduce#verb + -tion** as the only immediate base.

## 5. Reproducible spelling and base

**Reproducible** is an adjective meaning capable of being produced or done again in the same way. Oxford confirms adjective POS.

Wiktionary explicitly analyzes **reproducible** as **reproduce + -ible**. Etymonline records **reproduceable** as an alternative historical spelling formed with **-able**, and **reproductible** as another form with a different immediate base (**reproduction + -able**). Keep these spellings and morphological pathways separate; do not silently normalize them into one node or one suffix analysis.

The named seed expects the spelling **reproducible**, which is absent from active Boku. This audit records its lexical/POS evidence only and does not authorize import.

## 6. Candidate relation map (not approved)

| Target | POS | Immediate base / history | Review treatment |
|---|---|---|---|
| product | noun | Latin *productum* from past participle of *producere* | Historical borrowing/formation |
| production | noun | Latin/Medieval Latin/French borrowing history | Historical noun branch |
| producer | noun | produce#verb + agent suffix / Latin agent-noun history | Preserve historical and synchronic analyses |
| productive | adjective | French *productif* / Late Latin *productivus* from participial stem | Borrowing/history, not simple English suffixation |
| productivity | noun | productive#adjective + -ity | Clear layered derivation |
| reproduce | verb | re- + produce#verb | Prefixal verb |
| reproduction | noun | re- + production#noun; related historical noun-of-action formation | Preserve alternative pathway |
| reproducible | adjective | reproduce#verb + -ible | Strong candidate, absent from active Boku |
| reproduceable | adjective | reproduce#verb + -able | Variant spelling, distinct form |
| reproductible | adjective | reproduction#noun + -able | Distinct immediate base |

## 7. Evidence additions

The external evidence ledger now includes Oxford dictionary records for reproducible, reproduce, reproduction, and productive, plus Longman word-family corroboration and an Etymonline source for reproduce. These records confirm POS and support the historical/pathway distinctions; they do not approve graph edges.

## 8. Sources

- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/reproducible
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/reproduce
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/reproduction
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/productive
- Longman Dictionary of Contemporary English, product word-family entry: https://education320.com/files/wdpdf/455.product.pdf#page=3
- Etymonline: https://www.etymonline.com/word/produce
- Etymonline: https://www.etymonline.com/word/product
- Etymonline: https://www.etymonline.com/word/production
- Etymonline: https://www.etymonline.com/word/productive
- Etymonline: https://www.etymonline.com/word/productivity
- Etymonline: https://www.etymonline.com/word/reproduce
- Etymonline: https://www.etymonline.com/word/reproductive
- Etymonline: https://www.etymonline.com/word/reproductible
- Wiktionary: https://en.wiktionary.org/wiki/reproducible
- Wiktionary: https://en.wiktionary.org/wiki/reproduction

## Review boundary

This report is a coverage and evidence audit only. Do not import **reproducible** automatically. Keep historical Latin/French formations distinct from productive modern English derivation; preserve the noun-based **re- + production** path for reproduction alongside its alternative historical account; and keep reproducible, reproduceable, and reproductible separate. All human decisions remain pending.
