# See-family lexical and POS audit (2026-12-12)

## Scope and reconciliation

This research-only audit checks 98 unique spellings and expressions related to **see**, its irregular paradigm, prefixed verbs, the related noun **sight**, and spelling-based false positives. Candidates were lowercased and matched exactly against the research-branch `vocabulary.json` and `word-metadata.json`.

Snapshot:
- `vocabulary.json`: `24748b12af356bd3e65ab2fd35c411a7eadcfecb`
- `word-metadata.json`: `1ece540d0e49e6449339f90f694cc4792bdd6038`

Results:
- 98 unique candidates checked.
- 10 active entries: `see`, `saw`, `seeing`, `foreseeable`, `overlooked`, `sight`, `sights`, `insight`, `foresight`, `seem`.
- All 10 active entries have POS metadata.
- 86 candidates are absent from active vocabulary and metadata.
- 2 metadata-only entries: `foresee` (verb) and `overlook` (noun, verb).

Active `overlook/overlooked` belong to the LOOK branch, not the SEE branch. `seem` is unrelated despite spelling similarity. The noun `saw` requires sense disambiguation.

## Candidate inventory

```text
see, sees, saw, seen, seeing, seer, seers, seeable, unsee, unseen,
seeingness, foresee, foresees, foresaw, foreseen, foreseeing,
foreseeable, foreseeably, foreseeability, foreseer,
oversee, oversees, oversaw, overseen, overseeing, overseer,
overseers, oversight, overlook, overlooked, overlooking, overlooker,
undersee, undersees, undersaw, underseen, underseeing,
resight, resee, resees, resaw, reseen, reseeing, missee, missaw,
missen, misseeing, sight, sights, sighted, sighting, sightings,
sightless, sightlessness, slightly, sightful, sightfulness,
sightsee, sightseeing, sightseer, sightseers, sightseeable,
insight, insights, insightful, insightfully, insightfulness,
foresight, hindsight, seesaw, seesaws, seesawed, seesawing,
seesaw-like, seeing-eye, seeing-eye dog, see-through, seethrough,
seem, seems, seemed, seeming, seemingly, seemness, seemly,
seemliness, seemless, seemlessly, seam, seamless, seamlessly,
seamlessness, seamer, seaming, seamed, seams, seamstress, seamster
```

## Morphological and historical findings

### 1. See and its irregular paradigm

- **see** descends from Old English `sēon`, through Middle English `sēn`, from Proto-Germanic `*sehwanan`. Its inherited strong-verb paradigm includes **saw** (past) and **seen** (past participle); **seeing** is the present participle/gerund.
- **sees** is the third-person singular present inflection. **seer** is an agent noun formed from see + `-er`; **seeable** is a plausible `-able` derivative but requires a lexical entry/sense check. **unsee** is a modern back-formation/prefixal verb (“reverse or erase the act of seeing”) and should be treated as a separate lexeme with its own inflections if included. **unseen** is principally the participial adjective of see/unsee, depending on sense.
- The past form **saw** is an inflection of see, but the same spelling also names a cutting tool and a proverb. A family graph must preserve these senses rather than connecting every `saw` entry.

### 2. Foresee branch

- **foresee** is an inherited Old English compound, `fore-` + `sēon`, literally “see beforehand.” It is not a recent productive formation.
- **foresaw**, **foreseen**, and **foreseeing** are inflections of foresee.
- **foreseeable** is a derivative of foresee + `-able`; **foreseeably** derives from foreseeable + `-ly`; **foreseeability** derives from foreseeable + `-ity`. Preserve this layered derivational chain instead of connecting all forms directly to see.
- **foreseer** is structurally plausible but should remain unapproved without dictionary evidence and a defined sense.

### 3. Oversee, oversight, and overlook

- **oversee** is an Old English compound `ofer-` + `sēon`, originally “look down upon, keep watch over, survey.” Its forms include **oversaw**, **overseen**, and **overseeing**.
- **overseer** is the agent noun from oversee + `-er`.
- **oversight** is formed from `over-` + **sight** and historically means supervision; a later sense “omission/inadvertent failure to notice” developed. It is therefore related to the sight branch, but not simply an inflection or derivative of oversee.
- **overlook** is a separate `over- + look` lexeme. **overlooked**, **overlooking**, and **overlooker** belong to LOOK, not SEE. Its presence in this candidate list is an intentional cross-family control.

### 4. Sight derivational branch

- **sight** is historically related to Old English `sēon`, formed with an old noun suffix (historically `-th`, later `-t`). It is a lexical relative of see, but should be represented as a derivational/historical noun branch, not an inflection.
- **sights** is the plural noun and also a verb form; **sighted**, **sighting**, and **sightings** require POS-aware inflection/derivation decisions.
- **sightless** and **sightlessness** form a clear adjective/noun sequence. **sightly**, **sightful**, and **sightfulness** are possible or rare formations and should be checked for actual lexical status before approval.
- **sightsee** is a compound verb built from sight + see; **sightseeing** is its participle/gerund and lexicalized activity noun; **sightseer** is the agent noun. These belong in a compound/derivational branch, not as direct derivatives of the verb see.
- **insight** and **foresight** are compounds formed with `in-`/ `fore-` + sight. **insightful** and its adverb/noun derivatives belong downstream from insight. **hindsight** is another sight compound. **oversight** also belongs to this compound family.
- **seesaw** is a compound whose first element is historically associated with see; its modern meaning and form are lexicalized. Do not treat it as an inflection of see.

### 5. False positives and separate roots

- **seem**, **seems**, **seemed**, **seeming**, **seemingly**, **seemly**, and **seemliness** belong to a separate word history, not the see family. Their similarity is orthographic.
- **seam**, **seams**, **seamed**, **seaming**, **seamless**, **seamlessly**, **seamlessness**, **seamer**, **seamstress**, and **seamster** belong to the SEAM family and are unrelated to see.
- **see-through**, **seeing-eye**, and **seeing-eye dog** are compounds or lexicalized phrases. They should be handled as compounds/phrases rather than plain derivational descendants.
- **resight**, **resee**, **missee**, and their proposed inflections are not established standard family members by this audit. Do not generate them automatically from productive-looking prefixes.

## Recommended relationship policy

1. Store `see/saw/seen/seeing/sees` as one POS- and sense-aware inflectional paradigm.
2. Keep `foresee` and `oversee` as inherited prefixed lexemes with separate paradigms.
3. Preserve the layered chain `foresee → foreseeable → foreseeably/foreseeability`.
4. Represent `sight` as a historically related derived noun, with its own compound/derivational branch.
5. Keep `insight`, `foresight`, `hindsight`, `oversight`, `sightseeing`, and `seesaw` as lexicalized compounds or downstream formations, not direct see inflections.
6. Keep `overlook` in LOOK and `seem/seam` in separate families.
7. Resolve the multiple senses of `saw` before assigning family membership.
8. Keep speculative and rare formations in review until lexical evidence and POS are verified.

## Sources consulted

- Etymonline, “see”: https://www.etymonline.com/word/see
- Etymonline, “foresee”: https://www.etymonline.com/word/foresee
- Etymonline, “oversee”: https://www.etymonline.com/word/oversee
- Etymonline, “oversight”: https://www.etymonline.com/word/oversight
- Etymonline, “foresight”: https://www.etymonline.com/word/foresight
- *Origins: An Etymological Dictionary of Modern English*, entry “see”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Change boundary

Documentation only. No changes to `vocabulary.json`, `word-metadata.json`, family memberships, graph edges, human decisions, approvals, production application files, or `main`.
