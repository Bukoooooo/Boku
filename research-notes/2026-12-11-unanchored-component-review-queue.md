# Unanchored MorphyNet component review queue

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`  
Workflow: [#1073](https://github.com/Bukoooooo/Boku/actions/runs/48735031881)  
Artifact ID: `16496693629`  
Artifact SHA-256: `469caf32bc6bd3e04cb83b91aa5fde904c3a60f8e0c50b73b4337ff8e6bfcac7`  
Queue seed: `boku-unanchored-component-review-2026-12-11-v1`

## Scope

This stage extends review coverage beyond the currently Boku-anchored portion of MorphyNet. It partitions the full source graph into source-connected components that contain no current Boku anchor. A component is only a discovery and review unit. It is not presumed to be a valid morphological family, and graph connectivity does not prove that every member belongs together.

The workflow completed successfully. The downloaded artifact digest was independently recomputed and matched GitHub's published SHA-256.

## Coverage

The full-source audit reports:

| Measure | Count |
|---|---:|
| Unique source derivational edges | 223,473 |
| Source connected components | 37,596 |
| Anchored components | 5,841 |
| Anchored words | 131,682 |
| Anchored MorphyNet edges | 129,521 |
| Unanchored components | 31,755 |
| Unanchored words | 124,506 |
| Unanchored MorphyNet edges | 93,952 |
| Unanchored words with lexical support | 28,076 |
| Unanchored components with at least 50% lexical coverage | 9,066 |
| Unanchored components with at least 80% lexical coverage | 886 |
| Unanchored pilot-affix edges | 12,943 |

The unanchored queue preserves all 31,755 source components, all 124,506 words, and all 93,952 edges. The queue and source audit have identical component IDs, word counts, edge counts, and ordered edge-ID lists. Every edge retains source-row provenance. There are no duplicate edge IDs.

## Review triage

The queue uses deterministic ordering with the recorded seed and SHA-256 rank. Priority bands are operational review triage only:

| Band | Rule | Components |
|---|---|---:|
| P1 | At least 80% lexical coverage, 2-25 words, no OEWN POS conflicts | 794 |
| P2 | At least 50% lexical coverage, 2-25 words, no OEWN POS conflicts | 7,475 |
| P3 | At least 50% lexical coverage but larger than 25 words or has OEWN POS conflicts | 797 |
| P4 | Below 50% lexical coverage or insufficient neighborhood | 22,689 |
| **Total** | | **31,755** |

Lexical coverage is based on the available SCOWL and exact-OEWN-POS lexical evidence. That evidence supports review prioritization and lexical existence checks; it does not prove a derivational relationship, its direction, immediate base, sense compatibility, or family membership.

## Important quality caveats

The P1/P2 labels must not be interpreted as high-confidence family labels. The queue deliberately includes source-connected cases that may turn out to be inflectional, orthographic, semantically remote, or otherwise unsuitable for a learner-facing family. Examples in the preview include `was / wasn't`, `shenanigan / shenanigans`, and other forms that need relationship-level review despite lexical support.

Large components can also contain useful lexical clusters mixed with questionable links. They should be split only through evidence-backed membership decisions, not by treating every connected node as one family. Pilot-affix counts are flags for targeted inspection, not edge approvals.

## WordCard implications

1. Use this queue to discover vocabulary outside current Boku anchors and to identify candidates for future WordCard coverage.
2. Do not display a component as a family merely because its source graph is connected.
3. Keep spelling, POS, sense, direct derivation, and family membership as separate review dimensions.
4. A candidate word may be eligible for a WordCard even when its family links remain pending. Lexical entry approval and relationship approval are separate decisions.
5. Where a component contains several defensible subfamilies, preserve distinct membership groups and avoid turning all connected members into siblings.
6. Retain source rows and provenance through review so accepted learner-facing relationships can be traced back to the original evidence.

## Validation and status

Workflow #1073 completed successfully, including tests, Python syntax validation, all generation/audit stages, the new unanchored review-queue build, and artifact upload. The archive SHA-256 matched the GitHub digest.

All 31,755 queue entries are marked `pending`; learner-facing and production approval flags are false. No human decisions or approvals were added. The explicitly approved learner-facing graph remains separate from this candidate queue. `main`, the website-development branch, and the live site remain untouched.
