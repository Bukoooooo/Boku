# Manage-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Targeted manage-family spellings reconciled against exact active Boku vocabulary and POS metadata, with source checks for immediate bases.  
**Status:** Research-only. No words, POS metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot: `vocabulary.json` (10,865 entries) and `word-metadata.json` (11,423 records), fetched from this branch.

| Spelling | Active vocabulary | POS metadata | POS |
|---|---:|---:|---|
| manage | yes | yes | verb |
| management | yes | yes | noun |
| manager | no | no | — |
| managerial | yes | yes | adjective |
| managerially | no | no | — |
| manageable | no | no | — |
| manageability | no | no | — |
| managed | no | no | — |
| managing | no | no | — |
| mismanage | no | no | — |
| mismanagement | no | no | — |
| unmanageable | no | no | — |
| unmanageably | no | no | — |
| managemental | no | no | — |
| co-management | no | no | — |
| micromanage | no | no | — |
| micromanagement | no | no | — |
| self-management | no | no | — |
| managements | no | no | — |
| manageress | no | no | — |
| managerialism | no | no | — |

Three of the twenty-one checked spellings are active, and all three have POS metadata. The other eighteen are absent from both active vocabulary and metadata. Absence is not an import recommendation.

## Source-led lexical and morphological findings

1. **manage:** Entered English in the 1560s from horse-handling vocabulary, ultimately through French *manège* and Italian *maneggiare*, related to Latin *manus* (“hand”). Its later English sense broadened to directing or controlling. This historical borrowing does not prevent it from serving as the base for later English derivatives. [Etymonline](https://www.etymonline.com/word/manage).
2. **management:** Explicitly formed in English from *manage + -ment*. The noun is a direct derivative of the verb. [Etymonline](https://www.etymonline.com/word/management).
3. **manager:** Historically an English agent noun from *manage*. The exact Boku row is absent, so this remains a source-supported candidate, not a current dictionary entry. [Etymonline](https://www.etymonline.com/word/manager).
4. **managerial:** The existing case study identifies *manager + -ial* as its immediate formation. The exact Boku row is active as an adjective, but *manager* itself is absent. This creates a base-coverage gap worth tracking; do not silently redirect the edge to *manage*. [Wiktionary](https://en.wiktionary.org/wiki/managerial) · [Etymologically](https://etymologically.com/en/managerial).
5. **managerially:** Explicitly *managerial + -ly*, adverb. It is absent from Boku vocabulary and metadata. [Wiktionary](https://en.wiktionary.org/wiki/managerially).
6. **managerialism:** A noun formed from *managerial + -ism*. It is a recognized term, not merely a hypothetical spelling; however, it is absent from the current Boku dataset. [Cambridge](https://dictionary.cambridge.org/dictionary/english/managerialism) · [Wiktionary](https://en.wiktionary.org/wiki/managerialist).
7. **manageable / manageability / unmanageable:** The case-study sources identify *manageable* as *manage + -able*, *manageability* as *manageable + -ity*, and *unmanageable* as *un- + manageable*. Keep the immediate-base chain layered rather than attaching every item directly to *manage*. The exact spellings are absent from Boku. [Etymonline](https://www.etymonline.com/word/manageable) · [Etymonline](https://www.etymonline.com/word/manageability) · [Wiktionary](https://en.wiktionary.org/wiki/unmanageable).
8. **mismanage / mismanagement:** *Mismanage* is a prefixal verb from *mis- + manage*. *Mismanagement* is separately *mis- + management* and is attested earlier than *mismanage*. Do not force the noun to derive from the verb. Both are absent from Boku. [Etymonline](https://www.etymonline.com/word/mismanage) · [Etymonline](https://www.etymonline.com/word/mismanagement).
9. **managed / managing:** These are inflectional forms of the verb *manage*. If either has a lexicalized adjective or noun sense in the dictionary, that sense should receive its own POS/sense treatment rather than being conflated with the inflection.
10. **micromanage / micromanagement:** These are plausible compounds/prefixal formations in modern English, but exact source and immediate-base validation was not completed in this pass. Keep pending; do not create graph edges from segmentation alone.
11. **co-management / self-management:** Hyphenation and lexical status require separate normalization and source checks. Do not conflate these spellings with unhyphenated *management* or automatically create prefix edges.
12. **manageress:** A gender-marked agent noun with historical/register considerations. It is absent from the active dataset; inclusion should require a policy decision about gendered occupational forms and current usage, not merely morphological productivity.

## Candidate relation map and status

| Target | Proposed immediate base | Relation type | Status |
|---|---|---|---|
| management | manage#verb | English suffixation (-ment) | Strong |
| manager | manage#verb | English agent noun (-er) | Strong |
| managerial | manager#noun | English suffixation (-ial) | Strong; base absent in Boku |
| managerially | managerial#adjective | English suffixation (-ly) | Strong |
| managerialism | managerial#adjective | English suffixation (-ism) | Source-supported |
| manageable | manage#verb | English suffixation (-able) | Strong |
| manageability | manageable#adjective | English suffixation (-ity) | Strong |
| unmanageable | manageable#adjective | English prefixation (un-) | Strong |
| mismanage | manage#verb | English prefixation (mis-) | Strong |
| mismanagement | management#noun | English prefixation (mis-) | Strong; not from mismanage |
| micromanage | manage#verb | combining form / prefix-like micro- | Pending direct source |
| micromanagement | micromanage#verb or management#noun | layered formation | Pending immediate-base source |
| co-management | management#noun | prefixation (co-) | Pending lexicalization/normalization |
| self-management | management#noun | compound formation | Pending lexicalization/normalization |
| managed / managing | manage#verb | inflection / participle | Not derivational edges |

## Review outcomes

- Keep the layered structure *manage → manager → managerial → managerially / managerialism* distinct from the verb-based *manageable → manageability / unmanageable* branch.
- Keep *mismanagement* based on *management*, not on *mismanage*.
- Treat participles as inflectional unless a distinct lexicalized POS/sense is evidenced.
- The missing *manager* base alongside active *managerial* is a data-integrity / lexical coverage question, not permission to rewrite the immediate base.
- Do not add gendered, hyphenated, or technical compounds without explicit inclusion policy and direct source checks.
- No graph edge or family membership is approved for production. All 31 primary evidence-ledger human decisions remain pending.

## Sources

- [Etymonline: manage](https://www.etymonline.com/word/manage)
- [Etymonline: management](https://www.etymonline.com/word/management)
- [Etymonline: manager](https://www.etymonline.com/word/manager)
- [Etymonline: manageable](https://www.etymonline.com/word/manageable)
- [Etymonline: manageability](https://www.etymonline.com/word/manageability)
- [Etymonline: mismanage](https://www.etymonline.com/word/mismanage)
- [Etymonline: mismanagement](https://www.etymonline.com/word/mismanagement)
- [Wiktionary: managerial](https://en.wiktionary.org/wiki/managerial)
- [Wiktionary: managerially](https://en.wiktionary.org/wiki/managerially)
- [Wiktionary: unmanageable](https://en.wiktionary.org/wiki/unmanageable)
- [Cambridge: managerialism](https://dictionary.cambridge.org/dictionary/english/managerialism)
- [Etymologically: managerial](https://etymologically.com/en/managerial)
