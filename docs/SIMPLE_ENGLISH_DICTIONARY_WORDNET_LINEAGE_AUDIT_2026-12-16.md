# Simple English Dictionary: upstream data-lineage audit

Date: 2026-12-16  
Scope: supplemental candidate-source review only; this source is not part of the eight-collection pinned private dataset inventory.  
Disposition: **exclude from Boku ingestion pending exact corpus-version and rights review.**

## Findings

1. The downstream repository `nightblade9/simple-english-dictionary` describes its JSON files as output files from `tusharlock10/Dictionary`, uploaded separately to Dropbox. Its README identifies the `data` directory as the original per-letter files and the `processed` directory as merged and filtered variants. It does not provide a checksum, immutable upstream release, or generation-environment record for the supplied data files.
2. The original `tusharlock10/Dictionary/data_maker.py` imports `from nltk.corpus import wordnet as wn`. It uses WordNet synsets, definitions, hypernyms, examples, lemma names and antonyms to construct the dictionary records. The resulting lexical content is therefore WordNet-derived, not an independently authored dictionary dataset.
3. The original repository contains an MIT licence, and the downstream mirror also contains an MIT licence. Those notices cover the respective repository's own licensed material; they do not establish that the repository authors own or can relicense the WordNet corpus content embedded in generated records.
4. The current NLTK data index distinguishes the default `wordnet` package (version 3.0, Princeton University copyright 2006; SHA-256 `cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59`) from the separate `wordnet31` package (version 3.1, Princeton University copyright 2011; SHA-256 `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`). It also lists `english_wordnet` as a distinct Open English Wordnet 2025+ package derived from Princeton WordNet 3.1 under CC BY 4.0. The generator imports the generic NLTK corpus alias and does not pin an NLTK data package, corpus version, download checksum or generation date. The precise WordNet corpus version used to create the Dropbox output therefore remains unverified; the present index only identifies the current package mappings, not the historical bytes used by the generator.
5. The Princeton WordNet licence requires its copyright notice and licence statements to accompany copies and distributions of the licensed database and documentation. Princeton also instructs users of WordNet-based software/interfaces to cite WordNet. The precise treatment of this transformed dictionary output, including whether all source notices have been preserved, requires qualified review.
6. The original generator's `data_maker.py` has a single recorded commit (2019-03-04), and the repository does not pin the NLTK package or corpus archive used to generate the Dropbox data. The original maintainer's issue #2, asking whether the data source is compatible with MIT and suitable for commercial use, remains open with no maintainer response or comments as of this audit.

## Research decision

- Do not treat the downstream MIT badge as clearance for the generated definitions, examples, synonyms, antonyms or hypernym-derived context.
- Do not import the JSON files, use them as an independent source of definitions, or count them as independent corroboration for OEWN/WordNet.
- If reconsidered, obtain the exact Dropbox archive or original output snapshot, compute file hashes, identify the NLTK corpus package and version used at generation time, compare representative records against that pinned corpus, and inspect whether the complete Princeton notice accompanies the data.
- The original generator source code may be separately reusable under its repository's MIT notice, subject to ordinary code review; that does not clear the data it generated.

## Evidence

- Downstream README: https://github.com/nightblade9/simple-english-dictionary (states that the files are outputs from `tusharlock10/Dictionary` and were uploaded to Dropbox).
- Downstream licence: https://github.com/nightblade9/simple-english-dictionary/blob/main/LICENSE (MIT, copyright 2021 nightblade9).
- Original generator: https://github.com/tusharlock10/Dictionary/blob/master/data_maker.py (imports NLTK WordNet and extracts WordNet definitions, hypernyms, examples, synonyms and antonyms).
- Original repository licence: https://github.com/tusharlock10/Dictionary/blob/master/LICENSE (MIT, copyright 2019 Tushar Jain).
- NLTK corpus index: https://github.com/nltk/nltk_data/blob/gh-pages/index.xml (separate `wordnet` 3.0 and `wordnet31` 3.1 package entries).
- Original maintainer's unresolved data/licence question: https://github.com/tusharlock10/Dictionary/issues/2 (opened 2023-05-16; still open with zero comments).
- Princeton licence and commercial-use page: https://wordnet.princeton.edu/license-and-commercial-use
- Princeton citation guidance: https://wordnet.princeton.edu/citing-wordnet

This is a provenance finding, not a legal opinion or a determination that the source cannot ever be used. No source was cleared, no data was imported, and no production decision was made.

## Princeton licence clarification (2026-12-16)

A direct check of Princeton's current WordNet commercial-use page clarifies that Princeton describes WordNet as available for commercial applications, subject to its licence, and explicitly advises that an attorney representing the commercial interest review the licence for the intended use. The WordNet 3.0 terms grant permission to use, copy, modify and distribute the software, database and documentation for any purpose without fee or royalty, provided the full copyright notice and disclaimer appear on all copies, including modifications. Princeton separately asks software applications and interfaces based on WordNet to cite the source.

This means the audit's exclusion is not based on a blanket non-commercial restriction on Princeton WordNet 3.0. The unresolved issues are narrower and remain material: the historical NLTK corpus version used by the generator is unknown; the Dropbox output's exact bytes and generation environment are not pinned; and the evidence does not establish whether the required WordNet notice accompanied that output. The MIT badge alone still cannot substitute for those checks. If the exact 3.0 corpus and notice chain are confirmed, the source may merit qualified review for commercial use rather than categorical exclusion.

Evidence checked: Princeton's current [License and Commercial Use of WordNet](https://wordnet.princeton.edu/license-and-commercial-use) and [Citing WordNet](https://wordnet.princeton.edu/citing-wordnet) pages. This clarification is not legal advice or clearance.
