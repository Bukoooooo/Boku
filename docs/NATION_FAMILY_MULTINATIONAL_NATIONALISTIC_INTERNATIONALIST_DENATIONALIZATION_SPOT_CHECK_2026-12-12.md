# Nation-family: multinational, nationalistic, internationalist, denationalization

**Date:** 2026-12-12  
**Scope:** Exact lexical/POS and immediate-base review for four remaining priority forms.  
**Boku snapshot:** Exact case-sensitive lookups against the research branch's `vocabulary.json` and `word-metadata.json`.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-supported formation | Boku status |
|---|---|---|---|
| multinationally | adverb | `multinational + -ly`; the adjective *multinational* is `multi- + national`. | Absent |
| nationalistic | adjective | `nationalist + -ic`; *nationalist* is `national + -ist`. | Absent |
| internationalist | adjective and noun | `international + -ist`; *international* itself is historically `inter- + national`. | Absent |
| denationalization | noun | `de- + nationalization`; *denationalization* is also related to the verb *denationalize*, historically borrowed from French *dénationaliser*. | Absent |

## Source and morphology notes

1. **Multinationally:** The available lexical record gives the adverb as *multinational + -ly*. *Multinational* is independently analyzed as *multi- + national*. Therefore the direct immediate base of the adverb is the adjective *multinational*, not *nation* or *national*. Wiktionary lists *multinationally* as a derived term under *multinational*; a structured Wiktionary-derived extract supplies the explicit *multinational + -ly* segmentation.  
   Sources: [multinational (Wiktionary)](https://en.wiktionary.org/wiki/multinational), [multinational (Etymonline)](https://www.etymonline.com/word/multinational), [multinationally (Kaikki/Wiktionary extract)](https://kaikki.org/dictionary/English/meaning/m/mu/multinationally.html).

2. **Nationalistic:** The lexical entry explicitly analyzes *nationalistic* as *nationalist + -ic*. *Nationalist* is independently analyzed as *national + -ist* and is both an adjective and a noun in English. Keep the layered sequence *national → nationalist → nationalistic*; do not flatten *nationalistic* into a direct *nation + -istic* edge without a source that supports that immediate base. Cambridge confirms the adjective POS and gives a current definition.  
   Sources: [nationalistic (Wiktionary-derived entry)](https://0.comy.workers.dev/https/en.wiktionary.org/wiki/nationalistic), [nationalist (Wiktionary)](https://en.wiktionary.org/wiki/nationalist), [nationalistic (Cambridge Dictionary)](https://dictionary.cambridge.org/dictionary/english/nationalistic), [nationalist (Etymonline)](https://www.etymonline.com/word/nationalist).

3. **Internationalist:** Wiktionary explicitly gives *international + -ist* and records both adjective and noun uses. The adjective means relating to internationalism; the noun includes a supporter of internationalism and a sportsperson representing their country. Keep the polysemy and POS split; the noun's sports sense is not a separate derivational formation.  
   Source: [internationalist (Wiktionary)](https://en.wiktionary.org/wiki/internationalist).

4. **Denationalization:** Wiktionary explicitly gives *de- + nationalization*. Etymonline traces *denationalize* to French *dénationaliser* and relates it to *de- + nationalize*. The noun is therefore best treated as a layered formation through *nationalization* or as a noun related to the borrowed verb *denationalize*, with both evidence paths retained. It should not be represented as a direct *de- + nation + -ation* derivation that skips *nationalize/nationalization*.  
   Sources: [denationalization (Wiktionary)](https://en.wiktionary.org/wiki/denationalization), [denationalize (Etymonline)](https://www.etymonline.com/word/denationalize).

## Exact Boku dataset reconciliation

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| multinationally | Absent | None |
| multinational | Absent | None |
| nationalistic | Absent | None |
| nationalist | Present | adjective, noun |
| internationalist | Absent | None |
| international | Present | adjective, noun |
| denationalization | Absent | None |
| denationalize | Absent | None |
| nationalize | Absent | None |
| national | Present | adjective, noun |
| nation | Present | noun |

Only *nation#noun*, *national#adjective/noun*, *nationalist#adjective/noun*, and *international#adjective/noun* are active Boku entries in this check. The four target forms are not active searchable Boku entries. The external POS and derivation evidence does not authorize importing them or adding family edges.

## Decision boundary

- Preserve *multinationally → multinational#adjective* as the immediate-base path.
- Preserve *nationalistic → nationalist* and *nationalist → national* as separate layers.
- Preserve both adjective and noun senses of *internationalist*.
- Keep *denationalization*'s layered path and French borrowing history distinct; do not invent a direct edge from *nation*.
- No human decisions, production edges, or vocabulary additions are approved by this note.
