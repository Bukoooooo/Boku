# Nation-family lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry and immediate-base checks for *multinationally*, *nationalistic*, *internationalist*, and *denationalization*.  
**Boku snapshot:** The named-family lexical coverage audit records all four spellings as absent from active `vocabulary.json`, absent from `word-metadata.json`, and still pending human review.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation | Treatment |
|---|---|---|---|
| multinationally | adverb | `multinational + -ly` | Immediate base is the adjective *multinational*, not directly *national*. *Multinational* itself is formed from *multi- + national* and has adjective and noun uses. |
| nationalistic | adjective | `nationalist + -ic` | Preserve the intermediate adjective/noun *nationalist*. Do not attach directly to *nation* or *national*. The source defines it as relating to or advocating nationalism. |
| internationalist | adjective and noun | `international + -ist` | Keep POS-specific nodes: adjective “of or pertaining to internationalism” and noun “advocate of internationalism” (with an additional Scottish sports sense). Its immediate base is *international*. |
| denationalization | noun | Competing analyses: Wiktionary gives `de- + nationalization`; Oxford lists it as the noun for the process of *denationalize*, while Etymonline traces *denationalize* through French *dénationaliser* and relates it to `de- + nationalize`. | Preserve the competing pathways and the verb-to-noun relationship. Do not decide whether the best synchronic immediate base is *nationalization* or *denationalize* without further historical/sense evidence. |

## POS and source notes

1. **Multinationally:** Wiktionary explicitly gives *multinational + -ly* and labels the result an adverb. The base *multinational* is an adjective and also a noun meaning a multinational company.  
   Sources: [multinationally](https://en.wiktionary.org/wiki/multinationally), [multinational](https://en.wiktionary.org/wiki/multinational), [Etymonline: multinational](https://www.etymonline.com/word/multinational).

2. **Nationalistic:** Wiktionary explicitly gives *nationalist + -ic* and labels the result an adjective. The *nationalist* entry gives its own formation as *national + -ist*. This creates a two-step chain, not a direct *national → nationalistic* edge.  
   Sources: [nationalistic](https://en.wiktionary.org/wiki/nationalistic), [nationalist](https://en.wiktionary.org/wiki/nationalist).

3. **Internationalist:** Wiktionary explicitly gives *international + -ist* and lists both adjective and noun sections. The noun has multiple senses, including an advocate of internationalism and a chiefly Scottish sports-player sense. Keep these senses distinct in any later sense-aware family graph.  
   Sources: [internationalist](https://en.wiktionary.org/wiki/internationalist), [international](https://en.wiktionary.org/wiki/international), [Etymonline: internationalism](https://www.etymonline.com/word/internationalism).

4. **Denationalization:** Wiktionary gives the noun formation as *de- + nationalization*. Oxford defines the noun as the process of transferring a company or industry from state ownership to private ownership. Etymonline traces *denationalize* to French *dénationaliser*, with an early sense of depriving someone of nationality and a later privatization sense. These sources support lexical existence and a relationship to *denationalize*, but they do not eliminate the alternative compositional analysis.  
   Sources: [denationalization (Wiktionary)](https://en.wiktionary.org/wiki/denationalization), [denationalization (Oxford)](https://www.oxfordlearnersdictionaries.com/definition/english/denationalization), [denationalize (Etymonline)](https://www.etymonline.com/word/denationalize).

## Boku dataset reconciliation

The machine-readable coverage snapshot `data/research/word_family_lexical_coverage_audit.json` reports:

| Lemma | Active vocabulary | POS metadata | Review state |
|---|---|---|---|
| multinationally | Absent | None | Pending |
| nationalistic | Absent | None | Pending |
| internationalist | Absent | None | Pending |
| denationalization | Absent | None | Pending |

These are valid source-attested lexical candidates, but they are not current Boku dictionary entries. The research does not imply that all four should be imported. Dictionary inclusion, learner usefulness, POS/sense coverage, and family-edge adjudication remain separate decisions.

## Decision boundary

- Keep *multinationally → multinational#adjective* as the immediate-base candidate.
- Keep *nationalistic → nationalist#adjective* as the immediate-base candidate, with *nationalist → national#adjective* as a separate step.
- Keep *internationalist → international#adjective* while preserving both adjective and noun POS/senses.
- Keep the two *denationalization* analyses open; retain the historical French pathway and the modern English morphological interpretation as separate evidence.
- No human decisions or production edges are approved by this note.
