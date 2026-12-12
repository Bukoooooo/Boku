# Connect / produce lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry and immediate-base checks for *connectable*, *reconnection*, and *reproducible*.  
**Boku snapshot:** The named-family lexical coverage audit records all three target spellings as absent from active `vocabulary.json` and `word-metadata.json`; *reproduce#verb* is present.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation | Treatment |
|---|---|---|---|
| connectable | adjective | `connect + -able` | Immediate base is *connect#verb*. Do not confuse with the alternative spelling *connectible*, which has its own `connect + -ible` analysis. |
| reconnection | noun | `re- + connection` | Immediate base is *connection#noun*, not *reconnect#verb*. The verb *reconnect* is separately formed as `re- + connect`. |
| reproducible | adjective; also noun | `reproduce + -ible` | Immediate base is *reproduce#verb*. The noun use “something that can be reproduced” should be kept separate from the adjective. |

## POS and source notes

1. **Connectable:** Wiktionary explicitly gives *connect + -able* and defines the adjective as “that can be connected.” It separately records *connectible* as *connect + -ible*, a spelling variant/near-equivalent with a distinct suffix form.  
   Sources: [connectable](https://en.wiktionary.org/wiki/connectable), [connectible](https://en.wiktionary.org/wiki/connectible).

2. **Reconnection:** Wiktionary's entry gives *re- + connection*. Etymonline's *reconnect* entry independently documents the verb as *re- + connect* and lists *reconnection* among its related forms. Keep the noun's direct compositional base *connection* distinct from the parallel verb pathway.  
   Sources: [reconnection](https://en.wiktionary.org/wiki/reconnection), [reconnect (Etymonline)](https://www.etymonline.com/word/reconnect), [connection](https://en.wiktionary.org/wiki/connection).

3. **Reproducible:** Wiktionary explicitly gives *reproduce + -ible* and records both adjective and noun uses. Etymonline gives *reproduceable* as an alternative *reproduce + -able* form and traces *reproduce* to *re- + produce*. Do not normalize the suffix spellings *-ible* and *-able* into one form.  
   Sources: [reproducible](https://en.wiktionary.org/wiki/reproducible), [reproduceable (Etymonline)](https://www.etymonline.com/word/reproduceable), [reproducibility](https://en.wiktionary.org/wiki/reproducibility).

## Boku dataset reconciliation

The machine-readable coverage snapshot `data/research/word_family_lexical_coverage_audit.json` reports:

| Lemma | Active vocabulary | POS metadata | Review state |
|---|---|---|---|
| connectable | Absent | None | Pending |
| reconnection | Absent | None | Pending |
| reproducible | Absent | None | Pending |
| reproduce | Present | verb | Pending |

These forms are source-attested but are not active Boku dictionary entries. The presence of *reproduce* does not automatically approve importing *reproducible*. Similarly, *connectable* and *reconnection* require separate inclusion decisions and should not be treated as existing WordCard targets.

## Decision boundary

- Preserve *connectable → connect#verb*.
- Preserve *reconnection → connection#noun* and the separate *reconnect → connect#verb* verb pathway.
- Preserve *reproducible → reproduce#verb* and its noun/adjective POS distinction.
- Keep *connectible* and *reproduceable* as separately spelled forms rather than silently normalizing their suffixes.
- No human decisions or production edges are approved by this note.
