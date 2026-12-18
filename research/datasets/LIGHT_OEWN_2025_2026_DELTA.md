# Light: OEWN 2025-to-2026 Release Delta

**Status:** Complete.  
**Workflow:** https://github.com/Bukoooooo/Boku/actions/runs/50306611489  
**Artifact:** `boku-light-oewn-release-delta`

## Result

The exact `light` lemma entry is unchanged between the pinned Open English WordNet 2025 Edition and the official 2026 Edition.

| Measure | OEWN 2025 | OEWN 2026 |
|---|---:|---:|
| Noun senses | 14 | 14 |
| Verb senses | 7 | 7 |
| Adjective/satellite senses | 25 | 25 |
| Adverb senses | 1 | 1 |
| **Total** | **47** | **47** |

The exact comparison found:

- 47 shared sense keys.
- 0 new 2026 sense keys for `light`.
- 0 removed sense keys.
- 0 changed synset links.
- 0 changed POS assignments.
- 0 changed glosses.
- 0 changed examples.
- 0 changed synset member lists.
- 47 unchanged shared sense records.

## Source versions

**OEWN 2025**
- Upstream release: `2025-edition`
- Commit: `dc343f2683279ecbb13fab4e2fd778d7b162d287`
- Private mirror revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`
- Private JSON file count: 73

**OEWN 2026**
- Upstream release: `2026-edition`
- Commit: `31eff7383c1e4e23e795047ee6ffa5299cc21155`
- Official archive SHA-256: `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597`

Both releases use CC BY 4.0 with underlying Princeton WordNet terms. Preserve attribution to the Open English WordNet Community and Princeton WordNet, and use the exact release-specific notice.

## Interpretation for Boku

1. The verified 2025 Light sense inventory remains valid against OEWN 2026. There is no Light-specific reason to replace the pinned 2025 source with 2026.
2. The 15-item PR #219 fixture still needs its own mapping corrections: 9 direct matches, 5 composite/blurred items, and 1 verb meaning not supported by OEWN 2025 or 2026.
3. The 47 source senses are unchanged, but the fixture still represents only 21 of those source senses when its composite groups are expanded. 26 source senses are absent from the fixture.
4. This Light-specific result does not imply the 2025 and 2026 releases are identical overall. The wider release audit has separate schema and relation-graph changes.
5. Do not auto-import all 47 senses. Continue with source comparison, frequency/usage evidence, labels, and human review.

## Status

The 2025 Light sense inventory is a stable baseline for this word. No production data or website code was changed.
