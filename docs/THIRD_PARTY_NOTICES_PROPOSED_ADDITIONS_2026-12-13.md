# Proposed additions to THIRD_PARTY_NOTICES.md

Research record. The CMU Pronouncing Dictionary notice, top-English CC BY 3.0 attribution, and both repository-level MIT notices for the Simple English Dictionary data chain have now been inserted into `THIRD_PARTY_NOTICES.md` on this research branch. The underlying Dropbox-origin dictionary corpus still requires rights confirmation; adding repository notices does not clear the corpus for redistribution.

## 1. Google Books Ngram-derived top-English word lists

Boku's frequency ordering uses the compilation from:

- Project: `top-english-wordlists`
- Repository: https://github.com/david47k/top-english-wordlists
- Reviewed revision: `b7585f32cee8e140001054ad5b0bbf373245c360`
- Underlying data identified by upstream README: Google Books Ngram English dataset, version 20120701, years 1950-2012.
- Compilation licence stated by upstream README: Creative Commons Attribution 3.0 Unported (CC BY 3.0), https://creativecommons.org/licenses/by/3.0/

Suggested attribution: "Frequency ordering is derived from the top-English-wordlists compilation by the top-english-wordlists project, based on Google Books Ngram English data (20120701, 1950-2012). Used and modified for Boku. Licensed by the upstream compilation under CC BY 3.0: https://creativecommons.org/licenses/by/3.0/. Source: https://github.com/david47k/top-english-wordlists (reviewed revision b7585f32cee8e140001054ad5b0bbf373245c360)."

The upstream README is the source of the CC BY 3.0 declaration; no root LICENSE file was found at the reviewed repository revision.

## 2. CMU Pronouncing Dictionary

Boku's current notice identifies pysyllables, which describes its syllable dictionary as derived from the CMU Pronouncing Dictionary. The CMU dictionary carries a separate Carnegie Mellon University redistribution notice. Include the following notice alongside, not instead of, the pysyllables MIT notice:

Copyright (C) 1993-2015 Carnegie Mellon University. All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer. The contents of this file are deemed to be source code.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

This work was supported in part by funding from the Defense Advanced Research Projects Agency, the Office of Naval Research and the National Science Foundation of the United States of America, and by member companies of the Carnegie Mellon Sphinx Speech Consortium. We acknowledge the contributions of many volunteers to the expansion and improvement of this dictionary.

THIS SOFTWARE IS PROVIDED BY CARNEGIE MELLON UNIVERSITY "AS IS" AND ANY EXPRESSED OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL CARNEGIE MELLON UNIVERSITY NOR ITS EMPLOYEES BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

Source: https://github.com/cmusphinx/cmudict/blob/master/LICENSE

## 3. Simple English Dictionary data chain

Two repositories publish MIT licences:

- `nightblade9/simple-english-dictionary`, reviewed revision `f862723761f803c1f4dbc9ac1e632a07dbcc8255`, copyright (c) 2021 nightblade9. Its README says its JSON files are outputs from `tusharlock10/Dictionary`.
- `tusharlock10/Dictionary`, reviewed revision `feb3a96c0c32c82bf24d633f628e18839d88a3e6`, copyright (c) 2019 Tushar Jain.

Both repositories publish an MIT licence. Their complete MIT licence texts should be reproduced if their licensed material is redistributed:

### MIT notice for nightblade9/simple-english-dictionary

Copyright (c) 2021 nightblade9

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

### MIT notice for tusharlock10/Dictionary

Copyright (c) 2019 Tushar Jain

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Data provenance caution: the Simple English Dictionary README says the data were repackaged from the Tushar Dictionary repository and that the original files had been uploaded to Dropbox. Repository-level MIT notices do not independently prove that every imported dictionary entry was authored by the repository owner or that all upstream data rights were cleared. Have a rights reviewer confirm the licence scope for the corpus before adding these notices as a representation that the bundled dictionary data are cleared.

## Release notes

- Do not replace any existing notices.
- Do not add a Boku-wide licence based on these source licences.
- Keep source-level provenance and modification history.
- This draft does not clear CC BY-SA 3.0, OSL 1.1 or other research datasets for public distribution.
