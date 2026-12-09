# Word-family expansion pipeline

## Purpose
Generate a separate, reviewable candidate database of English derivational word families. The generator never edits the app or live data files.

## Primary source
- MorphyNet English derivational file: eng/eng.derivational.v1.tsv
- Upstream: https://github.com/kbatsuren/MorphyNet
- Upstream-reported English derivational instances: 225,131
- License: CC BY-SA 3.0
- Citation: Khuyagbaatar Batsuren, Gábor Bella, and Fausto Giunchiglia (2021), “MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology,” SIGMORPHON 2021.
- The English-specific TSV has six columns: source word, target word, source POS, target POS, morpheme, relation type. Language is encoded by the eng/ directory.

Only the derivational file is used. Inflectional paradigms must not be mixed into derivational families.

## Requirements
Python 3.9 or newer. No third-party packages.

## Download source
From the repository root:

    mkdir -p data/sources build
    curl -L "https://raw.githubusercontent.com/kbatsuren/MorphyNet/main/eng/eng.derivational.v1.tsv" -o data/sources/morphynet-eng-derivational-v1.tsv

Record the downloaded file's SHA-256 in the research log when freezing a source snapshot.

## Run

    python scripts/generate_word_families.py \
      --source data/sources/morphynet-eng-derivational-v1.tsv \
      --vocabulary vocabulary.json \
      --families word-families.json \
      --metadata word-metadata.json \
      --out build/word-family-candidates.json \
      --report build/word-family-audit.md

Optional lexical cross-check: pass --verify-wordlist path/to/wordlist.txt for a plain-text file with one normalized English headword per line. This is a secondary check, not a substitute for editorial review.

## Output and safety
- Candidate JSON includes components, directed relationships, source POS, target POS, morphemes, Boku membership, and available Boku POS metadata.
- Audit Markdown reports counts and review rules.
- Existing curated family membership is retained as a distinct curated_seed relationship.
- New words absent from Boku are marked source_attested_not_in_boku, not automatically approved.
- Connected components can combine several candidate bases. Inspect base_candidates and unusually large groups before importing.
- The script does not generate definitions, syllables, pronunciations, or learner chunks.
- Generated data is not wired into the app. Import is a separate phase after review.

## License note
MorphyNet is CC BY-SA 3.0. Adapted relationship data must preserve attribution and comply with share-alike terms. Keep it clearly separated from Boku data under other terms until combined-dataset licensing is reviewed.

## Test

    python -m unittest discover -s tests -v
