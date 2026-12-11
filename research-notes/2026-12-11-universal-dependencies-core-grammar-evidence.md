# Universal Dependencies evidence for Boku core grammar vocabulary

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`  
Recommended source release: Universal Dependencies 2.19, released 2026-11-15  
Primary treebank: `UD_English-EWT`  
Supplementary treebank: `UD_English-Pronouns`

## Why this source matters

The current Linguabase vocabulary audit checks POS evidence from MorphyNet and the four Princeton WordNet 3.0 indexes. Those are useful for derivational vocabulary, but they are not a complete grammatical POS inventory. In particular, WordNet 3.0's indexed POS classes are noun, verb, adjective, and adverb; the MorphyNet graph is a derivational resource. A function word such as a determiner, pronoun, conjunction, preposition, auxiliary, or particle can therefore lack a MorphyNet/WordNet POS match without being linguistically unknown.

The Universal Dependencies (UD) English Web Treebank is a better complementary source for this gap. Its current treebank page identifies the available UD 2.19 release and CC BY-SA 4.0 license. It reports 254,820 words across 16,622 sentences and covers web, blog, social, review, and email genres.

Primary references:
- UD English EWT: https://universaldependencies.org/treebanks/en_ewt/
- UD English POS and feature conventions: https://universaldependencies.org/en/
- UD release 2.19 download information: https://universaldependencies.org/download.html
- UD English-Pronouns: https://universaldependencies.org/treebanks/en_pronouns/

## Useful grammatical coverage

The EWT treebank uses all 17 Universal POS categories:
`ADJ`, `ADP`, `ADV`, `AUX`, `CCONJ`, `DET`, `INTJ`, `NOUN`, `NUM`, `PART`, `PRON`, `PROPN`, `PUNCT`, `SCONJ`, `SYM`, `VERB`, and `X`.

This gives Boku a structured evidence source for the grammatical word classes that the existing derivational sources do not adequately cover:
- Pronouns: `I`, `you`, `he`, `she`, `it`, `we`, `they`, `me`, `him`, `her`, `us`, `them`, possessives, reflexives, and interrogatives.
- Determiners: `the`, `a`, `an`, `this`, `that`, `these`, `those`, `some`, `any`, `each`, `every`, `all`, and related forms.
- Auxiliaries: `be`, `do`, `have`, `can`, `could`, `will`, `would`, `shall`, `should`, `may`, `might`, and `must`.
- Adpositions, coordinating and subordinating conjunctions, particles, and interjections.

The EWT summary reports 50 pronoun lemmas, 22 determiner lemmas, and 14 auxiliary lemmas. Those are corpus-attested lemma counts, not a complete inventory of English grammar words.

## Important ambiguity and form handling

UD is contextual annotation, not a one-POS-per-spelling dictionary. The same lemma may appear with multiple tags:
- `that`, `this`, `what`, `whatever`, and `which` can be determiner or pronoun uses.
- `be`, `can`, `do`, `get`, and `have` can occur as auxiliary and lexical verb uses.
- Surface forms such as `is`, `are`, `was`, `were`, `been`, and `being` should retain their form-of/inflection evidence separately from the lemma.
- Contractions such as `don't`, `can't`, and `you're` require multiword-token and component analysis. They are not derivational family edges.

For Boku, retain a set of observed POS tags and relevant morphology features with source context/provenance. Do not flatten all observed tags into a single POS value, and do not infer that every form in a lemma's paradigm is a separate derivational family member.

## Supplementary pronoun resource

UD English-Pronouns is a small, specialized grammar-example treebank: 285 sentences, 1,640 tokens, and 1,705 syntactic words. Its focus includes independent genitives such as `hers`, `his`, `theirs`, `mine`, and `yours`. It is useful for checking specific pronoun analyses, but its small coverage makes it unsuitable as the main source for a comprehensive pronoun inventory.

## Quality limitations

The EWT documentation states that lemmas are assigned programmatically with some manual corrections, rather than fully manually verified. UPOS was converted automatically from a manually annotated non-UD scheme, with some manual corrections. The basic dependency relations received more direct manual attention than some other annotation layers. The corpus also documents known annotation issues, including free relatives sometimes being analyzed as interrogatives.

Accordingly:
- Treat EWT lemma/POS/features as contextual lexical evidence, not unquestionable dictionary truth.
- Keep ambiguous and conflicting analyses visible for review.
- Do not copy its underlying sentence text into Boku. This stage is about lexical annotations and grammar-class evidence.
- Do not use its corpus frequency as a universal frequency ranking; its genre mix is specific.
- Retain release, treebank, source row/sentence identifiers where permitted, and exact source provenance.

## Licensing

The UD English EWT and English-Pronouns treebank pages identify CC BY-SA 4.0. Any adapted annotation data distributed with Boku must retain appropriate attribution and comply with the applicable ShareAlike terms. The EWT page separately notes that underlying texts originate from the LDC English Web Treebank and may have their own copyright status. Do not treat the annotation license as permission to redistribute the original sentence texts.

Before adding the source to the automated pipeline:
1. Download the official UD 2.19 release.
2. Pin the archive revision and SHA-256 in the workflow.
3. Extract only the required English-EWT and English-Pronouns annotation files.
4. Audit lemma, UPOS, FEATS, tokenization, multiword tokens, and source provenance.
5. Keep the resulting POS evidence in a separate grammatical-lexicon layer, not in the derivational graph.
6. Confirm attribution and ShareAlike notices in any distributed derived dataset.

## Recommended Boku architecture

Create a separate **Core Grammar & Function Words** vocabulary topic, backed by canonical WordCards. Keep grammatical classification independent from derivational families.

Each word record should support:
- One canonical lemma and its own WordCard.
- Multiple observed grammatical POS tags where justified.
- Inflected surface forms linked through a form-of/inflection layer.
- Contraction surface forms linked to their expanded components.
- Evidence source, release, row/context identifier, and review status.
- Human review before learner-facing inclusion.

This avoids a major false negative in the current pipeline: lack of MorphyNet/WordNet POS evidence must not exclude core grammatical words from Boku.

## Status

This is a source-evaluation and architecture recommendation only. UD 2.19 has not yet been downloaded, checksummed, integrated, or used to approve any Boku vocabulary. No vocabulary entries, POS assignments, or family relationships were approved by this note. `main`, the website-development branch, and the live site remain untouched.
