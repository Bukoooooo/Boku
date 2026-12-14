# MorphyNet family candidate queue — research specification

## Purpose

Create a reproducible, review-only queue of derivational relations that may extend Boku's existing vocabulary or curated word families. This is not an import pipeline and must never modify `vocabulary.json`, `word-families.json`, or the deployed site.

## Source format

The official English MorphyNet derivational file is headerless six-column TSV:

1. source word
2. target word
3. source part of speech
4. target part of speech
5. morpheme
6. affix type (`prefix` or `suffix`)

The source-to-target direction and original POS labels must be preserved exactly. Do not infer POS or silently map the source tags.

## Candidate rule

For each source relation, compare both endpoints against the union of Boku's existing vocabulary and curated family words. If exactly one endpoint is known, the other endpoint becomes a review candidate. Keep the source relation intact and record which endpoint anchored the candidate. Relations with neither endpoint known do not enter this focused expansion queue. Existing pairs are not duplicated.

Multiword candidates remain visible but are explicitly marked for manual review. Malformed rows, self-relations, and unknown affix types are counted and excluded. No stemming, spelling repair, POS conversion, sense inference, or relation transitive closure is performed.

## Required review gates

A candidate may not enter a Boku family automatically. Reviewers must check:

- Is the target a valid English lexical item and suitable for the intended learner audience?
- Is the source-target relation genuinely derivational, rather than inflectional, merely etymological, or a spelling coincidence?
- Are source and target POS labels plausible and preserved?
- Does the affix analysis fit the actual spelling, including orthographic alternations?
- Does the candidate belong to the same useful synchronic word family for Boku's learning goals?
- Is it already present under capitalization, spelling variant, or another family?
- Are sense, register, frequency, and learner suitability acceptable?
- Are CC BY-SA 3.0 attribution and share-alike requirements satisfied for any redistributed adapted records?

## Provenance and non-independence

- MorphyNet's 2021 paper reports that CogNet cognate evidence enriched English derivations by 3%. CogNet v2.0 is pinned as a strong historical candidate, but the exact build-input release and affected row IDs are not proven. CogNet is CC BY-NC-SA 4.0; therefore the full English derivation export remains distribution-gated until the affected rows are isolated or compatible permission is obtained. Local research and human review may continue.
- The public export policy withholds endpoint/pair fingerprints for both MorphyNet and the near-identical UniMorph derivation export; UniMorph derivations must not be treated as a clean independent substitute.
- Cite Batsuren, Bella, and Giunchiglia (2021), SIGMORPHON: https://aclanthology.org/2021.sigmorphon-1.5/
- UniMorph English derivations are nearly identical to MorphyNet in the audited mirror: 222,638 shared directed pairs, one MorphyNet-only pair, and zero UniMorph-only pairs. Never count them as independent corroboration.
- Fixie's segmentation lexicon is derived from MorphyNet. It may help inspect segmentation, but it is not an independent vote.
- MorphoSeg is also Wiktionary-derived and is not an independent confirmation without record-level provenance review.
- Linguabase relatives include broad etymological kin and are discovery-only until relation type and POS are verified.

## Outputs

The script `morphynet_family_queue.py` accepts vocabulary and family sets separately and writes:
- a CSV review queue with original six source fields, candidate endpoint, known anchor, direction, review status, source name, license, URL, citation, and lineage warning;
- a JSON summary with aggregate counts and safety limitations.

The output is research-only. Raw review rows must be published only to the private Hugging Face review branch; the public GitHub Actions artifact is aggregate-only. The current workflow uses `publish_private_morphynet_review_queue.py` for the private packet and uploads only summary JSON files publicly. The script does not touch production files.

The first private publication succeeded:
- Private packet: [MorphyNet family review queue ZIP](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/blob/research-morphynet-family-review-2026-12-14/review-queues/morphynet-family-review-queue-2026-12-14.zip)
- Private commit: [9748cbc036b6ad03add8cb6641d3cc685407a7b5](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/commit/9748cbc036b6ad03add8cb6641d3cc685407a7b5)
- Archive SHA-256: `34c493a492e2b004e0cfb1e21cf4cf9dfa9d6af8363e3e234f317b53cc957d59`
- Contents: 14 review materials, 6,311,294 bytes.
- Latest successful workflow with concurrency protection and 5 privacy/publisher tests: [49263440940](https://github.com/Bukoooooo/Boku/actions/runs/49263440940); [aggregate-only artifact](https://github.com/Bukoooooo/Boku/actions/runs/49263440940/artifacts/16739172874).
- Public aggregate-only artifact: [16739760474](https://github.com/Bukoooooo/Boku/actions/runs/49263026334/artifacts/16739760474)

The private archive is deterministic and the publisher refuses to overwrite a different existing packet at the same path.

**Legacy artifact notice (2026-12-14):** workflow run [49262401368](https://github.com/Bukoooooo/Boku/actions/runs/49262401368) created a prior public raw review-queue artifact (ID `16739560191`) before this safeguard was added. GitHub lists its expiry as 2026-12-28. It remains available until manually deleted or expired; the connected GitHub actions in this session cannot delete that artifact. If removal is desired sooner, delete it from the run's Artifacts section in GitHub.

## Next research stages

1. Run the queue generator against the pinned private-mirror MorphyNet TSV.
2. Report aggregate candidate counts by POS transition, affix type, and status without exposing raw source rows in public logs.
3. Deduplicate exact relation records while retaining alternative analyses and source line IDs.
4. Add an explicit human-review schema for accepted, rejected, ambiguous, and deferred candidates.
5. Compare accepted candidates against Linguabase only as a discovery signal, and against OEWN only for sense/POS context, not as derivational proof.
6. Only after review and licensing approval, prepare a separate proposed Boku family patch for human approval.
