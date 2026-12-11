# Research note: graph components are not learner-facing word families

Date: 2026-12-11
Repository: Bukoooooo/Boku
Branch: research/word-family-expansion-2026-12-09
Scope: analysis only. No production vocabulary, metadata, family file, app code, or main branch changed.

## Evidence inspected

Downloaded and inspected the GitHub Actions artifact `boku-word-family-research` from workflow run `48260082827` (head branch: `research/word-family-expansion-2026-12-09`, head SHA: `ec5c1914e6701c85fa6e91c2f4251706c61ef76d`). The artifact contains candidate, lexical-validation, and graph-audit outputs.

The audit reports:
- 223,473 unique accepted derivational edges from MorphyNet English derivational morphology v1.
- 5,841 candidate connected components; 131,682 candidate member records.
- 9,181 candidate words already in Boku; 122,501 source-attested words not in Boku.
- 11,824 relationship records classed as lexically supported candidates; 117,911 remain review-required.
- Cross-check results: 11,607 words supported by both SCOWL and WordNet, 9,270 by one source, and 101,624 with no match.
- SCOWL and WordNet are not fully independent corroborators; lexical listing is not proof of sense, learner value, or a specific family relationship.

After the conservative graph partition:
- 6,061 clusters remain.
- 136 clusters still contain more than 100 words.
- 1,780 clusters have multiple Boku base candidates.
- 177 source components were split and 272 prefix edges were quarantined as reviewable cross-cluster links.
- No cluster is approved as a final family.

## Concrete bridge case: the 538-member gene/genesis cluster

One 538-word cluster includes base candidates such as `gene`, `genesis`, `genet`, `genetic`, `genetically`, `genetics`, and `genome`, but it also contains `lepton`.

The graph contains two directed MorphyNet records joining through the same target:
- `genesis → leptogenesis`, prefix `lepto`, source row 62496.
- `lepton → leptogenesis`, suffix `genesis`, source row 211060.

Both records are marked `review_required` because the endpoint lacks external lexical support in the validation pass. The shared target connects the two source words in the undirected connected-component view. This is a useful diagnostic example of why graph connectivity alone must not define a learner-facing word family. The records must be retained as source evidence, but the bridge must not automatically merge the families.

Other large components include 565 members around `act`, 538 around `gene/genesis`, 344 around `therapy`, 316 around `type`, and 309 around `press/present`. Large size and high-degree nodes are review signals, not automatic errors.

## Research conclusions

1. Keep the directed, source-attested relationship graph as the evidence layer. Never replace it with a flat connected-component membership list.
2. Treat connected components as exploratory navigation clusters only. They are not equivalent to lexical families.
3. For WordCard, prefer directly attested incoming/outgoing derivational relationships, with POS and morpheme metadata visible. Any multi-step expansion should be explicitly bounded and should not silently pull in every member of a large component.
4. Preserve bridge edges and their original source rows, but mark them as cross-cluster or multi-parent relationships pending review. Do not delete them merely because they create a large component.
5. Keep lexical attestation, morphological validity, semantic coherence, and learner usefulness as separate review dimensions.
6. Do not promote the 11,824 lexically supported candidates automatically. The status means candidate support, not editorial approval or proof of a correct family.
7. Preserve MorphyNet attribution and CC BY-SA 3.0 share-alike obligations for adapted data.

## Next research tasks

- Inspect multi-base components and high-degree nodes, prioritizing cases where one target has multiple source parents.
- Build a bridge-edge report with source/target POS, morpheme, original MorphyNet row, lexical support, and review status.
- Separate direct family links from broader morphological-network links in the eventual data model.
- Continue reviewing the existing 188 boundary proposals independently; do not conflate that queue with the 272 quarantined prefix edges in this artifact.
- Keep all output on this research branch. No changes to `main` or the live site.
