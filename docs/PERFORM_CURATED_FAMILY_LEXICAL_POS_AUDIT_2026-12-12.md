# Perform curated-family lexical/POS and derivation audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Curated forms *perform, performance, performer,* and *performing*, plus source-attested derivatives *performable, performability, performative, outperform,* and *underperform*.  
**Status:** Research-only. No active vocabulary, POS metadata, curated membership, graph edges, approvals, or `main` changes.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| perform | verb | Borrowed through Anglo-French from Old French *parfornir*, with its form influenced by *forme* | Preserve the borrowing history. Do not infer that the English verb was transparently coined as `per- + form`. |
| performance | noun | `perform#verb + -ance` | Etymonline explicitly gives *perform + -ance* and dates the noun to the late 15th century. This is derivation, not an inflectional form of the verb. |
| performer | noun | `perform#verb + -er` | Etymonline identifies it as an agent noun from *perform*; Oxford-derived lexicographic material confirms the person who performs sense. |
| performing | verb form; also adjective/noun use | Inflectional `perform + -ing` for participle/gerund; lexical noun use requires sense/POS treatment | Do not automatically list it as a derivational lemma. The noun *performing* (“the act/process of performing”) is distinct from the participial verb form, though related. |
| performable | adjective | `perform#verb + -able` | Oxford-derived entry lists it as a derivative of *perform*. |
| performability | noun | `performable#adjective + -ity` | Oxford-derived entry lists it as a derivative of *performable*; keep the intermediate adjective rather than skipping directly to *perform*. |
| performative | adjective and noun | `perform#verb + -ative/-ive` | Etymonline dates it to 1955 and notes it was coined by J. L. Austin. The adjective and noun uses should be separate POS/sense records. |
| outperform | verb | `out- + perform#verb` | Etymonline dates it to 1915 and explicitly gives *out- + perform*. |
| underperform | verb | `under- + perform#verb` | Etymonline lists it as a related form of *perform*; keep it as a separate prefixed verb candidate. |

## Source evidence

1. **Perform:** Etymonline traces the verb through Anglo-French *performer/performir*, altered under the influence of Old French *forme*, from Old French *parfornir*. The historical influence of *forme* does not establish a simple English `per- + form` segmentation.  
   Source: [Etymonline: perform](https://www.etymonline.com/word/perform).

2. **Performance:** Etymonline explicitly dates *performance* to the late 15th century and gives `perform + -ance`. A linguistics text uses the pair *perform/performance* to distinguish derivation from inflection: *performance* is a new lexeme, not a grammatically conditioned form of the verb *perform*.  
   Sources: [Etymonline: performance](https://www.etymonline.com/word/performance), [An Introduction to English Morphology](https://coehuman.uodiyala.edu.iq/uploads/Coehuman%20library%20pdf/English%20library%D9%83%D8%AA%D8%A8%20%D8%A7%D9%84%D8%A7%D9%86%D9%83%D9%84%D9%8A%D8%B2%D9%8A/linguistics/An_Introduction_to_English_Morphology.pdf#page=53).

3. **Performer:** Etymonline identifies *performer* as an agent noun from the verb *perform*.  
   Source: [Etymonline: performer](https://www.etymonline.com/word/performer).

4. **Performable and performability:** Oxford-derived dictionary material lists *performable* and *performability* among the derivatives of *perform*. The immediate chain should preserve the adjective intermediary for *performability*.  
   Source: [NETBible/Oxford dictionary extract: perform](https://classic.net.bible.org/lexicon.php/xml/dictionary.php?word=perform).

5. **Performative:** Etymonline dates the word to 1955, identifies it as an adjective and noun, and records its coinage by J. L. Austin from *perform + -ive*, perhaps on the model of *informative*.  
   Source: [Etymonline: performative](https://www.etymonline.com/word/performative).

6. **Outperform / underperform:** Etymonline explicitly gives *outperform* as *out- + perform* and lists *underperform* as a related verb.  
   Source: [Etymonline: perform](https://www.etymonline.com/word/perform).

## Exact Boku active-dataset reconciliation

Exact spelling lookup in the research-branch `vocabulary.json` and POS lookup in `word-metadata.json`:

| Lemma | Curated membership | Active vocabulary | Boku POS |
|---|---:|---|---|
| perform | Yes | Present | verb |
| performance | Yes | Present | noun |
| performer | Yes | Absent | None |
| performing | Yes | Absent | None |
| performable | No | Absent | None |
| performability | No | Absent | None |
| performative | No | Absent | None |
| outperform | No | Absent | None |
| underperform | No | Absent | None |

Only *perform* and *performance* among the four curated forms are active. The agent noun *performer* is absent despite a present verb base. *Performing* is also absent; if later included, it requires a form/sense policy because the spelling functions as an inflectional verb form and can also be a noun. The other five are research candidates only.

## Graph and WordCard safeguards

- Keep the historical borrowing of `perform#verb` separate from its later English derivational descendants.
- Keep `perform#verb → performance#noun` as derivation, not inflection.
- Keep `perform#verb → performer#noun` as an agent-noun relation.
- Do not put *performing* in the same relation class as *performance*: the former is primarily a participial/gerund form; the latter is a derived noun lexeme.
- Keep `perform#verb → performable#adj → performability#noun` with the intermediate base.
- Keep *performative* POS/senses distinct and preserve its coined technical history.
- Keep `outperform` and `underperform` as separate prefixed verb branches.
- All inclusion and graph decisions remain pending; no candidate was added to the active dictionary or curated group.
