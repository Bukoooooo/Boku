# Use-family derivational branch: lexical POS and immediate-base follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Follow up the earlier broad use-family audit with source-supported POS and immediate-base distinctions for the adjective/adverb/noun branches and the reuse/disuse/misuse verbs.  
**Status:** Research-only. No vocabulary rows, POS metadata, curated memberships, graph edges, human decisions, approvals, or `main` changes.

## Findings

| Lemma | POS | Immediate base / formation | Treatment |
|---|---|---|---|
| useful | adjective | use#noun + -ful | Keep adjective branch separate from verb-based agent forms. |
| usefully | adverb | useful#adjective + -ly | Cambridge-derived lexical evidence and NETBible list adverb POS and the transparent useful + -ly segmentation. |
| usefulness | noun | useful#adjective + -ness | Cambridge confirms noun POS and definition “quality or state of being useful.” |
| useless | adjective | use#noun + -less | Historical dictionary evidence explicitly segments use + -less; preserve as parallel adjective, not as negative prefix on useful. |
| uselessly | adverb | useless#adjective + -ly | Candidate layered adverb formation; keep immediate base at adjective. |
| uselessness | noun | useless#adjective + -ness | Cambridge identifies it as the antonym of usefulness; noun formation is layered from useless. |
| usable / useable | adjective | historical borrowing plus later English re-formation from use#verb + -able | Preserve spelling variants and the mixed historical/synchronic account; do not force a purely English origin from the earliest attestation. |
| usably / useably | adverb | usable#adjective + -ly | Candidate adjective-based adverb forms; spelling variants require separate lemma policy. |
| usability / useability | noun | usable#adjective + -ity, with historical/orthographic variants | American Heritage lists usability as a noun form of re-use/reusable; source-specific spelling and immediate-base history should remain explicit. |
| unusable | adjective | un- + usable#adjective | Prefixal negative adjective. |
| unusability | noun | un- + usability#noun | Keep the noun branch distinct from a presumed unusable + -ity shortcut. |
| reuse | verb and noun | re- + use#verb / use#noun | Etymonline dates the verb and noun separately; maintain POS-specific nodes. |
| reusable | adjective | re- + usable#adjective | Etymonline explicitly analyzes re- + usable; not simply reuse + -able. |
| reusability | noun | reusable#adjective | American Heritage lists reusability as a noun form; preserve immediate adjective base as a candidate. |
| disuse | noun and verb | historical dis- + use; Old French analogy/borrowing in verb history | Etymonline records distinct noun and verb histories; do not claim a straightforward productive modern English prefix operation without qualification. |
| misuse | noun and verb | mis- + use, with older lexical history | Keep noun and verb senses distinct; the form is not merely a modern spelling variant of use. |

## Important structural distinctions

1. **The -ful/-less adjective pair:** *useful* and *useless* are parallel formations from *use*, not a chain *useful → useless*. The Cambridge Grammar of the English Language notes the established lexical opposition *useful ~ useless*, illustrating why a mechanically generated *unuseful* would be inappropriate as the default.
2. **Adverbs and abstract nouns:** *usefully* and *usefulness* attach to *useful*; *uselessly* and *uselessness* attach to *useless*. Keep these layered adjective-based branches.
3. **Usable and its derivatives:** Etymonline records *usable* from Old French in the late 14th century, but says it was probably re-formed from *use + -able* around the period when it became common. This mixed history should not be flattened. The *usability* branch should remain based on the adjective *usable*.
4. **Re- branch:** *reuse* is a verb and noun with separate attestations. *Reusable* is explicitly *re- + usable*, so the graph should not silently substitute *reuse + -able*. *Reusability* is a noun related to *reusable*.
5. **Disuse:** The noun and verb are old, with the verb's early meanings including “misuse” and “become unaccustomed”; the modern “cease to use” sense is later. This is a historically layered lexical item, not a clean contemporary example of a newly productive prefix.
6. **No automatic imports:** POS confirmation and source attestation do not establish learner priority, sense fit, spelling preference, or inclusion in Boku.

## Exact Boku reconciliation

The earlier `USE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checked the research-branch snapshot and found the following relevant active entries: `use` (noun, verb), `used` (adjective, verb), `user` (noun), `useful` (adjective), and `useless` (adjective). All had POS metadata. The broad candidate inventory included the forms above, but this follow-up does not independently claim new active-dataset presence for any missing form. The earlier audit found no metadata-only candidates in its checked inventory.

## Candidate immediate-base map

- `use#noun → useful#adjective → usefully#adverb`
- `use#noun → useful#adjective → usefulness#noun`
- `use#noun → useless#adjective → uselessly#adverb`
- `use#noun → useless#adjective → uselessness#noun`
- `use#verb → usable#adjective → usably#adverb / usability#noun`
- `usable#adjective → unusable#adjective`
- `usability#noun → unusability#noun`
- `use#verb → reuse#verb → reused/reusing` (inflectional forms, not new derivational lemmas)
- `re- + usable#adjective → reusable#adjective → reusability#noun`
- `use#noun / use#verb → disuse#noun / disuse#verb` (historical pathway; retain source qualification)
- `use#noun / use#verb → misuse#noun / misuse#verb` (POS- and sense-specific)

These are review candidates, not approved edges. The graph must distinguish lexical derivation, prefixal formation, historical borrowing/analogy, conversion, and inflection.

## Sources

- Cambridge Dictionary, [usefulness](https://dictionary.cambridge.org/dictionary/english/usefulness): noun POS, sense, and antonym *uselessness*.
- NETBible Word Study, [usefully](https://classic.net.bible.org/lexicon.php/lexicon.php?word=usefully): adverb POS and segmentation *use=ful=ly*.
- The Century Dictionary, [usefulness / useless](https://upload.wikimedia.org/wikipedia/commons/1/1f/The_Century_dictionary_-_an_encyclopedic_lexicon_of_the_english_language-_prepared_under_the_superintendence_of_William_Dwight_Whitney_%28IA_centurydictipt2300whituoft%29.pdf#page=167): historical noun/adjective evidence and *use + -less* segmentation.
- Etymonline, [usable](https://www.etymonline.com/word/usable): Old French history and likely English re-formation from *use + -able*.
- Wordsmyth, [usable](https://www.wordsmyth.net/?ent_l=usable&rid=45303): adjective POS and listed derivatives *usably* and *usability*.
- Etymonline, [reuse](https://www.etymonline.com/word/reuse): separate verb and noun histories from *re- + use*.
- Etymonline, [reusable](https://www.etymonline.com/word/reusable): explicit *re- + usable* analysis and noun/adjective family.
- American Heritage Dictionary, [re-use](https://www.ahdictionary.com/word/search.html?q=reusable): verb, adjective *reusable*, and noun *reusability*.
- Etymonline, [disuse](https://www.etymonline.com/word/disuse): distinct noun and verb history and the Old French analogy.
- Etymonline, [disused](https://www.etymonline.com/word/disused): participial adjective and historical senses.
- Cambridge Grammar of the English Language, [Chapter 19: Lexical word-formation](https://content.fimsschools.com/academy.fims.org.pk/The%20Cambridge%20Grammar%20of%20the%20English%20Language.pdf#page=1698): established adjective opposition *useful ~ useless* and constraints on negative prefixation.

## Review status

- POS and immediate-base distinctions are source-supported at the lexical-family level.
- Historical uncertainty is retained for *usable* and *disuse*.
- The *reusable* pathway is kept as *re- + usable*, not an assumed *reuse + -able*.
- No word is approved for import; no graph edge, membership, or human decision is changed.
