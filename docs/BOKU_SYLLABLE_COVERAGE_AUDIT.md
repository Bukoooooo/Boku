# Boku syllable coverage audit

**Scope:** current vocabulary and WordCard source metadata on the research branch. This is a source-backed research audit, not an automatic data update.

## Findings

The current vocabulary contains **10,865 words**. **9,698** have a syllable count in word-metadata.json; **1,167** do not.

| Missing-count category | Words | Interpretation |
|---|---:|---|
| Unambiguous CMUdict/pysyllables candidates | 983 | Every CMUdict pronunciation variant found has the same syllable count |
| Pronunciation-variant review | 8 | CMUdict variants disagree on syllable count |
| Manual pronunciation review | 176 | Absent from both audited CMUdict 0.7b and pysyllables snapshots |

Adding only the 983 unambiguous candidates would raise metadata coverage from 9,698/10,865 (89.3%) to 10,681/10,865 (98.3%). The 8 variant conflicts and 176 source-absent words remain unresolved.

## Eight pronunciation-variant conflicts

| Word | Pysyllables count | CMUdict syllable-count variants |
|---|---:|---|
| conciliatory | 6 | 5 or 6 |
| dour | 2 | 1 or 2 |
| forte | 2 | 1 or 2 |
| maverick | 3 | 2 or 3 |
| oeuvre | 2 | 1 or 2 |
| quandary | 3 | 2 or 3 |
| retiring | 3 | 3 or 4 |
| segue | 1 | 1 or 2 |

These must not be assigned automatically. The candidate queue preserves the source count and all distinct CMUdict syllable-count variants.

## Existing values checked

Of the 9,698 vocabulary words that already have syllable metadata:
- 9,649 match the audited pysyllables count exactly.
- 45 are absent from pysyllables and are already marked as manually estimated.
- 2 estimated overrides differ from the source: entrepreneurialism (7 vs 8) and separatism (4 vs 5).
- our and ours are one-syllable Boku values while pysyllables uses the two-syllable first pronunciation. CMUdict 0.7b contains valid one-syllable alternatives for both, so these values are retained as pronunciation variants rather than treated as errors.

## Source pins and method

- pysyllables: voberoi/pysyllables commit e1950ac306975f5d197bca7ad5ed9b0c680b0fb2, file blob bc56e6c7bcdf9d642fe0db789b68e67e257fea07.
- CMUdict: Alexir/CMUdict commit 042e84a2afdae37ab91723dd552dc52aa5616a28, file cmudict-0.7b, blob 7efeb18b5bd77083f7b0db67f9133f3fbac453eb.
- The pysyllables generator counts lexical stress markers and uses the first pronunciation. The 8 conflicting words require human choice. The original CMUdict commit used when Boku's existing syllable counts were first imported is not known.

## Guardrails

- The audit script creates a review queue only.
- No syllable values were added, changed, or approved.
- All candidate records remain approved=false and production_change=false.
- The full machine-readable queue is generated as a workflow artifact at build/boku-syllable-coverage-audit.json.
