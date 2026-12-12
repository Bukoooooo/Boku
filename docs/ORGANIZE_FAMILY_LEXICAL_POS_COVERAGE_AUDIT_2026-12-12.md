# Organize-family lexical coverage, POS, and historical-path audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Ten named expected forms in the organize family; exact Boku coverage/POS reconciliation; distinction between borrowing, derivation, inflection, and competing historical pathways.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## 1. Exact Boku coverage

The current lexical coverage snapshot contains 10 expected lemmas for this seed family:

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| organize | verb | yes | yes |
| organization | noun | yes | yes |
| organizational | adjective | yes | yes |
| organizationally | — | no | no |
| organizer | — | no | no |
| organized | adjective, verb | yes | yes |
| reorganize | — | no | no |
| reorganization | noun | yes | yes |
| disorganized | — | no | no |
| disorganization | — | no | no |

**Coverage: 5/10 active, 5/10 missing.** All ten remain pending in the research snapshot. The five missing forms are not imported or approved by this audit.

## 2. Historical base: organize

**Organize** is a verb, but its history is not a native English root-plus-suffix formation. Oxford dates it to late Middle English and traces it through Medieval Latin *organizare* to Latin *organum* (“instrument/tool”), ultimately Greek *organon*. Etymonline similarly records Old French *organiser* and Medieval Latin *organizare*.

This borrowing history should be retained as lexical etymology, not modeled as an English suffix operation. The modern English verb can still serve as the synchronic anchor for transparent later formations.

## 3. Branches and immediate bases

### organization

**Organization** is a noun. Etymonline traces it to Medieval Latin *organizationem* and French usage. It should remain a historically borrowed noun branch, even though modern speakers transparently associate it with organize. Do not assert that its only origin is a productive English **organize + -ation** operation.

The noun has at least two major senses: an organized group/institution and the act/state/process of organizing. Keep sense distinctions where Boku's entry model supports them.

### organizer

**Organizer** is a noun for a person or thing that organizes. Oxford confirms noun POS and places it in the organize word family. The immediate synchronic relation is **organize (verb) + -er**, an agent/instrument noun formation. Preserve the British spelling variant **organiser** as an orthographic variant if the project supports spelling variants; do not treat it as a separate derivational family.

### organized

Boku currently tags **organized** as adjective and verb. Oxford confirms an adjective use as well as the verb's past and past-participle forms. These must be represented separately:

- **organized#verb-form** is the regular past tense / past participle of organize, therefore inflectional.
- **organized#adjective** is lexicalized and has descriptive senses such as structured, planned, or involving coordinated groups.

Do not count the verb inflection as an additional derivational lexeme. The adjective may be linked to the participial form through a participial/adjectival relation, not a generic derivational suffix edge.

### organizational

**Organizational** is an adjective associated with organization and organize. Its immediate-base interpretation should remain **organization + -al**, rather than being forced into a direct **organize + -al** edge. Oxford confirms adjective POS and the family relation.

### organizationally

**Organizationally** is an adverb. Wiktionary explicitly analyzes it as **organizational + -ly**; Oxford confirms the adverb POS and family membership. The immediate base is the adjective, not the verb organize.

### reorganize

**Reorganize** is a verb formed with **re- + organize** (“organize again or differently”). Oxford confirms verb POS, transitive/intransitive use, and British spelling **reorganise**. Keep its inflectional forms separate from derivational family members.

### reorganization

**Reorganization** is a noun. Its origin has competing pathways: Etymonline records entry through French *réorganisation* or as a native English noun of action from **reorganize**. Wiktionary analyzes it as **re- + organization**. Preserve the noun-based branch and the French-borrowing possibility; do not force **reorganize + -ation** as the only immediate-base analysis.

### disorganized

**Disorganized** is absent from the active Boku vocabulary snapshot. Oxford confirms adjective POS and contrasts it with organized. Its adjective use is naturally analyzed as **dis- + organized**, with organized functioning as a participial/adjectival base. Do not treat the verb's inflected past form as the same lexical sense without POS qualification.

### disorganization

**Disorganization** is absent from the active Boku vocabulary snapshot. Oxford confirms noun POS and British spelling **disorganisation**. Etymonline records the noun as associated with French *désorganisation* and the disorganize branch. Preserve the French historical pathway and do not assume a single English-only **disorganize + -ation** derivation.

## 4. Candidate relation map (not approved)

| Target | POS | Immediate base / history | Review treatment |
|---|---|---|---|
| organization | noun | Medieval Latin / French borrowing history | Historical relation to organize; no automatic English suffix edge |
| organizer | noun | organize#verb + -er | Strong synchronic agent-noun candidate |
| organized | adjective | lexicalized participial adjective | Separate from verb inflection |
| organizational | adjective | organization#noun + -al | Layered adjective formation |
| organizationally | adverb | organizational#adjective + -ly | Strong layered adverb formation |
| reorganize | verb | re- + organize#verb | Prefixal verb |
| reorganization | noun | re- + organization OR French borrowing / noun of action from reorganize | Preserve alternatives |
| disorganized | adjective | dis- + organized#participle/adjective | Prefixal/participial relation; POS-specific |
| disorganization | noun | French borrowing / noun associated with disorganize | Preserve historical borrowing |
 
## 5. Evidence additions

The external evidence ledger now includes Oxford Advanced Learner's Dictionary corroboration for:

- organize (verb POS and Latin/Medieval Latin history)
- organizer (noun POS and word-family placement)
- organizational (adjective POS)
- organizationally (adverb POS)
- disorganization (noun POS and spelling variant)
- reorganize (verb POS and British spelling)
- organized (adjective POS and distinction from disorganized)

Existing Etymonline and Wiktionary evidence remains in the ledger for the competing pathways and immediate-base analyses. All decisions remain pending.

## 6. Sources

- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/organize
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/organizer
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/organizational
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/organizationally
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/disorganization
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/reorganize
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/organized
- Etymonline: https://www.etymonline.com/word/organize
- Etymonline: https://www.etymonline.com/word/organization
- Etymonline: https://www.etymonline.com/word/reorganization
- Wiktionary: https://en.wiktionary.org/wiki/organizationally
- Wiktionary: https://en.wiktionary.org/wiki/reorganization
- Wiktionary: https://en.wiktionary.org/wiki/reorganizational

## Review boundary

This report reconciles lexical coverage and source evidence only. It does not approve family memberships or directed edges, and it does not authorize importing the five absent forms. Keep inflectional organized#verb distinct from organized#adjective; preserve French/Latin borrowing pathways for organization, reorganization, and disorganization; retain layered adjective/adverb bases and all pending decisions.
