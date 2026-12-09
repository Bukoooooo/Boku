# Word-family expansion pipeline

## Purpose

Generate a separate, reproducible, reviewable candidate database of English derivational word families. The generator never edits the app, live vocabulary, metadata, or curated family data.

## Primary source

- MorphyNet English derivational file: `eng/eng.derivational.v1.tsv`
- Upstream: https://github.com/kbatsuren/MorphyNet
- Upstream-reported English derivational instances: 225,131
- License: CC BY-SA 3.0
- Citation: Khuyagbaatar Batsuren, Gábor Bella, and Fausto Giunchiglia (2021), “MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology,” SIGMORPHON 2021.
- The English-specific TSV has six columns: source word, target word, source POS, target POS, morpheme, relation type. Language is encoded by the `eng/` directory.

Only the derivational file is used. Inflectional paradigms such as *walks*, *walked*, and *walking* must remain separate and must not be mixed into derivational families. Derivational examples include *walker* and *walkable*.

## Requirements

Python 3.9 or newer. No third-party packages.

## Download source

From the repository root:

    mkdir -p data/sources build
    curl -L "https://raw.githubusercontent.com/kbatsuren/MorphyNet/main/eng/eng.derivational.v1.tsv" -o data/sources/morphynet-eng-derivational-v1.tsv

Record the downloaded file's SHA-256 when freezing a source snapshot. The generated candidate JSON records the exact source-file SHA-256 so a run can be traced to its input.

## Run

    python scripts/generate_word_families.py \
      --source data/sources/morphynet-eng-derivational-v1.tsv \
      --vocabulary vocabulary.json \
      --families word-families.json \
      --metadata word-metadata.json \
      --out build/word-family-candidates.json \
      --report build/word-family-audit.md

Optional lexical cross-check: pass `--verify-wordlist path/to/wordlist.txt` for a plain-text file with one normalized English headword per line. This is a secondary check, not a substitute for editorial review.

## Output and quality controls

- Candidate JSON includes connected components, directed relationships, source POS, target POS, morphemes, source-row provenance, Boku membership, and available Boku POS metadata.
- Identical source relationships are deduplicated. Every original TSV row number is retained in `source_rows`.
- Audit Markdown reports counts, rejected rows, and review reasons.
- Individual review flags identify forms missing from Boku, forms not found in an optional external wordlist, and words with multiple POS assignments.
- Group review flags identify unusually large connected components and components containing multiple Boku vocabulary bases.
- Existing curated family membership is retained as a distinct `curated_seed` relationship.
- New words absent from Boku are candidates, not approved dictionary entries.
- Relationships come from the source dataset, not spelling similarity. Connected components are a convenient family candidate view, but transitive links can over-merge distinct roots; inspect the directed relationships and review flags.
- The script does not generate definitions, syllables, pronunciations, or learner chunks.
- Generated data is not wired into the app. Import is a separate phase after review.

## License note

MorphyNet is CC BY-SA 3.0. Adapted relationship data must preserve attribution and comply with share-alike terms. Keep it clearly separated from Boku data under other terms until combined-dataset licensing is reviewed.

## Test

    python -m unittest discover -s tests -v
