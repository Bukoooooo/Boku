# Ten-affix sample structural audit

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`  
Workflow: [#1068](https://github.com/Bukoooooo/Boku/actions/runs/48722755961)  
Artifact ID: `16492081852`  
Artifact SHA-256: `515435861234eccd778182a68c456d028e1a1ff05d90d900f6da594ef906f2e9`  
Sample seed: `boku-affix-pilot-2026-12-11-v1`

## Scope

This audit reads `build/word-family-affix-review-sample.json` from the downloaded workflow artifact. The sample covers the ten pilot affixes in the Boku-anchored exported graph only. It is not a full MorphyNet-source sample and is not an approval set.

The sample has 21,860 candidate target lemmas, 132 selected targets, and 199 retained incoming edges. Of those edges, 190 are in the ten-affix pilot and 9 are other-affix context edges. All incoming edges for each selected target are retained across POS-specific nodes.

## Target-level flags

Flags overlap and are retained even when one primary stratum is assigned.

| Secondary flag | Selected targets |
|---|---:|
| Multiple pilot parents | 56 |
| Competing affix segmentations | 40 |
| POS or morphology conflict | 35 |
| Source or endpoint anomaly | 20 |
| Inflection-boundary flag | 2 |

Only two sampled target spellings have multiple target POS nodes:
- `redoubt`: noun and unknown POS; source/endpoint anomaly and POS/morphology conflict.
- `reheat`: noun and verb; POS/morphology conflict.

This supports keeping spelling identity, POS-specific lexical nodes, and relationship paths distinct. A WordCard may resolve one spelling to a POS-specific entry or present a POS choice, but must not silently merge the analyses.

## Pilot edge review reasons

The 190 pilot edges have overlapping review reasons:

| Review reason | Edge records |
|---|---:|
| Endpoint lacks external lexical support | 96 |
| Endpoint POS evidence needs review | 41 |
| Prefix relation base not found in target | 7 |
| Edge POS not supported by WordNet | 1 |

These are flags, not mutually exclusive partitions. The 75 pilot edges labelled `lexically_supported_candidate` remain unapproved.

## Target-centred examples retained by the sampler

- `breathable`: two `-able` parents, `breath` and `breathe`. This is a useful immediate-base test: historical or semantic relatedness does not make both parents equivalent.
- `earless`: two `-less` parents, `ear` and `earl`, plus an `-ess` path from `earl`. Preserve the competing paths for review rather than selecting by spelling resemblance.
- `reproduction`: `re-` path from `production` and nominalization paths from `reproduce` labelled `-ion` and `-tion`. The target should be deduplicated in display while preserving distinct source analyses.
- `disagreeable`: `dis-` path from `agreeable` and `-able` path from `disagree`. Historical formation and modern synchronic analysis need separate evidence.
- `disjointed`: adjective target with `-ed` paths from `disjoin` and `disjoint`, plus a `dis-` path from `jointed`. Treat the participial-adjective boundary as a real review question.
- `reheat`: both noun and verb target nodes from `heat` under `re-`. Keep the POS analyses separate until lexical evidence supports them.
- `redoubt`: noun and unknown-POS target nodes under the same spelling, both flagged. Do not let the unknown node inherit noun status without evidence.

These examples are triage cases, not decisions. Source-row provenance and all incoming paths remain attached in the JSON sample.

## WordCard implications

1. A target spelling must be displayed once per appropriate lexical/POS entry, not once per incoming edge.
2. The family panel must preserve every accepted parent path and hide pending or rejected paths from learner-facing output.
3. A shared target does not make its parents siblings, and multiple parents do not automatically merge their families.
4. POS collisions and unknown POS must remain explicit review states.
5. Suffix allomorph labels and historical formations should not be collapsed into a single inferred edge.
6. A candidate index can support search and reviewer navigation, but it is not safe to power the learner-facing family panel until the corresponding edges and memberships have been explicitly approved.

## Validation and status

Workflow #1068 completed successfully. The archive digest was independently recomputed and matched GitHub's published artifact digest. The sample JSON and Markdown were inspected directly from the archive.

No human decisions, accepted edges, family memberships, learner-facing approvals, or production approvals were created. The explicitly approved learner-facing graph in this artifact contains zero families and zero accepted edges. `main`, the website-development branch, and the live site remain untouched.
