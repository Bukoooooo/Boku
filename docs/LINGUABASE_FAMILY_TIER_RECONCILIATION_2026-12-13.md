# Linguabase core/full family-tier reconciliation

Date: 2026-12-13  
Workflow: [49067051738](https://github.com/Bukoooooo/Boku/actions/runs/49067051738) (success)  
Source repository: `Gwizdo/Boku-Datasets`  
Pinned source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Boku target vocabulary: 10,993 normalized target words  
Research branch: `research/dataset-integration-2026-12-12`

## Executive result

The full tier is substantially broader than core and almost entirely contains the same exact directed pairs. The comparison found 1,384,925 exact pairs shared by both tiers, 38 core-only pairs, and 4,599,903 full-only pairs. Thus, core pair containment in full is 99.9973%, but the full tier is not identical to core and must not be treated as a strict superset.

For target-anchored pairs, 159,644 are shared, 3 are core-only and 91,937 are full-only. Core target-pair containment in full is 99.9981%. The core tier remains the preferred initial source for Boku's broad-family candidates because the upstream documentation describes it as additionally cleaned/higher quality, while full introduces substantially more relations and larger family degrees. This is a prioritization recommendation, not a linguistic accuracy finding.

## Tier-level metrics

| Metric | Core | Full |
|---|---:|---:|
| Parquet rows | 357,949 | 1,448,456 |
| Unique anchor forms (hashed) | 353,432 | 1,399,120 |
| Duplicate anchor-row occurrences | 4,517 | 49,336 |
| Target anchors with family rows | 10,750 | 10,976 |
| Target-anchor family degree median | 12 | 15 |
| Target-anchor family degree p90 | 27 | 34 |
| Target-anchor family degree maximum | 274 | 315 |
| Candidate edges after either-endpoint filter | 1,401,681 | 6,127,155 |
| Unique directed pairs | 1,384,963 | 5,984,828 |
| Duplicate pair occurrences | 16,194 | 141,189 |
| Unique related forms (hashed) | 82,304 | 126,622 |
| Target-anchor unique directed pairs | 159,647 | 251,581 |
| Target-anchor duplicate pair occurrences | 9,533 | 45,168 |
| Target-anchor unique related forms (hashed) | 79,878 | 124,424 |
| New candidate forms from target anchors (hashed) | 71,493 | 115,632 |
| Existing Boku target forms reached from target anchors (hashed) | 8,385 | 8,792 |
| External-anchor unique directed pairs linking to targets | 1,225,316 | 5,733,247 |
| Self-relation occurrences | 524 | 1,138 |

The candidate-edge total includes self-relations before those are excluded from the unique non-self pair sets. Duplicate pair occurrences are counted separately from unique directed pairs.

## Count reconciliation

The aggregate totals reconcile independently:

- Core rows: 353,432 unique anchor forms + 4,517 duplicate anchor-row occurrences = 357,949 rows.
- Full rows: 1,399,120 unique anchor forms + 49,336 duplicate anchor-row occurrences = 1,448,456 rows.
- Core candidate edges: 1,384,963 unique non-self directed pairs + 16,194 duplicate pair occurrences + 524 self-relations = 1,401,681 candidate edges.
- Full candidate edges: 5,984,828 unique non-self directed pairs + 141,189 duplicate pair occurrences + 1,138 self-relations = 6,127,155 candidate edges.
- Core target-anchor edges: 159,647 unique pairs + 9,533 duplicate occurrences + 524 self-relations = 169,704.
- Full target-anchor edges: 251,581 unique pairs + 45,168 duplicate occurrences + 1,138 self-relations = 297,887.
- Core target-anchor coverage: 10,750 of 10,993 Boku target words (97.79%).
- Full target-anchor coverage: 10,976 of 10,993 Boku target words (99.85%).

These checks confirm the reported duplicate and self-relation counts account for the difference between raw candidate-edge counts and unique non-self pair counts.

## Exact directed-pair comparison

| Pair scope | Core unique | Full unique | Shared | Core-only | Full-only | Union | Jaccard |
|---|---:|---:|---:|---:|---:|---:|---:|
| All candidate pairs | 1,384,963 | 5,984,828 | 1,384,925 | 38 | 4,599,903 | 5,984,866 | 0.2314 |
| Target-anchor pairs | 159,647 | 251,581 | 159,644 | 3 | 91,937 | 251,584 | 0.6346 |
| External-anchor pairs | 1,225,316 | 5,733,247 | 1,225,281 | 35 | 4,507,966 | 5,733,282 | 0.2137 |

The all-pairs Jaccard value is lower because the full tier contains many additional pairs anchored outside the Boku target vocabulary. The target-anchor comparison is the more directly relevant measure for Boku's initial family candidate scope.

## Interpretation and policy

1. Keep core as the default research source for broad-family candidate generation. It is much smaller and has lower family-degree and duplicate-pair counts.
2. Treat full as an optional expansion/research source, not an automatic replacement or a quality-equivalent tier.
3. Preserve the 38 core-only pairs as an explicit discrepancy queue; do not silently discard them merely because full omits them.
4. The 91,937 additional full-tier target-anchor pairs and 4,507,966 additional external-anchor pairs are expansion candidates only.
5. Both tiers remain untyped broad `family_candidate` resources. Their relationships can mix derivation, inflection and historical relatives; they are not accepted derivation edges.
6. The audit measures source structure and overlap, not linguistic truth, POS/sense equivalence, semantic direction or learner suitability. No relation was approved.

## Reproducibility and privacy

The audit script uses exact normalized directed endpoint-pair hashes in memory. The artifact includes aggregate metrics only; it does not contain lexical forms, raw Parquet rows or pair hashes. It contains two files: `family-tier-audit.json` and `family-tier-audit.md`.

Artifact ID: `16656870251`  
Artifact name: `boku-linguabase-family-tier-audit`  
Artifact SHA-256: `d03eb10bd666732e05d28a2ad85e4527915dcd04cd1f156dbc4d5dc6eb7ba8e8`  
Artifact size: 2,078 bytes  
Retention expiry: 2027-01-12 04:32:47 UTC

The pure comparison helper passed its unit tests before the private full-data audit. No lexical payloads were uploaded or committed. No production import, merge, deployment or `main` write occurred.
