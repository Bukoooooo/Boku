# Linguabase group-resource normalization audit

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Workflow run: [49060001914](https://github.com/Bukoooooo/Boku/actions/runs/49060001914)  
Pinned source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Artifact: `boku-linguabase-group-resource-preview`

## Result

The Boku-target grouping-resource normalizer completed successfully. It processed four source tables and emitted aggregate resource counts for the 10,993-word target set.

| Source table | Source rows |
|---|---:|
| categories | 72,802 |
| category antonyms | 197,447 |
| opposite pairs | 162,942 |
| topics | 373,382 |

| Normalized resource type | Resource count |
|---|---:|
| Category-antonym group resources | 144,192 |
| Core category groups | 34,535 |
| Full category groups | 52,453 |
| Loose category groups | 38,367 |
| Total category group resources | 125,355 |
| Opposite-topic pair resources | 146,672 |
| Topic group resources | 49,266 |

## Validation and safety status

- Schema failures: **0**
- Review-queue items: **0** under the structural checks implemented by this normalizer.
- Automatic approval: **false for every resource**.
- Audience review status: **pending**.
- Raw group payloads exported: **no**.
- Local group-resource JSONL retained: **no**.

A zero-item structural review queue does not mean the resources are linguistically or legally approved. The workflow validates the normalized resource shape and target scoping. It does not establish that a group is suitable for learner display, that its membership is correct, or that the source content can be redistributed.

## Interpretation boundary

These are grouping resources, not lexical assertions. They must not be converted into derivation, inflection, antonym, or word-family edges merely because their source labels or membership patterns look related. All normalized resources remain review-only and audience-review pending.

The aggregate artifact was downloaded and inspected. It contains only counts, schema status, source revision and the empty locator-only review queue. It contains no raw group payloads or lexical forms.

## Completion note

This closes the automated structural normalization preview for the Linguabase grouping-resource tables. It does **not** close human content review, licence review, product-scope decisions, or approval for production use.
