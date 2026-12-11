THIRD-PARTY DATA NOTICES

1. CMU Pronouncing Dictionary (CMUdict) and pysyllables syllable counts
The pronunciation-based syllable-count data is derived from the CMU Pronouncing Dictionary and distributed through pysyllables.
pysyllables source: https://github.com/voberoi/pysyllables
pysyllables code/package is licensed under the MIT License. The MIT notice below applies to pysyllables.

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

Underlying CMUdict data:
- Copyright (C) 1993-2015 Carnegie Mellon University.
- The exact CMUdict source chain used by pysyllables is the CMUdict 0.7b file in Alexir/CMUdict: https://github.com/Alexir/CMUdict/blob/042e84a2afdae37ab91723dd552dc52aa5616a28/cmudict-0.7b
- Audited upstream licence: https://github.com/Alexir/CMUdict/blob/042e84a2afdae37ab91723dd552dc52aa5616a28/LICENSE
- The dictionary file header identifies CMUdict 0.07 and carries the Carnegie Mellon copyright notice dated 1993-2015. The upstream README states that research and commercial use are unrestricted and requests acknowledgement of the dictionary's origin.
- CMUdict has its own BSD 3-Clause licence. The pysyllables MIT licence does not replace the underlying CMUdict terms. Any distribution containing CMUdict-derived syllable-count data must retain the CMUdict copyright notice, licence conditions, disclaimer, and requested acknowledgement. Include the upstream CMUdict LICENSE text with the distribution.
- The exact CMUdict revision used by the historical Boku import is not recorded. The current pysyllables snapshot audited here is pinned at commit e1950ac306975f5d197bca7ad5ed9b0c680b0fb2 (syllable-counts.txt blob bc56e6c7bcdf9d642fe0db789b68e67e257fea07); its download script fetches the CMUdict 0.7b file from a moving master branch. Treat this as an audit snapshot, not proof of the original import commit. Pin both source revisions and checksums before any future regeneration.

2. Brown Corpus / syllpos legacy provenance note
The syllpos README says its wordlists are taken from the Brown University Standard Corpus of Present-Day American English and that syllable counts are taken from CMUdict:
https://github.com/mewo2/syllpos

The syllpos LICENSE.md states that its code is MIT-licensed. It does not separately establish that Brown-Corpus-derived wordlists are MIT-licensed. The Brown Corpus itself is listed by NLTK as usable for non-commercial purposes only, and the Brown Corpus manual restricts printouts to bona fide non-profit research; commercial publishers and other non-academic organisations must obtain permission.

Sources:
- Brown Corpus package terms: https://github.com/nltk/nltk_data/blob/gh-pages/packages/corpora/brown.xml
- Brown Corpus manual: https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM
- NLTK dataset licence overview: https://github.com/nltk/nltk_data/blob/gh-pages/DATASET-LICENSES.md

Current Boku provenance check:
- The current word-metadata.json source declaration identifies WordNet 3.1 plus manually tagged common function words as the POS sources.
- No standalone syllpos/Brown wordlist directory is present in the current repository tree.
- Therefore the Brown reference above is retained as a legacy/unverified provenance lead, not as a confirmed current production dependency. Do not import or redistribute Brown-derived wordlists, or use them in a commercial Boku release, without written permission and a separate rights review. Remove this legacy note only after confirming that no Brown-derived data remain in the committed vocabulary or metadata.

3. WordNet lexical part-of-speech data
WordNet 3.1 lexical index data is distributed through the moos/wordnet-db project.
Source: https://github.com/moos/wordnet-db
The moos/wordnet-db README identifies the bundled database files as WordNet 3.1. Its LICENSE file is headed 'WordNet Release 3.0'; that is the heading of the upstream licence text, not the database version. The WordNet database is provided under the Princeton University WordNet license:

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

For the WordNet 3.1 database files distributed through moos/wordnet-db, also retain this upstream copyright notice: WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved. NLTK's wordnet31 package metadata lists the same Princeton permission terms for WordNet 3.1.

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


4. Google Books Ngram frequency wordlist
The Boku frequency ordering uses a filtered selection from the `david47k/top-english-wordlists` compilation, which identifies Google Books Ngram English data set version 20120701 (years 1950-2012) as its source.
Source: https://github.com/david47k/top-english-wordlists
The compilation is licensed under Creative Commons Attribution 3.0 Unported (CC BY 3.0): https://creativecommons.org/licenses/by/3.0/ . Attribution: David47k, top-english-wordlists, based on Google Books Ngram English data set version 20120701. Boku uses a filtered selection of the source list.

5. Dictionary definitions and related lexical fields
The Boku README identifies `nightblade9/simple-english-dictionary` as the immediate data source. Its README says its data files are outputs from `tusharlock10/Dictionary`. The Tushar repository's `data_maker.py` imports `nltk.corpus.wordnet` and generates definitions, hypernym context, examples, synonyms, and antonyms from WordNet synsets. NLTK's `wordnet` corpus manifest identifies that corpus as WordNet 3.0.
Sources:
- https://github.com/nightblade9/simple-english-dictionary
- https://github.com/nightblade9/simple-english-dictionary/blob/main/LICENSE
- https://github.com/tusharlock10/Dictionary
- https://github.com/tusharlock10/Dictionary/blob/master/data_maker.py
- https://github.com/tusharlock10/Dictionary/blob/master/LICENSE
- https://github.com/nltk/nltk_data/blob/gh-pages/packages/corpora/wordnet.xml
The two GitHub repositories display MIT licences for their code/packaging. Those repository-level MIT notices do not replace the Princeton WordNet licence for the underlying WordNet-derived lexical data; see section 3 above. The exact NLTK corpus build snapshot used by the upstream generator is not pinned, so retain WordNet 3.0 as the identified data source while recording the exact extraction snapshot as unknown.
