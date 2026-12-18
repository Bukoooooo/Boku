# Dictionary PDF Source Review — 2026-12-18

## Scope

This review identifies the five unique dictionary PDFs found in the private Hugging Face repository `Gwizdo/Boku-Datasets` (six paths, with the Easy Read PDF duplicated byte-for-byte). It combines the repository metadata/OCR audit with public bibliographic records. It does not reproduce dictionary definitions and does not approve any bulk import.

Hugging Face revision audited: `c45d802690ddd62a83dcc2abe3a25fe7432d18cd`.

## Source-by-source findings

| Repository file | Identified source | Bibliographic details | Extraction status | Research value |
|---|---|---|---|---|
| `websterscomplete00webs.pdf` | *Webster's Complete Dictionary of the English Language* | Noah Webster; George Bell & Sons, London; 1886; 1,938 pages. | Strong text layer on almost all pages. | Highest priority for broad headword, POS, and sense coverage. |
| `webstersinternat01webs.pdf` | *Webster's International Dictionary of the English Language*, Volume I | Noah Webster; revised/enlarged under Noah Porter; George Bell & Sons, London; 1907; 1,070 pages. Title identifies the 1864, 1879, and 1884 issues. | Strong text layer on almost all pages. | Highest priority for broad senses, POS, and historical usage. |
| `webstersreliable00webs.pdf` | *Webster's Reliable Dictionary for Home, School and Office* | Noah Webster; edited by Thomas Herbert Russell; Saalfield Publishing Company, Akron, Ohio; 1911; 760 pages. | Mostly extractable, with some image-only pages. | Useful secondary comparison and possible simpler/general-use vocabulary coverage. |
| Easy Read PDF (two identical repository paths) | *Easy Read Wales Definitions Dictionary* | Learning Disability Wales / Easy Read Wales; July 2019; Laura Griffiths is identified as Accessible Information Officer in the organisation's release announcement; 94 pages. | Primarily image-based in this repository copy; OCR samples were generally strong. | Useful as a source-discovery aid for accessible explanations, but not a comprehensive general-English dictionary. |
| `largedictionary.pdf` | Not identified | PDF metadata has no title or author; creation metadata alone is not reliable evidence of publication date. 926 pages. | No text layer; OCR required. | Potentially valuable, but cannot be prioritised until the title page, publisher, edition, and rights are identified. |

## Public bibliographic and rights evidence

### Webster's Complete Dictionary

Wikimedia Commons identifies the exact Internet Archive item as an 1886 London edition published by George Bell & Sons, authored by Noah Webster, and marks the work public domain in the United States because it predates 1931. The page also explains that works hosted on Commons must be out of copyright in both the United States and the source country.

Source: https://commons.wikimedia.org/wiki/File:Webster%27s_complete_dictionary_of_the_English_language_(IA_websterscomplete00webs).pdf

Open Library independently records the 1886 edition and George Bell & Sons as publisher:
https://openlibrary.org/books/OL22896558M/Webster%27s_complete_dictionary_of_the_English_language

### Webster's International Dictionary

The exact Internet Archive item is identified by Wikimedia Commons as Volume I, published in London by George Bell & Sons in 1907, and marked public domain in the United States. Its title describes the 1864, 1879, and 1884 issues and revision under Noah Porter.

Source: https://commons.wikimedia.org/wiki/File:Webster%27s_Unabridged_Dictionary_Volume_I.pdf

The Library of Congress catalog also identifies the related International Dictionary edition and its historical publication details:
https://www.loc.gov/item/98001281/

### Webster's Reliable Dictionary

The Library of Congress identifies the exact title, Noah Webster, editor Thomas Herbert Russell, Saalfield Publishing Company, Akron, Ohio, circa 1911, and states that the book is in the public domain and free to use and reuse. Wikimedia Commons identifies the matching Internet Archive identifier and the 1911 publication.

Sources:
- https://www.loc.gov/item/11016985/
- https://commons.wikimedia.org/wiki/File:Webster%27s_reliable_dictionary_for_home%2C_school_and_office_(IA_webstersreliable00webs).pdf

### Easy Read Wales Definitions Dictionary

The public PDF identifies itself as the July 2019 *Easy Read Wales Definitions Dictionary*. Learning Disability Wales explains that the resource is an A–Z collection of definitions developed over many years to help producers of Easy Read information explain difficult words and terms. Its release announcement says it was made free to people producing Easy Read information; this is not, by itself, a blanket licence for copying or redistributing the definitions in a general commercial dictionary.

Sources:
- PDF: https://www.ldw.org.uk/wp-content/uploads/2019/06/Easy-Read-Definitions-Dictionary-1.pdf
- Release announcement: https://www.ldw.org.uk/learning-disability-wales-releases-free-dictionary-of-easy-read-definitions/
- Resource page: https://www.ldw.org.uk/easy-read-wales/er-resources/

Research implication: treat this as a potentially useful reference for identifying difficult terms and understanding accessible-definition style. Do not bulk-copy its definitions into Boku. Seek explicit permission for any intended reuse beyond the stated Easy Read purpose.

### Unidentified Large Dictionary

The PDF has no useful title/author metadata in the inventory. A 926-page count and a PDF producer string do not identify the underlying work. The OCR probe establishes that text can be recognised on sampled pages, but it does not establish the book's identity, publication date, or rights. Keep it quarantined from extraction/import decisions until the title and copyright pages can be identified.

## Extraction findings and caveats

- The extraction probe found 6 PDF paths but only 5 unique files; the duplicate Easy Read paths have the same SHA-256.
- Webster's Complete and International have the strongest text extraction and many detectable POS abbreviation signals.
- Webster's Reliable is also substantially extractable.
- The Easy Read and Large Dictionary PDFs need OCR for most/all pages.
- OCR confidence is sample-specific. It is not a guarantee of whole-book accuracy.
- The prior extraction report's page counts differ slightly from the initial inventory because the two probes use different PDF libraries and thresholds for what counts as meaningful extractable text. Use per-tool metrics only with their method stated.
- No full entry parser has yet been validated. Counts of POS abbreviations or etymology markers do not prove that headwords, senses, or sub-senses have been correctly segmented.
- The PDFs' source texts were processed transiently for diagnostics; the artifacts contain aggregate metrics rather than definitions or OCR text.

## Recommended research order

1. Validate entry segmentation on a representative sample from Webster's Complete and International.
2. Compare a stratified sample of 500 existing Boku headwords against those two dictionaries, measuring likely additional POS and sense coverage without exporting source definitions.
3. Use Webster's Reliable as a corroborating source where it provides an independent edition/entry.
4. Keep Easy Read as a discovery/style reference unless a suitable reuse permission is obtained.
5. Identify the Large Dictionary before spending time on whole-book OCR.
6. Build a source-aware sense schema and review queue before any candidate meanings are proposed for Boku.

## Release and import status

Research only. No dictionary definitions have been imported into `vocabulary.json`, and no changes have been made to the live website or `main` branch. Any candidate sense must retain source/edition/page provenance, POS, sense identity, confidence, rights status, and human-review state.
