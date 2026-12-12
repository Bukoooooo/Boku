# Work-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Work-family forms reconciled against exact active Boku vocabulary/POS metadata, with immediate-base distinctions from the existing source-led case study.  
**Status:** Research-only. No words, POS metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot: `vocabulary.json` (10,865 entries) and `word-metadata.json` (11,423 records), fetched from this branch. Twenty-six unique spellings were checked.

| Spelling | Active vocabulary | POS metadata | POS |
|---|---:|---:|---|
| work | yes | yes | noun, verb |
| worker | yes | yes | noun |
| workable | no | no | — |
| workability | no | no | — |
| workman | no | no | — |
| workwoman | no | no | — |
| workless | no | no | — |
| worklessness | no | no | — |
| workplace | yes | yes | noun |
| workaholic | no | no | — |
| workload | no | no | — |
| workforce | no | no | — |
| overwork | no | no | — |
| underwork | no | no | — |
| workout | no | no | — |
| working | yes | yes | adjective, noun, verb |
| worked | no | no | — |
| workmanship | no | no | — |
| workmanlike | no | no | — |
| workday | no | no | — |
| workweek | no | no | — |
| workstation | no | no | — |
| workaround | no | no | — |
| workshop | yes | yes | noun |
| workbook | no | no | — |
| workhorse | no | no | — |

Five forms are active and all five have POS metadata. Twenty-one are absent from both active vocabulary and metadata. Absence is not an import recommendation.

## Source-led lexical and morphological findings

1. **work:** The noun and verb are inherited from Old English/Germanic but should remain separate POS nodes. The verb is the base for agent and adjective formations; the noun is the base for several compounds and blends. [Etymonline](https://www.etymonline.com/word/work).
2. **worker:** Agent noun from *work#verb*. Active in Boku as a noun. [Etymonline](https://www.etymonline.com/word/worker).
3. **workable:** Formed from *work#verb + -able*. Keep it distinct from the noun-based compound family. [Etymonline](https://www.etymonline.com/word/workable).
4. **workability:** Wiktionary gives *work + -ability* (noun), not necessarily *workable + -ity*. Preserve that direct analysis; do not impose an assumed intermediate adjective. [Wiktionary](https://en.wiktionary.org/wiki/workability).
5. **workableness / workably:** The sources give *workable + -ness* and *workable + -ly* respectively. These demonstrate that *workable* has its own adjective-based derivative branch, distinct from *workability*. [Wiktionary: workableness](https://en.wiktionary.org/wiki/workableness) · [Wiktionary: workably](https://en.wiktionary.org/wiki/workably).
6. **unworkable / unworkability:** *Unworkable* is *un- + workable*. *Unworkability* is explicitly *un- + workability*, not necessarily *unworkable + -ity*. Keep the noun's immediate base as *workability* where the source analysis is followed. [Etymonline](https://www.etymonline.com/word/unworkable) · [Wiktionary](https://en.wiktionary.org/wiki/unworkability).
7. **overwork:** A prefixal verb *over- + work#verb*; the noun use is later and should be a separate POS/conversion node. [Etymonline](https://www.etymonline.com/word/overwork).
8. **underwork:** Wiktionary analyzes it as *under- + work*, with verb and noun uses. Do not merge the noun and verb senses or presume one POS base for both. [Wiktionary](https://en.wiktionary.org/wiki/underwork).
9. **workaholic:** A blend/analogical coinage based on *work* and *alcoholic*, not an ordinary suffixal derivative. [Etymonline](https://www.etymonline.com/word/workaholic).
10. **workman / workwoman:** These are compounds/agent-person formations from *work + man/woman*, not ordinary suffixation. The case-study sources trace *workman* to Old English; Wiktionary explicitly gives the compound structure for *workwoman*. [Etymonline](https://www.etymonline.com/word/workman) · [Wiktionary](https://en.wiktionary.org/wiki/workwoman).
11. **workless / worklessness:** *Workless* is *work + -less* (adjective); *worklessness* is *workless + -ness* (noun). Keep the layered immediate base. [Wiktionary: workless](https://en.wiktionary.org/wiki/workless) · [Wiktionary: worklessness](https://en.wiktionary.org/wiki/worklessness).
12. **workplace / workshop:** Both are active Boku nouns, but their compound structures and senses should not be flattened into the derivational *worker/workable* branch.
13. **working:** Active Boku metadata lists adjective, noun, and verb. Preserve inflectional participle, lexicalized adjective, and verbal-noun senses separately. *Worked* was absent from the active dataset and metadata in this snapshot; its inflectional status does not itself warrant a separate lemma import.

## Candidate relation map and status

| Target | Proposed immediate base | Relation type | Status |
|---|---|---|---|
| worker | work#verb | agent noun | Strong |
| workable | work#verb | suffixation (-able) | Strong |
| workability | work#verb | suffixation (-ability) | Source-supported; preserve direct base |
| workableness | workable#adjective | suffixation (-ness) | Source-supported |
| workably | workable#adjective | suffixation (-ly) | Source-supported |
| unworkable | workable#adjective | prefixation (un-) | Strong |
| unworkability | workability#noun | prefixation (un-) | Source-supported |
| overwork#verb | work#verb | prefixation (over-) | Strong |
| overwork#noun | overwork#verb | conversion | Later noun use |
| underwork#verb / noun | work#verb / work#noun | prefixation (under-) | POS/sense split |
| workaholic | work#noun + alcoholic | blend / analogical coinage | Not ordinary affixation |
| workman / workwoman | work + man / woman | compound | Not suffixation |
| workless | work#noun | suffixation (-less) | Source-supported |
| worklessness | workless#adjective | suffixation (-ness) | Source-supported |
| working / worked | work#verb | inflection / participle / lexicalized POS | Sense-aware typing |

## Review outcomes

- Keep noun and verb nodes for *work* separate.
- Preserve the different source analyses for *workability* and *unworkability*; neither should be flattened into an assumed *workable + -ity* chain.
- Distinguish ordinary derivation, compounds, blends, prefixal forms, and inflections.
- Active *working* needs POS/sense-aware treatment; it is not one simple derivative.
- No graph edge or family membership is approved for production. All 31 primary evidence-ledger human decisions remain pending.

## Sources

- [Etymonline: work](https://www.etymonline.com/word/work)
- [Etymonline: worker](https://www.etymonline.com/word/worker)
- [Etymonline: workable](https://www.etymonline.com/word/workable)
- [Etymonline: unworkable](https://www.etymonline.com/word/unworkable)
- [Etymonline: overwork](https://www.etymonline.com/word/overwork)
- [Etymonline: workaholic](https://www.etymonline.com/word/workaholic)
- [Etymonline: workman](https://www.etymonline.com/word/workman)
- [Wiktionary: workability](https://en.wiktionary.org/wiki/workability)
- [Wiktionary: workableness](https://en.wiktionary.org/wiki/workableness)
- [Wiktionary: workably](https://en.wiktionary.org/wiki/workably)
- [Wiktionary: unworkability](https://en.wiktionary.org/wiki/unworkability)
- [Wiktionary: underwork](https://en.wiktionary.org/wiki/underwork)
- [Wiktionary: workwoman](https://en.wiktionary.org/wiki/workwoman)
- [Wiktionary: workless](https://en.wiktionary.org/wiki/workless)
- [Wiktionary: worklessness](https://en.wiktionary.org/wiki/worklessness)


## Expanded exact-inventory addendum (2026-12-12)

A broader 80-form inventory was reconciled against the same branch snapshot (vocabulary.json blob 24748b12af356bd3e65ab2fd35c411a7eadcfecb; word-metadata.json blob 1ece540d0e49e6449339f90f694cc4792bdd6038). This extends, rather than replaces, the original 26-form source-led case study above.

- 80 unique candidates checked.
- 11 active vocabulary entries, all with POS metadata: work (noun, verb), worker (noun), workplace (noun), working (adjective, noun, verb), workshop (noun), works (noun), network (noun, verb), framework (noun), homework (noun), fieldwork (noun), and paperwork (noun).
- 69 candidates absent from both active vocabulary and metadata.
- No metadata-only candidates.

The expanded inventory confirms that several compound nouns are already active (homework, fieldwork, paperwork, framework, network) and must be represented as compound/lexicalized formations, not flattened into a suffixal derivation chain. Works is a noun entry and must not be mistaken for the regular third-person singular verb without POS/sense distinction. The original report's five active matches were accurate for its original 26-form sample; this addendum reports the larger inventory and includes the additional active forms found there.

No vocabulary, metadata, memberships, graph edges, approvals, production data, or main changes.
