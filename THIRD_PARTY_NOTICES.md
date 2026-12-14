THIRD-PARTY DATA NOTICES

1. CMU Pronouncing Dictionary syllable counts
The pronunciation-based syllable-count data is derived from the CMU Pronouncing Dictionary and distributed through pysyllables.
Source: https://github.com/voberoi/pysyllables
pysyllables is licensed under the MIT License.

Copyright (c) 2019 Vikram Oberoi

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

2. Brown Corpus part-of-speech wordlists and syllpos dependency distinction

The `syllpos` project generates part-of-speech wordlists from the Brown University Standard Corpus of Present-Day American English and also calculates syllable counts using a separate CMU pronunciation dependency.
Source: https://github.com/mewo2/syllpos
Reviewed generator: https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py

The pinned generator calls `brown.tagged_words()` for Brown-derived POS forms and calls `pronouncing.init_cmu()` / `pronouncing.pronunciations` for CMU-derived syllable counts. These are distinct data lineages. The repository does not pin the NLTK/Brown corpus archive or the `pronouncing` package version. PyPI `pronouncing` 0.1.2 is a historically plausible package that included CMU dictionary data, but its use by this generator is not confirmed. Do not conflate this unconfirmed syllpos dependency with the separate, directly pinned CMUdict 0.7b input used by the `pysyllables` generation script in Section 4.

The syllpos repository's LICENSE.md licenses its code under MIT. Its README describes the bundled wordlists as taken from the Brown Corpus, but the code licence does not establish redistribution rights for those extracted corpus-derived wordlists. The Brown Corpus Manual identifies the tagged Form C material as copyrighted by W. N. Francis and Henry Kucera and requires permission before reproducing any part; the current NLTK data registry separately declares the Brown package may be used for non-commercial purposes. Neither source establishes the exact historical archive/runtime used by syllpos. Keep Brown-derived POS data at `data_chain_rights_confirmation_required` pending qualified review. CMU-derived syllable counts remain a separate lineage and require their own source/notice analysis.

Copyright (c) 2015 Martin O'Leary

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

3. WordNet lexical part-of-speech data
WordNet 3.1 lexical database files are distributed through the moos/wordnet-db project.
Source: https://github.com/moos/wordnet-db
Reviewed repository revision: 9e5cbc56523450c50d6655c8ba47bcb9fabf7935
Upstream package version: 3.1.14
Data archive: WNdb-3.1.tar.gz (Git blob SHA: a4e4acba2841e1245d1e88368346ff563500bca1)

The package README identifies the database files as WordNet 3.1. Eight of the nine dictionary data/index files in the reviewed repository tree embed the following Princeton University database notice. The package's MIT declaration in package.json applies to the Node.js package code, not as a replacement for the database notice.

WordNet Release 3.1

This software and database is being provided to you, the LICENSEE, by
Princeton University under the following license. By obtaining, using
and/or copying this software and database, you agree that you have
read, understood, and will comply with these terms and conditions.

Permission to use, copy, modify and distribute this software and
database and its documentation for any purpose and without fee or
royalty is hereby granted, provided that you agree to comply with
the following copyright notice and statements, including the disclaimer,
and that the same appear on ALL copies of the software, database and
documentation, including modifications that you make for internal
use or for distribution.

WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved.

THIS SOFTWARE AND DATABASE IS PROVIDED "AS IS" AND PRINCETON
UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR
IMPLIED. BY WAY OF EXAMPLE, BUT NOT LIMITATION, PRINCETON
UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES OF MERCHANTABILITY
OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF THE LICENSED
SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD PARTY
PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS.

The name of Princeton University or Princeton may not be used in
advertising or publicity pertaining to distribution of the software
and/or database. Title to copyright in this software, database and
any associated documentation shall at all times remain with
Princeton University and LICENSEE agrees to preserve same.

Upstream discrepancy retained for review: the repository root LICENSE file is headed WordNet Release 3.0 and names WordNet 3.0 Copyright 2006, while the actual WordNet 3.1 database files embed the 3.1 / 2011 notice above. The README points to that separate LICENSE file for the database. Boku records and reproduces the embedded data-file notice, but the upstream mismatch remains open for qualified review. The file dict/index.sense does not begin with an embedded notice; preserve this complete notice with any distributed database copy. This notice does not grant a Boku-wide licence or constitute legal clearance.

4. CMU Pronouncing Dictionary

The syllable dictionary used through pysyllables is derived from the CMU Pronouncing Dictionary. The pinned pysyllables generation script downloads `cmudict-0.7b` from the Alexir/CMUdict repository, then counts lexical stress markers in each pronunciation.

Direct source repository: https://github.com/Alexir/CMUdict
Direct generator input: https://github.com/Alexir/CMUdict/blob/19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa/cmudict-0.7b
File blob SHA: `7efeb18b5bd77083f7b0db67f9133f3fbac453eb`
Generation script: https://github.com/voberoi/pysyllables/blob/e1950ac306975f5d197bca7ad5ed9b0c680b0fb2/scripts/download_syllable_counts.sh
Canonical CMUdict project context: https://github.com/cmusphinx/cmudict (reviewed revision `74790861f652b15e4ac49015a90074ad62a27690`). The Alexir repository's root BSD-3-Clause licence is separate from the CMU copyright and redistribution conditions embedded in the downloaded dictionary file. Preserve the file-level CMU notice for the derived syllable-count data. The generation script itself uses a mutable `master` URL, so this pinned historical file snapshot documents the reviewed input and does not make future regeneration reproducible.

Copyright (C) 1993-2015 Carnegie Mellon University. All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer. The contents of this file are deemed to be source code.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

This work was supported in part by funding from the Defense Advanced Research Projects Agency, the Office of Naval Research and the National Science Foundation of the United States of America, and by member companies of the Carnegie Mellon Sphinx Speech Consortium. We acknowledge the contributions of many volunteers to the expansion and improvement of this dictionary.

THIS SOFTWARE IS PROVIDED BY CARNEGIE MELLON UNIVERSITY "AS IS" AND ANY EXPRESSED OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL CARNEGIE MELLON UNIVERSITY NOR ITS EMPLOYEES BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

5. Top English word-list compilation

Boku's frequency ordering is derived from the top-English-wordlists compilation, based on Google Books Ngram English data (dataset version 20120701, years 1950-2012).

Source: https://github.com/david47k/top-english-wordlists
Reviewed source revision: b7585f32cee8e140001054ad5b0bbf373245c360

The upstream README states that the compilation is licensed under the Creative Commons Attribution 3.0 Unported License (CC BY 3.0): https://creativecommons.org/licenses/by/3.0/

Underlying source: Google Books Ngram Viewer, English dataset 2012 (`googlebooks-eng-all-20120701`): https://books.google.com/ngrams/info
Google states that Ngram Viewer graphs and data may be freely used for any purpose; acknowledgement of Google Books Ngram Viewer and a link to https://books.google.com/ngrams are appreciated.

Boku uses a derived frequency ordering. This notice does not claim ownership of the underlying Google Books corpus or books.


6. Simple English Dictionary repository

Source: https://github.com/nightblade9/simple-english-dictionary
Reviewed revision: f862723761f803c1f4dbc9ac1e632a07dbcc8255

Copyright (c) 2021 nightblade9

MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

7. Tushar Dictionary repository

The Simple English Dictionary README identifies this repository as the source of its JSON data files.

Source: https://github.com/tusharlock10/Dictionary
Reviewed revision: feb3a96c0c32c82bf24d633f628e18839d88a3e6

Copyright (c) 2019 Tushar Jain

MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OR
OTHER DEALINGS IN THE SOFTWARE.

Data provenance caveat: the Simple English Dictionary README says its JSON files were repackaged from Tushar Dictionary files uploaded to Dropbox. These repository-level notices reproduce the MIT notices published by both repositories. They do not independently establish the copyright provenance or redistribution rights of every underlying dictionary entry. That corpus-rights question remains open and must be resolved before redistribution is treated as cleared.


Tushar Dictionary generator lineage: [pinned `data_maker.py`](https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/data_maker.py) imports `nltk.corpus.wordnet` as `wn` and calls `wn.synsets(word)` to produce definitions, POS, hypernym context, examples, synonyms and antonyms. The NLTK data registry identifies its standard `wordnet` corpus as WordNet 3.0. The Tushar repository does not pin its NLTK runtime or corpus archive, and its `words.txt` input is absent from the reviewed repository tip. The input was subsequently recovered from the Tushar initial commit and byte-identically matched to the pinned dwyl `words.txt` blob; this establishes the committed input's lineage but not which NLTK corpus archive was installed when the generator ran. Therefore WordNet 3.0 is the identified default dependency, not a verified hash of the exact historical generation-time corpus. The Dropbox-generated output archive referenced by the repository has not been independently retrieved and hashed.

8. Princeton WordNet 3.0 data dependency in Tushar Dictionary

The Tushar Dictionary generator uses `nltk.corpus.wordnet`. The NLTK data registry identifies the standard `wordnet` package as version 3.0 and lists Princeton University as the copyright holder. This is separate from the WordNet 3.1 database package notice in Section 3.

Historical NLTK data registry source (2018-10-20): https://github.com/nltk/nltk_data/blob/d0704bafcaa5c189fffb53fec222b77acc9b2992/index.xml
Historical registry file blob SHA: `44e9b87d6e1b2d91716e85b455d71ee975454838`
Historical WordNet package MD5: `b3f38606f626e54c6f060548546f71f0`
Current NLTK data registry source: https://github.com/nltk/nltk_data/blob/550b6625bcef1f2abff2ff770a5a0d272c9c6b2a/index.xml
NLTK WordNet corpus package: https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/wordnet.zip
Package version: 3.0
Package SHA-256 in the pinned registry: `cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59`
Princeton licence text: https://wordnet.princeton.edu/license-and-commercial-use

WordNet Release 3.0

This software and database is being provided to you, the LICENSEE, by
Princeton University under the following license. By obtaining, using
and/or copying this software and database, you agree that you have
read, understood, and will comply with these terms and conditions.

Permission to use, copy, modify and distribute this software and
database and its documentation for any purpose and without fee or
royalty is hereby granted, provided that you agree to comply with
the following copyright notice and statements, including the disclaimer,
and that the same appear on ALL copies of the software, database and
documentation, including modifications that you make for internal
use or for distribution.

WordNet 3.0 Copyright 2006 by Princeton University. All rights reserved.

THIS SOFTWARE AND DATABASE IS PROVIDED "AS IS" AND PRINCETON
UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR
IMPLIED. BY WAY OF EXAMPLE, BUT NOT LIMITATION, PRINCETON
UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES OF MERCHANTABILITY
OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF THE LICENSED
SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD PARTY
PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS.

The name of Princeton University or Princeton may not be used in
advertising or publicity pertaining to distribution of the software
and/or database. Title to copyright in this software, database and
any associated documentation shall at all times remain with
Princeton University and LICENSEE agrees to preserve same.

The Tushar `words.txt` source has been recovered from the initial commit and byte-identically matched to the pinned dwyl file; see Section 9 and `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. The exact generation-time NLTK/WordNet corpus archive and Dropbox-generated output archive remain unverified. The MIT notices above apply to the repository distributions and do not replace this separate Princeton WordNet data notice or resolve rights in the Dropbox-origin archive.


9. Moby Word II source wordlist used by Tushar Dictionary

The original Tushar initial commit contains both `exp.py` and `words.txt`; `exp.py` reads that wordlist and is byte-identical to the later `data_maker.py` script (script blob SHA `e43bd862deadcf0e2a09fbef48f0b124f301775b`). See [initial `exp.py`](https://github.com/tusharlock10/Dictionary/blob/bd85104c4db5e1f6a45913f4974cc323a2dee150/exp.py). The historical `words.txt` input in that same initial commit is byte-identical to `dwyl/english-words` `words.txt` at revision `37e6fe53d6a3c14f5a2864285f82f1cacc74915f` (Git blob SHA `57afd41899b593a8795d6fd3c798266bca0ccea4`, 4,862,976 bytes). Tushar later deleted this file from its repository.

The recovered list contains 466,547 non-empty entries, while the pinned InfoChimps ICSS metadata describes 354,984 single words and the Moby Word II header lists additional categories. A subsequent exact normalized comparison across the 15 separate Moby word-list categories found 466,049 of 466,544 distinct recovered entries in the category union, leaving 495 unmatched. The original InfoChimps spreadsheet/archive and exact original Moby archive were not retrieved or hash-verified, so the full extracted list cannot be equated with the 354,984-entry single-word subset or byte-identically reconstructed from the original release.

Tushar initial input snapshot: https://github.com/tusharlock10/Dictionary/blob/bd85104c4db5e1f6a45913f4974cc323a2dee150/words.txt
Byte-identical list source: https://github.com/dwyl/english-words/blob/37e6fe53d6a3c14f5a2864285f82f1cacc74915f/words.txt
Source README: https://github.com/dwyl/english-words/blob/37e6fe53d6a3c14f5a2864285f82f1cacc74915f/README.md
Moby Word II header: https://github.com/dwyl/english-words/blob/37e6fe53d6a3c14f5a2864285f82f1cacc74915f/word_list_moby_README.txt
InfoChimps source metadata: https://github.com/infochimps-labs/wukong-example-data/blob/master/text/word_list-moby_all/infochimps_word-list---350000-words.icss.yaml
Project Gutenberg eText #3201: https://www.gutenberg.org/ebooks/3201

The dwyl README traces the list to InfoChimps' "Word List - 350,000+ Simple English Words" dataset and says copyright remains with the original source.

The recovered Tushar/Dwyl `words.txt` contains **466,547 non-empty entries**. The pinned InfoChimps ICSS metadata describes **354,984 single words** and the Moby Word II header separately lists additional categories such as compounds, acronyms, names and crossword entries. A subsequent exact normalized-set comparison across 15 Moby word-list categories found 466,049 of 466,544 distinct Tushar/Dwyl entries in the category union, with 495 unmatched. These are provenance reconciliation counts, not a claim that the recovered list is identical to the 354,984-entry single-word subset or a legal conclusion. See [the Moby Word II source reconciliation](docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md). The InfoChimps metadata identifies the underlying Moby Word II / Moby Words II material by Grady Ward, records a public-domain grant from Grady Ward dated January 2001, and records a Project Gutenberg request to include the full header file or the schema credit. The associated Moby Word II header says not to remove the header and not to edit it without written permission. The Tushar copy of `words.txt` does not include that header.

This is a provenance notice, not a legal conclusion. The scope of the public-domain grant, the Project Gutenberg header/credit condition, the transformation through InfoChimps and dwyl, and the effect of the header's absence from Tushar's copy require qualified review. Do not treat the repository-level MIT or Unlicense declarations as a substitute for review of this underlying wordlist. The Tushar/Simple English dictionary data chain remains gated pending confirmation.


## Research dataset attribution and source notices

The following notices identify the source partitions used in Boku's dataset research. They are not a statement that every source is cleared for redistribution. Keep each source partition and its provenance separate. For any distribution, preserve the source notice and the applicable licence text or licence link. The unresolved rights and upstream-source questions listed below remain release gates.

### 10. MorphyNet English derivational morphology

Source: MorphyNet, English derivational forms, by Khuyagbaatar Batsuren, Gábor Bella and Fausto Giunchiglia (2021), *MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology*, SIGMORPHON 2021.  
Paper: https://aclanthology.org/2021.sigmorphon-1.5/  
Project and dataset: https://github.com/kbatsuren/MorphyNet  
Declared licence: Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0), https://creativecommons.org/licenses/by-sa/3.0/  
Declared source provenance: English Wiktionary.

Boku's English derivation partition is attributed to the MorphyNet authors and English Wiktionary contributors. The 2021-08-25 upstream commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` is the strongest historical candidate because its English TSV has 225,131 data rows, matching Boku's inventory; the earlier 2021-08-05 revision has 186,279 rows. The private Boku file has not been byte-compared, so this is not a verified source revision. See `docs/MORPHYNET_UNIMORPH_UPSTREAM_REVISION_RECONCILIATION_2026-12-14.md`. MorphyNet's published method used CogNet as evidence for derivation enrichment and reports a 3% increase in English derivations in the paper's evaluated version (Table 3: 200,365 English derivation entries). The later 2021-08-25 GitHub file and Boku's candidate snapshot each have 225,131 rows, so the paper's 3% figure must not be applied directly to Boku's file. CogNet v2's 2021 README declares CC BY-NC-SA 4.0 and describes 8.1 million cognate pairs across 338 languages, consistent with the CogNet input described in the MorphyNet paper. A 2023 upstream README edit changes the licence sentence from “This tool” to “This resource” while leaving the CogNet-v2.0.zip Git blob unchanged, strengthening the interpretation that the licence applies to the data resource. The CogNet v2 paper says it uses UKC and PanLex as input lexical databases and uses Etymological WordNet and Wiktionary as etymological evidence. Its Section 5 gives about 500,000 additional PanLex words, while Section 10 gives about 800,000; the paper does not explain the discrepancy, so the exact PanLex contribution is not pinned. PanLex's current database-level page declares CC BY-NC-SA 4.0 for the database contents and organization and requires written permission for commercial use. Its 2014 paper described snapshots as CC0 while warning that source-level rights may limit reuse; its assimilation principles also describe CC0 for assimilated facts, and its source registry tracks per-source permissions. The exact PanLex snapshot and source IDs used by CogNet v2 are not pinned, so these licence layers must not be collapsed into a single assumption. UKC aggregates many wordnets and Wiktionary-derived resources. A later 2023-04-17 English UKC catalogue record declares CC BY-NC-SA and lists Wiktionary 2022.01, CogNet 2.1, MorphyNet 2.0, Princeton WordNet 2.1, KinDiv and UniMet as provenance; this is not the historical 2021 UKC snapshot used by CogNet v2. Exact historical source snapshots and per-record provenance are not pinned. PanLex's licence page requires its full attribution/disclaimer notice to accompany any PanLex material shared; consult and preserve the exact text from https://panlex.org/license/ if any PanLex-licensed material is included in a distributed CogNet-derived output. See `docs/COGNET_V2_UPSTREAM_SOURCE_RIGHTS_REVIEW_2026-12-14.md`. MorphyNet separately declares CC BY-SA 3.0. The exact CogNet snapshot used is not pinned, the legal effect of the inferential use is unresolved, and the MorphyNet TSV has no row-level source field to isolate CogNet-enriched derivations. Do not treat MorphyNet's CC BY-SA 3.0 declaration as resolving the possible upstream NonCommercial/ShareAlike condition. Under the official CC BY-NC-SA 4.0 compatibility list, CC BY-SA 3.0 is not a designated compatible licence for adaptations of BY-NC-SA 4.0 material. If the CogNet-based enrichment is an adaptation or protected database extraction, the NonCommercial and ShareAlike conditions may affect the MorphyNet output; this is not yet a final legal conclusion. The same caution applies to the UniMorph derivation reformat and potentially dependent Fixie material. See `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md`.

### 11. UniMorph English

Source: UniMorph English repository, https://github.com/unimorph/eng  
Repository README: https://github.com/unimorph/eng/blob/master/README.md  
Declared source: Wikipedia.  
Declared licence: Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0), https://creativecommons.org/licenses/by-sa/3.0/

Attribute the UniMorph English resource to the UniMorph English project and preserve its stated Wikipedia source attribution. Boku's UniMorph features are not one undifferentiated lineage: the English derivation TSV is a reformat of the MorphyNet derivation export and shares that derivation lineage; the inflection and segmentation files remain separate UniMorph feature lineages. Do not count the derivation reformat as independent confirmation of MorphyNet. The UniMorph 2023-02-16 common-tree commit `66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b` contains the three reviewed English feature files and is a strong historical candidate, but the private Boku files have not been byte-compared against it. See `docs/MORPHYNET_UNIMORPH_UPSTREAM_REVISION_RECONCILIATION_2026-12-14.md`.

### 12. Fixie English Morpheme Segmentation Lexicon

Source: Fixie Tools (2026), *Fixie English Morpheme Segmentation Lexicon*, Version 1.0, Zenodo, https://doi.org/10.5281/zenodo.24264741  
Dataset page and suggested citation: https://ling.fixie.tools/morphology/data  
Declared licence: Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0), https://creativecommons.org/licenses/by-sa/3.0/  
Upstream segmentation lineage: MorphyNet, built from English Wiktionary.

Suggested attribution: Fixie Tools (2026), *Fixie English Morpheme Segmentation Lexicon* (Version 1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24264741. CC BY-SA 3.0. Derived from MorphyNet: Batsuren, K., Bella, G., & Giunchiglia, F. (2021), *MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology*, SIGMORPHON 2021.

Fixie states that its affix meanings and part-of-speech-change annotations were written by Fixie Tools. Preserve that distinction from the MorphyNet-derived segmentations. Fixie is not an independent derivation-edge source. Its published dataset page requests credit to both Fixie and MorphyNet. The CogNet/MorphyNet upstream rights question remains open for the dependent segmentation lineage.

### 13. MorphoSeg English

Processed dataset: Brown, David West, *morphoseg-en: English Morpheme Segmentation Dataset*, https://huggingface.co/datasets/browndw/morphoseg-en  
Underlying source: Prazak et al. (2021), *Morphological segmentation dataset from Wiktionary*, Zenodo, https://doi.org/10.5281/zenodo.5172856  
Declared upstream data licence: Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0), https://creativecommons.org/licenses/by-sa/3.0/

Suggested attribution should identify both the processed MorphoSeg English dataset and the original Zenodo Wiktionary-derived release. The processed dataset card explicitly directs downstream users to credit both. Boku's snapshot is derived from the Wiktionary-based source. The later source-assets pipeline's MIT metadata does not, by itself, establish an MIT grant for raw data assets; see `docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md`. Keep the source-assets and candidate-input rights questions open.

### 14. Etymology-DB

Source: Etymology-DB, https://github.com/droher/etymology-db  
Reviewed repository revision: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`  
Data licence declared by upstream: Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0), https://creativecommons.org/licenses/by-sa/3.0/  
Code licence declared by upstream: Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0

Attribute the data to the Etymology-DB project and its Wiktionary-derived source. Keep the data and code licences distinct: Apache 2.0 applies to the upstream code declaration, not automatically to the dataset. Preserve Wiktionary provenance and the exact reviewed repository revision. The upstream project says its parsed etymological relations have not been individually validated; Boku's rows remain candidates pending linguistic review.

### 15. Open English WordNet

Source: Open English WordNet, https://github.com/globalwordnet/english-wordnet  
Boku-reviewed source revision: `dc343f2683279ecbb13fab4e2fd778d7b162d287`  
Declared licence: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/  
**Source notice from the reviewed release's `WNDB_License.txt` (retained for this distribution):**

This software and database is being provided to you, the LICENSEE, by the Open English Wordnet team under the Creative Commons Attribution 4.0 International License (CC-BY 4.0).

Open English WordNet 2023 Copyright 2023 by the Open English Wordnet team.

Permission to use, copy, modify and distribute this software and database and its documentation for any purpose and without fee or royalty is hereby granted, provided that you agree to comply with the following copyright notice and statements, including the disclaimer, and that the same appear on ALL copies of the software, database and documentation, including modifications that you make for internal use or for distribution.

WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved.

THIS SOFTWARE AND DATABASE IS PROVIDED "AS IS" AND PRINCETON UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED. BY WAY OF EXAMPLE, BUT NOT LIMITATION, PRINCETON UNIVERSITY MAKES NO REPRESENTATIONS OR WARRANTIES OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF THE LICENSED SOFTWARE, DATABASE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS.

The name of Princeton University or Princeton may not be used in advertising or publicity pertaining to distribution of the software and/or database. Title to copyright in this software, database and any associated documentation shall at all times remain with Princeton University and LICENSEE agrees to preserve same.

The Open English WordNet README says the resource incorporates material from Princeton WordNet and Taboo Wordnet. The Taboo Wordnet source repository's generated XML metadata and generator explicitly declare CC BY 4.0 for that resource; see https://github.com/bond-lab/taboown/blob/401daaee5277b89b9fec296e73e3013007e6e006/data/taboown-dmn.xml and https://creativecommons.org/licenses/by/4.0/. The Taboo Wordnet citation is Francis Bond and Merrick Yeu Herng Choo (2021), *Taboo Wordnet*, Proceedings of the 11th Global Wordnet Conference, DOI https://doi.org/10.18653/v1/2021.gwc-1.5. The repository has no separate root LICENSE file at the reviewed first-release commit, but the XML carries an explicit resource-level licence declaration. Preserve attribution to OEWN, Princeton WordNet and Taboo Wordnet. The underlying J-Lex permission chain and exact Taboo-derived material in Boku's English-only extraction remain under review; do not infer that all underlying source rights are conclusively resolved.

Attribute the resource to the Open English WordNet project and retain the exact source revision. The canonical English WordNet citation is McCrae, Rademaker, Bond, Rudnicka and Fellbaum (2019), *English WordNet 2019: An Open-Source WordNet for English*. The reviewed README cites Taboo Wordnet as incorporated material, and the Taboo Wordnet XML separately declares CC BY 4.0. The OEWN 2022 release notes identify new links and terms from Taboo Wordnet. Preserve its citation and resource-level licence declaration alongside the Princeton and OEWN notices. The exact Taboo-derived material present in Boku's English-only subset and the underlying J-Lex permission scope remain open under LIC-13. Do not conflate OEWN's sense-linked semantic relations with morphological derivations.

### 16. Linguabase

Source: Linguabase dataset, https://huggingface.co/datasets/linguabase/linguabase  
Project information: https://www.linguabase.org/  
Citable release: https://doi.org/10.5281/zenodo.20788427  
Declared project dedication: CC0 1.0 Universal, https://creativecommons.org/publicdomain/zero/1.0/  
Attribution: Linguabase project.

Linguabase declares CC0 1.0 for its contributions. Its provenance materials also describe integration of 70+ structured sources, including third-party lexical and reference resources. The exact source-to-table mapping for the word_families table is not available in the reviewed release, and the upstream declaration does not by itself establish that every third-party input is covered by the project's dedication. Preserve the separate Linguabase source partition and its internal provenance. Keep the upstream-source and WordNet/Wiktionary questions open; see `docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md`.

### 17. CatVar 2.1 (withheld; not a distributable Boku data partition)

Source: Habash and Dorr (2003), CatVar 2.1.  
Declared licence: Open Software License 1.1 (OSL-1.1), https://opensource.org/license/osl-1-1/

CatVar is listed here for provenance transparency only. It is excluded from Boku graph JSONL and lexical-form/relation-pair fingerprint exports while its OSL-1.1 applicability and composite upstream component rights are under review. Do not include CatVar-derived records in a release or learner-facing feature unless the separate review gate is resolved. Its README identifies multiple upstream components; the OSL-1.1 declaration alone does not establish that all those components were cleared for Boku's intended use. See `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md`.

### Historical Wiktionary source-version note for CogNet dependency

The MorphyNet paper documents CogNet-based derivation enrichment. CogNet v2's paper identifies Etymological WordNet and additional Wiktionary etymological entries as direct evidence; EWN itself was mined from the 2013 English Wiktionary version. Wikimedia moved new edits from CC BY-SA 3.0 to CC BY-SA 4.0 on 2023-06-29, while older revisions remain under 3.0. The 2013 and 2021 source dates therefore predate the transition. Do not treat the current Wiktionary 4.0 policy as a retroactive licence for those historical inputs. Exact revision-level rights, EWN's own archive notice, and the CogNet/UKC/PanLex source mapping remain under LIC-15. This is a provenance caveat, not a new grant or rights clearance.

### Research notice boundary

These research-source attributions supplement the legacy notices above. They do not select a Boku distribution model, grant rights in third-party material, resolve share-alike compatibility, establish database-right permission, or approve production import. Keep the MorphyNet/UniMorph/Fixie shared derivation lineage distinct from UniMorph inflection/segmentation; keep MorphoSeg and Etymology-DB Wiktionary lineages separate; and do not infer independent corroboration from shared upstream material. All existing human/legal review gates remain in force.
