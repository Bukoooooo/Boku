# Employ / employment / employee family case study

**Date:** 2026-12-12  
**Status:** Research-only. No graph edges, seed forms, POS records, human decisions, approvals, or production data were changed.

## Historical evidence and POS

| Form | POS | Source-supported history | Boku treatment |
|---|---|---|---|
| employ | verb | Early 15th century, from Old French *emploiier*, from Latin *implicare*. The sense “hire, engage” is recorded from the 1580s. | Borrowed verb; root lexical item for later English formations. |
| employ | noun | 1660s, from French *emploi*, from *employer*. | French borrowing, not automatically a verb-to-noun conversion in English. |
| employment | noun | Mid-15th century, from Middle English *emploien + -ment*. | Clear English suffixal formation from the verb, with early sense “spending of money”; later occupational senses developed. |
| employer | noun | 1590s, agent noun from *employ*. | Strong English agent-noun candidate employ#verb → employer#noun. |
| employee | noun | 1850, from *employ + -ee*, modeled on French *employé*. | English formation with a French model; distinguish it from the French-borrowed form *employé*. |
| employé | noun | 1834, from French *employé*, noun use of the past participle of *employer*. | Direct borrowing; do not collapse with the later English-formed *employee*. |
| employable | adjective | Listed as a related form under *employ*. | Candidate employ#verb → employable#adjective; verify exact entry and POS/sense. |
| employed | adjective / participle | Past participle of *employ*. | Inflectional participle by default; adjective lexicalization/sense should be recorded separately. |
| unemployed | adjective | Early 15th century, from un- + past participle of *employ*. The “out of work” sense is from the 1660s. | Prefix-plus-participle relation; no English verb *unemploy* is recorded in this source. |
| unemployment | noun | 1887, from un- + employment. | Strong candidate employ/ employment noun structure: un- + employment, not necessarily from a verb *unemploy*. |
| underemployment | noun | 1909, from under + employment. | Clear prefixal/compound relation from employment. |
| misemployment | noun | 1590s, from mis- + employment. | Clear prefixal formation from employment. |

## Candidate relation map

| Target | POS | Proposed immediate base | Evidence status |
|---|---|---|---|
| employment | noun | employ#verb | Explicit English employ + -ment |
| employer | noun | employ#verb | Explicit agent noun |
| employee | noun | employ#verb | English -ee formation modeled on French employé |
| employable | adjective | employ#verb | Candidate; verify exact lexical/POS record |
| unemployed | adjective | employ#verb participle | un- + past participle; typed relation, not a simple derivational suffix |
| unemployment | noun | employment#noun | Explicit un- + employment |
| underemployment | noun | employment#noun | Explicit under + employment |
| misemployment | noun | employment#noun | Explicit mis- + employment |
| employ#noun | noun | French emploi | Borrowing, not automatic conversion |
| employé | noun | French employer participle | Borrowing; distinct from employee |

## Research conclusions

1. *Employment* is explicitly an English formation from *employ + -ment*, and *employer* is an agent noun from the verb.
2. *Employee* is a useful example of a derivational form modeled on a French past-participle noun. Keep it distinct from the borrowed French *employé*, even if normalization makes their strings look similar.
3. *Unemployed* is historically un- plus the past participle of *employ*. The source notes there seems not to have been an English verb *unemploy*. Do not invent one as an intermediate node.
4. *Unemployment* is explicitly un- plus *employment*, while *underemployment* and *misemployment* are also formed from the noun *employment*.
5. *Employ* as a noun is a French borrowing and should not automatically be treated as a conversion from the English verb.
6. Participles, adjectives, nouns, and prefixal formations must remain distinct relation types. No candidate edge is approved for production.

## Sources

Online Etymology Dictionary, accessed 2026-12-12:

- [employ](https://www.etymonline.com/word/employ)
- [employment](https://www.etymonline.com/word/employment)
- [employer](https://www.etymonline.com/word/employer)
- [employee](https://www.etymonline.com/word/employee)
- [employé](https://www.etymonline.com/word/employe)
- [unemployed](https://www.etymonline.com/word/unemployed)
- [unemployment](https://www.etymonline.com/word/unemployment)
- [underemployment](https://www.etymonline.com/word/under-employment)
- [misemployment](https://www.etymonline.com/word/misemployment)


## Additional named-seed forms

| Form | POS | Evidence / immediate base | Treatment |
|---|---|---|---|
| unemployable | adjective | Wiktionary records the adjective in the employ family. | Candidate un- + employable; preserve the adjective base. |
| employability | noun | Wiktionary records the noun from employable + -ity. | Candidate employable#adjective → employability#noun. |
| reemployment | noun | Wiktionary records the noun as re- + employment. | Prefixal noun based on employment, not directly on employ. |

Sources: [employability](https://en.wiktionary.org/wiki/employability), [reemployment](https://en.wiktionary.org/wiki/reemployment), [unemployable](https://en.wiktionary.org/wiki/unemployable).


## 2026-12-12 lexical/POS follow-up

- Wiktionary gives **employable** as an English adjective formed from *employ + -able*, with a separate noun use for a person fit for employment. The adjective is the relevant base for **employability**, explicitly *employable + -ity*. Keep the noun use POS-distinct; do not attach employability to the noun meaning “an employable person.” [employable](https://en.wiktionary.org/wiki/employable) · [employability](https://en.wiktionary.org/wiki/employability)
- **Reemployment** is explicitly *re- + employment*, confirming a noun-based prefix branch rather than a direct *employ → reemployment* edge. [reemployment](https://en.wiktionary.org/wiki/reemployment)
- The present checks do not independently establish the exact immediate base for **unemployable**; retain the existing candidate status pending a direct entry-level check.
- No graph edge or human decision was approved.
