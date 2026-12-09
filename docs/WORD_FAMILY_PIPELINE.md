# Word-family expansion pipeline

## Purpose

Generate a separate, reproducible, reviewable candidate database of English derivational relationships, then cross-check candidate words against lexical resources. The pipeline never edits the app, live vocabulary, metadata, or curated family data.

## Primary morphology source

- MorphyNet English derivational file: `eng/eng.derivational.v1.tsv`
- Upstream: https://github.com/kbatsuren/MorphyNet
- Pinned source commit: `378144f64df58c78db5245af19d16a511ccecf3a`
- Upstream-reported English derivational instances: 225,131
- License: CC BY-SA 3.0
- Citation: Khuyagbaatar Batsuren, Gábor Bella, and Fausto Giunchiglia (2021), “MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology,” SIGMORPHON 2021.
- The English-specific TSV has six columns: source word, target word, source POS, target POS, morpheme, relation type.

Only the derivational file is used. Inflectional paradigms such as *walks*, *walked*, and *walking* must remain separate. The source labels a relationship as derivational, but suffixes such as `-ed`, `-ing`, `-s`, and `-est` are still flagged for manual inspection where they may represent inflection or comparison.

## Lexical cross-check resources

### English Speller Database (ESDB, formerly SCOWL)

- American English word list: `en_US.txt`
- Source repository: https://github.com/en-wl/wordlist-diff
- Pinned commit: `fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`
- The pipeline uses the lowercase entries only, avoiding capitalized proper names and acronyms as evidence for ordinary lowercase headwords.
- License and notice: the pinned repository's `Copyright` file is downloaded with each run. The notice permits use and distribution of a plain ESDB word list when the notice is preserved.

### Princeton WordNet 3.0

- Official database archive: https://wordnetcode.princeton.edu/3.0/WNdb-3.0.tar.gz
- The validator reads the four lexical index files (`index.noun`, `index.verb`, `index.adj`, and `index.adv`) plus the four corresponding synset data files (`data.noun`, `data.verb`, `data.adj`, and `data.adv`). It stores up to eight WordNet synset glosses per candidate lemma, with POS and synset lemmas, as sense-review evidence. Glosses help reviewers detect homographs and mismatched senses; they do not prove a derivational relationship.
- License: Princeton WordNet 3.0 license. Preserve the copyright notice and disclaimer in copies and documentation.
- WordNet provides lemma and part-of-speech evidence, not a guarantee that a candidate is useful for Boku.

**Important provenance limitation:** ESDB/SCOWL and WordNet are not fully independent sources. ESDB documentation notes that WordNet was one of the sources used for initial POS assignment. A match in both is therefore stronger cross-reference coverage, but not fully independent corroboration. Neither source match proves a word's intended sense, frequency, learner value, or morphological family membership.

## Requirements

Python 3.9 or newer. No third-party Python packages.

## Run the generator

```sh
python scripts/generate_word_families.py \
  --source data/sources/morphynet-eng-derivational-v1.tsv \
  --vocabulary vocabulary.json \
  --families word-families.json \
  --metadata word-metadata.json \
  --out build/word-family-candidates.json \
  --report build/word-family-audit.md
```

## Run lexical cross-check

Download the pinned ESDB `en_US.txt` word list and Princeton WordNet 3.0 database, extract the WordNet archive, then run:

```sh
python scripts/validate_word_family_candidates.py \
  --candidates build/word-family-candidates.json \
  --scowl data/sources/esdb-en_US.txt \
  --wordnet-dir "$(dirname "$(find data/wordnet -type f -name index.noun -print -quit)")" \
  --out build/word-family-validation.json \
  --report build/word-family-validation.md
```

The validator reads the four WordNet index files, four WordNet synset data files, and the ESDB/SCOWL lowercase headword list. It records SHA-256 hashes for every input used, including WordNet gloss sources. The prefix-form check is a warning-only structural sanity check, not evidence that a relationship is genuine; spelling similarity is never used to create or approve a relationship.

## Validation behavior and safeguards

- Each candidate word records whether it appears in Boku, ESDB/SCOWL, and WordNet, plus available POS evidence.
- Word status is categorized as existing Boku entry, present in both external lists, present in one external list, or not found in either.
- Each directed MorphyNet relationship is retained and flagged if either endpoint lacks external lexical support, endpoint POS evidence is ambiguous, WordNet POS conflicts with the source annotation, a suffix may be inflectional/comparative, a prefix edge’s base form is absent from the derived form, or a curated seed needs manual confirmation.
- A source-list match is lexical attestation only. It does not provide a definition, sense, pronunciation, frequency ranking, or learner-level judgment.
- Connected components remain exploratory source groupings. The validator explicitly marks them as not importable families because transitive closure can join unrelated roots through shared affixes and compounds.
- No candidate is automatically approved or imported.
- The generator and validator do not modify `vocabulary.json`, `word-metadata.json`, `word-families.json`, `index.html`, service-worker files, or `main`.

## Run exploratory graph partition audit

After lexical validation:

```sh
python scripts/audit_word_family_graph.py \
  --candidates build/word-family-candidates.json \
  --validation build/word-family-validation.json \
  --out build/word-family-graph-audit.json \
  --report build/word-family-graph-audit.md
```

This stage currently quarantines only prefix edges that the validator flags because the source base does not appear anywhere in the derived form. Prefix-derived words can also add a suffix, so the screen does not require the base to be the final characters (for example, account -> unaccountable). This is a surface-form diagnostic, not a morphology verdict: plausible spelling changes and allomorphic forms still require review. Quarantined relationships remain in the graph and are classified after cluster assignment. A link whose endpoints land in different clusters is a true cross-cluster boundary proposal; a link whose endpoints remain in the same cluster is an intra-cluster quarantined link; a link with a missing endpoint cluster assignment is reported separately. These statuses describe graph topology, not whether a relationship is linguistically valid. None of the links is deleted or automatically approved. All other edges remain connected, with their direction and validation warnings preserved. The partition is diagnostic only: resulting clusters are not approved word families.

## Export directed evidence-preserving graph

After the graph audit:

```sh
python scripts/export_directed_word_family_graph.py \
  --graph-audit build/word-family-graph-audit.json \
  --out build/word-family-directed-graph.json \
  --report build/word-family-directed-graph.md \
  --prefix-review-report build/word-family-prefix-review.md \
  --multiple-parent-report build/word-family-multiple-parent-review.md \
  --cluster-review-report build/word-family-cluster-review.md \
  --combining-form-candidates data/research/combining_forms_candidates.json \
  --combining-form-report build/word-family-combining-form-review.md \
  --sense-review-report build/word-family-multiple-parent-sense-review.md
```

The exporter creates POS-specific lexical nodes and directed source-to-target edges. It preserves source rows, source dataset metadata, validation results, and every quarantined link with an explicit post-partition status. When a quarantined prefix edge uses the literal `prefix` as a generic source placeholder, the exporter gives that unresolved source a unique non-lexical endpoint per edge. It does not create a shared `prefix#noun` node, preventing unrelated cross-cluster records from reconnecting through the placeholder. The original source annotation, POS annotation, row, and edge remain preserved for review. It reports nodes with multiple incoming edges, cycle edges, unresolved POS placeholders, and integrity warnings. All quarantined prefix links receive a string-based triage label (exact/near base, distant stem, generic placeholder, or no obvious alignment); these labels are only for review prioritization and are not lexical or morphological proof. The prefix review and WordNet sense reports include all quarantined statuses. The boundary review script places true cross-cluster links in the boundary proposal queue and reports intra-cluster quarantined links and unresolved cluster assignments separately. The `build/word-family-multiple-parent-review.md` report lists nodes with three or more incoming edges and their parent paths, while summarizing nodes with exactly two incoming edges. The `build/word-family-cluster-review.md` report lists all large clusters and clusters with multiple Boku base candidates, including high-degree nodes, potential articulation/bridge nodes, and bridge nodes whose removal separates distinct Boku anchor lemmas. These are structural hints only, not evidence that a relationship is false. Anchor-separating bridges are ranked by how evenly they divide the distinct Boku anchor lemmas, so possible cross-family connectors rise above simple leaf branches. A separate multi-parent bridge section highlights nodes that both separate anchors and have multiple incoming source parents, which can reveal shared derived terms or compound bridges. The `build/word-family-combining-form-review.md` report annotates prefix-labelled MorphyNet edges that match the unreviewed morpheme-classification inventory, which includes combining-form candidates, ambiguous prefixes, bound-root candidates, and free/clipped-base candidates. It preserves the original prefix type and morpheme, and never approves or reclassifies an edge automatically. The `build/word-family-multiple-parent-sense-review.md` report pairs WordNet glosses for nodes with three or more incoming edge records with their incoming source paths, POS, affix annotations, source rows, and warnings. It helps reviewers spot likely sense mismatches, but does not automatically approve or reject relationships. The `build/word-family-prefix-sense-review.md` report applies the same sense-evidence treatment to every quarantined cross-cluster prefix edge, pairing source and target WordNet glosses with the MorphyNet row, POS, affix, surface-triage category, and validation warnings. It records every decision as pending and never automatically approves or rejects an edge. Multiple parents and multiple base candidates are not automatically errors. The exporter does not approve family boundaries. The resulting graph is a research artifact, not the production family schema.

## Tests

```sh
python -m unittest discover -s tests -v
python -m py_compile scripts/generate_word_families.py scripts/validate_word_family_candidates.py scripts/audit_word_family_graph.py scripts/export_directed_word_family_graph.py
```

## Licensing and attribution

Keep MorphyNet-derived relationship data under its CC BY-SA 3.0 obligations and preserve attribution. Preserve the ESDB/SCOWL Copyright notice and Princeton WordNet 3.0 copyright notice and license. Do not combine or redistribute a merged dataset until the applicable terms have been reviewed for the combined use.


## First curated combining-form classifications

The initial candidate inventory remains unchanged and fully unreviewed. A separate file, `data/research/combining_forms_reviewed.json`, now records dictionary-supported lexical classifications for five morpheme senses: `micro-`, `bio-`, `photo-`, `neuro-`, and `auto-`. The review is sense-specific, records source URLs and caveats, and does not approve any MorphyNet edge. The separate research note is `docs/COMBINING_FORM_FIRST_PASS_REVIEW.md`.

These five forms match 3,759 prefix-labelled MorphyNet edge records in the current snapshot (micro 1,192; bio 919; photo 626; neuro 516; auto 506). This is a classification-priority queue only. Every matched edge still needs independent word, POS, sense, and morphological review. In particular, `photo-` has distinct light-related and photography-related senses, while `auto-` must distinguish the Greek self-forming element from clipped car-related `auto`.


## Edge-level overlay for reviewed combining-form senses

The exporter now reads `data/research/combining_forms_reviewed.json` separately from the unreviewed candidate inventory. When a prefix-labelled MorphyNet edge uses one of the five reviewed forms, the graph receives a `reviewed_morpheme_classification` annotation containing the form-level class, position, sense notes, confidence, and source URLs. The annotation explicitly sets `edge_review_status: unreviewed` and `edge_approved: false`.

The new `build/word-family-reviewed-combining-form-edge-review.md` report lists every matching edge, source row, validation warning, and the classification evidence. This is an edge-level review queue, not an approval list. The original MorphyNet relation type and morpheme fields remain unchanged.


## Exact surface-alignment audit for affix labels

The workflow audits every MorphyNet prefix/suffix label against all of its source edges:

```sh
python scripts/audit_unclassified_affix_surface_alignment.py \
  --candidates build/word-family-candidates.json \
  --inventory build/word-family-affix-inventory.json \
  --out-json build/word-family-affix-surface-alignment.json \
  --report build/word-family-affix-surface-alignment.md
```

The audit distinguishes exact concatenation, hyphenated attachment, case-only variants, boundary matches whose remainder differs, and cases with no exact boundary match. It retains source-row IDs and representative examples, reports inventory/source count mismatches, and gives unclassified labels a sortable evidence profile. It does not infer spelling-change rules, classify affixes, or approve edges. An exact string match is not proof of derivation: inflection, homography, semantic mismatch, and source annotation errors still require separate review.

## Build the complete derivational affix inventory

The workflow also runs:

```sh
python scripts/build_affix_inventory.py \
  --candidates build/word-family-candidates.json \
  --out-json build/word-family-affix-inventory.json \
  --report build/word-family-affix-inventory.md
```

This groups every distinct MorphyNet prefix and suffix label separately and records its edge count, source-row IDs, POS transitions, and representative source-target examples. It does not decide whether a label is a productive affix, combining form, bound root, clipping, compound element, spelling variant, or bad analysis. Every label is unclassified and pending review. Frequency is used only to prioritize work; it is not validity evidence. The JSON and Markdown outputs are uploaded as workflow artifacts. The inventory does not change the directed graph, edge decisions, production vocabulary, or application.


The inventory builder accepts `--reviewed-suffixes data/research/derivational_suffixes_reviewed.json`. This overlays the 31 first-pass suffix classifications onto matching inventory records, including the source references and sense-specific cautions. Unreviewed labels remain null/unclassified. This overlay is a form-level description only: all edge decisions remain pending.

The same builder also accepts `--reviewed-combining-forms data/research/combining_forms_reviewed.json`. It overlays reviewed initial combining-form senses onto matching prefix labels only, preserving the distinction between prefix and suffix positions. The form-level classification does not approve any individual source edge.

The affix inventory builder also accepts `--reviewed-prefixes data/research/derivational_prefixes_reviewed.json`. This overlays first-pass classifications for common initial prefixes. The specialized combining-form overlay takes precedence if any label overlaps. These classifications remain sense-specific and do not approve individual edges.

## Evidence-linked split-component boundary proposals

The pipeline also builds an individual proposal record for every quarantined cross-cluster edge:

```sh
python scripts/build_family_boundary_proposals.py \
  --graph build/word-family-directed-graph.json \
  --boundary-review build/word-family-boundary-review.json \
  --out-json build/word-family-boundary-proposals.json \
  --report build/word-family-boundary-proposals.md
```

The proposal JSON preserves the directed edge, both endpoint profiles, POS annotations and resolution, lexical cross-checks, validation warnings, source dataset, source URL, license, source-row identifiers, source component, and both exploratory cluster IDs. Each proposal receives a conservative review-priority label. Labels describe what needs examination; they do not assert that an edge is valid, invalid, a false friend, or a genuine family bridge. Spelling distance alone is never treated as proof.

The report also groups proposals into source-component dossiers. The component coverage metrics make it possible to verify that every split source component has a corresponding review dossier, and provenance metrics report whether each proposal has dataset, URL, license, and source-row information. Placeholder endpoints are explicitly marked as unresolved non-lexical nodes.

All proposals and component dossiers remain pending. The generator does not alter the family-boundary decision ledger, approve or reject edges, merge exploratory clusters, or change learner-facing vocabulary. Derivational relationships remain distinct from inflectional warnings. Human review and explicit decisions are required before a relationship can appear in a learner-facing family tree.

## Anchor-centred candidate neighborhoods

To make the large graph easier to review without treating connected components as approved families, the workflow builds a directed neighborhood for every POS-specific Boku vocabulary anchor:

```sh
python scripts/build_anchor_candidate_neighborhoods.py \
  --graph build/word-family-directed-graph.json \
  --out-json build/word-family-anchor-neighborhoods.json \
  --report build/word-family-anchor-neighborhoods.md
```

Each neighborhood follows only directed, within-cluster source edges from one existing Boku anchor. Quarantined cross-cluster edges and unresolved non-lexical placeholder endpoints are excluded. Other Boku anchors reachable from the starting anchor are recorded explicitly, and derived nodes reachable from multiple anchors are listed as shared candidate members rather than being forced into one family.

The same output includes **source-root candidate neighborhoods** for non-Boku source-attested candidate nodes that have no incoming within-cluster edge in the current source snapshot. This is only a graph-based starting-point heuristic, not a claim about historical or etymological roots. It allows the review atlas to cover source-only candidate clusters and branches that are not reachable from an existing Boku vocabulary anchor. The output preserves POS-specific node identity, candidate edge IDs, lexical evidence, and validation warnings.

The generator also measures how many source-attested nodes are covered by the union of Boku-anchor and source-root neighborhoods. Any remaining nodes are emitted in an explicit uncovered-node queue with their local incoming/outgoing edge IDs. This preserves cycle-only or otherwise directionally unreachable candidate nodes for review instead of silently omitting them.

These are compact research views over the source graph, not newly inferred morphological relationships. The generator does not create edges from spelling similarity, does not accept family membership, and does not alter the family decision ledger or production vocabulary. Every neighborhood remains pending human review.

## POS-preserving candidate family lookup index

The workflow builds a search index over all candidate neighborhoods:

```sh
python scripts/build_word_family_candidate_index.py \
  --graph build/word-family-directed-graph.json \
  --neighborhoods build/word-family-anchor-neighborhoods.json \
  --out-json build/word-family-candidate-index.json \
  --report build/word-family-candidate-index.md
```

The index maps each POS-specific lexical node to every candidate neighborhood in which it appears. A separate lemma index maps a spelling to its POS-specific node IDs, so a noun and verb with the same spelling remain distinct. Shared members retain all neighborhood memberships, source-root candidates remain separate from existing Boku anchors, and uncovered cycle/directionality candidates remain searchable with no family neighborhood assigned. A separate candidate-edge index resolves every neighborhood edge ID to its directed endpoints, POS annotations, relationship type, source dataset/row/license provenance, lexical validation status, and review warnings. Missing edge records are explicitly counted rather than silently dropped. All indexed edges remain pending and unapproved.

The version-3 index includes a dedicated edge lookup keyed by source edge ID. It resolves directed source and target nodes, POS and relationship annotations, source dataset/row/license provenance, lexical validation, and review warnings. Missing edge records are counted explicitly. Ambiguous-POS Boku placeholders are listed separately from genuine anchors that lack neighborhoods, so unresolved placeholders are not misreported as missing anchor coverage. Every edge remains pending and unapproved. This is a lookup projection only. It does not flatten shared paths into one family, approve any family, or alter application data. The index and neighborhood atlas are research artifacts intended to make a later reviewed UI projection possible.

## Compact offline distribution

The full research index retains descriptive objects and complete evidence. For an offline browser build, the workflow also produces a compact array-based representation and a deterministic gzip-compressed copy:

```sh
python scripts/build_compact_word_family_index.py \
  --input build/word-family-candidate-index.json \
  --out-json build/word-family-candidate-index.compact.json \
  --out-gzip build/word-family-candidate-index.compact.json.gz \
  --report build/word-family-candidate-index.compact.md
```

The version-3 compact schema publishes field-order arrays for nodes, neighborhoods, and edges and preserves the separate ambiguous-POS placeholder list. Repeated source dataset/license/URL/checksum metadata is normalized into a source registry, while each edge retains its own source-row IDs, POS-specific endpoints, relationship, lexical validation, review warnings, and pending decision state. The verbose JSON remains available for audits; the compact and gzip outputs are distribution formats, not alternate approval sources.

## Browser lookup pattern for the offline app

The compact gzip artifact can be loaded locally by a modern browser using the built-in gzip decompressor. Keep the file packaged with the app so no network service is required after installation:

```js
async function loadCandidateFamilyIndex(gzipUrl) {
  const response = await fetch(gzipUrl);
  if (!response.ok) throw new Error("Could not load the word-family index");
  if (typeof DecompressionStream === "undefined") {
    throw new Error("This browser needs the uncompressed compact JSON file");
  }
  const stream = response.body.pipeThrough(new DecompressionStream("gzip"));
  return await new Response(stream).json();
}

function createFamilyLookup(index) {
  const nodeField = Object.fromEntries(index.node_fields.map((name, i) => [name, i]));
  const neighborhoodField = Object.fromEntries(index.neighborhood_fields.map((name, i) => [name, i]));
  const edgeField = Object.fromEntries(index.edge_fields.map((name, i) => [name, i]));

  const nodes = new Map(index.nodes.map(row => [row[nodeField.node_id], row]));
  const neighborhoods = new Map(index.neighborhoods.map(row => [row[neighborhoodField.neighborhood_id], row]));
  const edges = new Map(index.edges.map(row => [row[edgeField.edge_id], row]));

  function findWord(spelling) {
    const ids = index.lemma_index[spelling.trim().toLowerCase()] || [];
    return ids.map(id => nodes.get(id)).filter(Boolean);
  }

  function getCandidateNeighborhoods(nodeRow) {
    return (nodeRow[nodeField.candidate_neighborhood_ids] || [])
      .map(id => neighborhoods.get(id)).filter(Boolean);
  }

  return { findWord, getCandidateNeighborhoods, nodes, neighborhoods, edges,
           nodeField, neighborhoodField, edgeField };
}
```

A spelling lookup may return multiple POS-specific nodes. Preserve those as separate results. A neighborhood may contain shared descendants and multiple parent paths, so render it as a directed graph rather than forcing every node into a single-parent tree. These outputs are still pending research candidates: do not expose them as approved learner-facing families until explicit decisions have been reviewed and compiled.


## Compile reviewed directed word-family graphs

The learner-facing projection is generated only from the explicit human decision ledger:

    python scripts/build_word_family_trees.py \
      --graph build/word-family-directed-graph.json \
      --ledger data/research/family_boundary_decisions.json \
      --out build/word-family-trees.json \
      --report build/word-family-trees.md

The compiler emits only families whose boundary is explicitly approved and only edge IDs individually accepted in the ledger. Every member must be reachable from at least one declared anchor through accepted directed edges. Placeholder members, unknown nodes, missing accepted edges, inflection-only edges, and cycles block the family rather than being silently repaired. Multiple incoming paths remain visible.

A shared_etymological_base family may have multiple English anchors, but it must include the historical form, language, and cited source evidence. The shared root does not create a synthetic edge between those anchors. For example, necessary and necessity can be reviewed as separate English branches under Latin necesse, without inventing a direct necessary -> necessity derivation. The current decision ledger is empty, so the expected output is zero approved learner-facing families. This is intentional.

## Anchor overlap audit

The workflow also reports pairs of existing Boku anchors that share candidate descendants within the same exploratory cluster. It records how many members overlap, example shared nodes, lexical validation-status counts, SCOWL and WordNet support, review warnings, and whether directed reachability runs from one anchor to the other or in both directions. This helps prioritize clusters where several Boku words may be connected through broad or ambiguous paths.

Overlap is not proof that two anchors form one family. The audit does not merge or split clusters, create relationships, or approve any family. Pair and cluster summaries remain pending review.
