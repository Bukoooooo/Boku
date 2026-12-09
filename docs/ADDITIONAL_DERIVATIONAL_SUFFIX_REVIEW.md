# Second batch of derivational suffix and compound-element classifications

**Status:** first-pass form-level classification only. No edge approvals or production changes.

This batch adds 32 high-frequency suffix labels or suffix-like second elements. The classification deliberately distinguishes bound suffixes from free compound elements and layered formations.

| Form | Classification | Main sense / caution |
|---|---|---|
| `-ate` | Multisense derivational / bound form | Causative verbs and some adjective/noun formations; some stems are bound. |
| `-ward` | Directional suffix | Direction, orientation, or movement toward a place/state. |
| `-proof` | Protective suffix | Protecting against or not damaged by the named thing. |
| `-istic` | Layered adjective suffix | Often related to `-ist/-ism + -ic`; check immediate base. |
| `-ify` | Causative verb suffix | Make, cause to become, or render. |
| `-ery` | Noun suffix | Place, activity, practice, collection, or occupation. |
| `-ification` | Layered nominal suffix | Usually `-ify + -ation`; verify immediate base. |
| `-oid` | Similative suffix | Resembling, shaped like, or having the appearance of. |
| `-ary` | Multisense suffix | Relating to; also person/place/function nouns. |
| `-head` | Historical derivational suffix | State or condition; now survives mainly in *godhead* and *maidenhead*. |
| `-ware` | Multisense suffix/compound element | Traditional compound use in *glassware*; productive computing suffix in *software*, *malware*, etc. |
| `-isation` | Spelling-variant layered suffix | British spelling of `-ization`, usually process/result nouns. |
| `-ry` | Noun suffix | State, practice, occupation, collective, or place. |
| `-cy` | Abstract noun suffix | State, condition, quality, or office. |
| `-ial` | Adjectival suffix variant | Relating to or characterized by; often stem changes. |
| `-ese` | Nationality/language suffix | Nationality, language, or cultural association. |
| `-ette` | Evaluative diminutive suffix | Small size, imitation, or historical feminine formation. |
| `-scape` | Compound element | Scene/view/environment in formations such as *landscape*. |
| `-worthy` | Free compound element | Independent adjective meaning deserving of. |
| `-esque` | Similative suffix | In the style or manner of, or resembling. |
| `-ance` | Abstract noun suffix | Action, process, state, or result. |
| `-ine` | Multisense suffix | Chemical, biological, adjective, and noun formations; requires sense review. |
| `-ant` | Multisense participial/agent suffix | Agent/person nouns and adjectives; distinguish participles. |
| `-wards` | Directional adverbial variant | Directional adverb ending related to `-ward`; final `-s` is not a separate derivational suffix. |
| `-ence` | Abstract noun suffix | Action, state, quality, or result; often alternates with `-ance`. |
| `-ible` | Adjectival suffix | Capable of, fit for, or able to be. |
| `-ory` | Multisense suffix | Adjectives relating to/serving a function; nouns denoting places/things. |
| `-ster` | Agentive/evaluative suffix | Person associated with an activity or role, sometimes pejorative. |
| `-ase` | Technical enzyme suffix | Enzyme names, often from the substance on which the enzyme acts. |
| `-th` | Mixed derivational/inflectional suffix | Abstract nouns such as *warmth* and ordinal inflection such as *fourth*. |
| `-itis` | Medical suffix | Inflammation of the named organ or tissue. |
| `-ome` | Technical complete-set suffix | Complete set/totality, especially in biology (*genome*, *proteome*). |

## Evidence

- ELT Concourse, suffix semantic functions: <https://www.eltconcourse.com/training/inservice/lexicogrammar/wordformation.html>
- Cambridge Dictionary, common suffixes: <https://dictionary.cambridge.org/grammar/british-grammar/suffixes>
- NCBI Bookshelf, common medical suffixes: <https://www.ncbi.nlm.nih.gov/sites/books/NBK607453/>
- Taber's Medical Dictionary, `-ase`: <https://www.tabers.com/tabersonline/view/Tabers-Dictionary/753204/all/_ase>
- Taber's Medical Dictionary, `-ome`: <https://www.tabers.com/tabersonline/view/Tabers-Dictionary/763666/all/_ome>
- Cambridge Grammar of the English Language, evaluative morphology and `-ette`: <https://content.fimsschools.com/academy.fims.org.pk/The%20Cambridge%20Grammar%20of%20the%20English%20Language.pdf#page=1687>
- Chambers's Twentieth Century Dictionary (1908), suffix entries: <https://en.wikisource.org/wiki/Chambers%27s_Twentieth_Century_Dictionary_1908/Prefixes_and_Suffixes>
- Lund University, Academic Writing in English, suffix spelling: <https://www.awelu.lu.se/language/spelling/english-spelling-rules/>

## Safeguards

- The labels `-scape` and `-worthy` are treated as compound elements; `-ware` retains both compound and suffixal uses. `-proof` is a protective suffix, while `-head` is a historical state/condition suffix with restricted survivors.
- Layered forms such as `-ification`, `-isation`, and `-istic` require immediate-base review.
- `-th` separates abstract noun derivation from ordinal inflection.
- Technical suffixes such as `-ase`, `-itis`, and `-ome` remain domain-specific.
- All matching source edges remain pending individual review. No source edge is added, deleted, or approved.


## Third batch: high-frequency suffix senses and compound elements

Eleven additional labels have now been classified from the high-frequency MorphyNet inventory:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-ess` | Gendered person-noun suffix | Female person/animal forms; many occupational pairs are now dated or avoided in favor of gender-neutral terms. |
| `-some` | Multisense suffix | Adjectives meaning characterized by/tending to; collective nouns with numerals. Keep separate from Greek combining form `-some` meaning body. |
| `-ise` | Multisense suffix / spelling variant | Often a British spelling variant of verb-forming `-ize`, but also a distinct noun suffix in some French loanwords; some words ending in -ise have no separable suffix. |
| `-wise` | Adverb-forming suffix | Manner, direction, position, and informal "with reference to" use. |
| `-en` | Derivational and inflectional homonyms | Verb-forming, material/source adjectives, past participles, and a few plural forms must be separated. |
| `-ite` | Highly multisense suffix | Inhabitants/adherents, minerals/fossils, salts, products, biological divisions, and some adjectives. |
| `-dom` | Noun-forming suffix | State/condition, rank/territory, or collective group. |
| `-ling` | Multisense noun/adverb suffix | Diminutive/young, associated person or thing (sometimes pejorative), and a separate adverbial sense. |
| `-ical` | Variant/layered adjective suffix | Often a variant of `-ic` or a combination of `-ic + -al`; meanings can differ. |
| `-let` | Diminutive noun suffix | Small item; some specialized body-worn item formations. |
| `-man` | Free compound element | Independent second element in compounds, not a bound suffix. Gender-marked role names need modern usage review. |

Evidence includes Oxford Advanced Learner's Dictionary, Collins English Dictionary, American Heritage Dictionary, and Cambridge grammar resources. The per-label references are stored in `derivational_suffixes_reviewed.json`.

The classifications are form-level only. In particular, the `-en`, `-ite`, `-some`, and `-ise` labels are too polysemous for a spelling-only rule. The `-man` label is explicitly marked as a free compound element, not derivational suffixation. All associated edge records remain unapproved and require individual review.


## Additional reviewed suffix and compound-element forms in the inventory

The current reviewed suffix inventory also contains 11 additional forms with their own source-specific classifications:

| Form | Classification | Caution |
|---|---|---|
| `-ess` | Gendered person-noun suffix | Restricted and increasingly marked; do not assume every -ess ending is morphological. |
| `-some` | Multisense derivational suffix | Native adjective/noun-forming senses; distinguish Greek combining-form -some meaning body. |
| `-ise` | Multisense suffix/spelling variant | Often British -ize variant, but also occurs in distinct loanword nouns and accidental endings. |
| `-wise` | Adverb-forming multisense suffix | Manner/direction and informal 'with reference to' senses. |
| `-en` | Mixed derivational/inflectional suffix | Verb-forming, material adjective, past participle, and limited plural functions must be separated. |
| `-ite` | Highly multisense noun/adjective suffix | Inhabitants/adherents, minerals, chemical salts, products, and other learned formations. |
| `-dom` | Noun-forming status/domain suffix | State, rank, territory, or collective. |
| `-ling` | Multisense noun/adverb suffix | Diminutive/young being, associated person, and separate adverbial senses. |
| `-ical` | Variant/layered adjective suffix | Often related to -ic or -ic + -al; contrasts such as historic/historical need immediate-base review. |
| `-let` | Diminutive noun suffix | Small object or being; also body-part article formations. |
| `-man` | Free compound element | A lexical second element in compounds, not a bound suffix; gender and contemporary usage require care. |

Evidence for these records is individually linked in the source map in `data/research/derivational_suffixes_reviewed.json`, including Oxford Learner's Dictionaries, Collins, the American Heritage Dictionary, and the Oxford Guide to English Grammar.

The reviewed suffix inventory now contains 74 unique labels in total. The first 31 common forms, the second batch of 32, and these 11 additional forms remain form-level classifications only; all corresponding edges still require individual review.


## Fourth batch: high-frequency multisense suffixes

Two further suffix labels have been classified:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-ous` | Multisense adjective-forming suffix | Commonly forms adjectives meaning having, full of, or characterized by a quality. Also has a specialized chemical sense marking the lower of two possible valence states relative to `-ic`. The spellings `-ious`, `-eous`, and `-uous` are variants in established formations, not automatic evidence of a productive suffix on every matching word. |
| `-age` | Multisense nominal suffix | Nouns denoting action/result, state/condition, collection/group, amount, cost, or place. It attaches mainly to nouns and verbs, occasionally adjectives; many formations are lexicalized and the suffix is not uniformly productive. |

Evidence: Oxford Advanced Learner's Dictionary entries for [`-ous`](https://www.oxfordlearnersdictionaries.com/definition/english/ous) and [`-age`](https://www.oxfordlearnersdictionaries.com/definition/english/age_2), Collins English Dictionary's [`-ous`](https://www.collinsdictionary.com/dictionary/english/ous), and *The Cambridge Grammar of the English Language* discussion of `-age` nominalisations.

The MorphyNet inventory contains 271 source edge records labelled `-ous` and 261 labelled `-age`. These are source-record counts only, not counts of verified formations. The classifications deliberately do not add automatic positive edge-triage rules: each edge must still establish the target sense, source meaning, and immediate derivational base. In particular, chemistry-specific `-ous` formations and lexicalized or location/measure `-age` formations need individual review.

All associated edge decisions remain pending. No edge or production data is approved or changed by this form-level update.


## Fifth batch: nationality, familiar diminutive, and inflection-sensitive endings

Three high-frequency labels have been classified, with deliberately different safeguards:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-an` | Multisense noun/adjective suffix | Origin, association, or characteristic (including inhabitants and adherents); also specialist/person nouns. Keep the separately annotated `-ian` label distinct and review proper-name bases. |
| `-ie` | Multisense hypocoristic/diminutive suffix | Familiar, affectionate, jocular, or diminutive nouns and names; some colloquial person/thing nouns. Variants `-y` and `-ey` overlap. Name shortening and clipping often occur before suffixation. |
| `-s` | Mixed inflectional and lexicalized ending | Primarily plural noun and third-person singular present verb inflection. Possessive `-'s` is a separate clitic-like construction. Limited lexicalized/familiarity uses exist, so individual words must be checked. |

Evidence: Oxford Advanced Learner's Dictionary [`-an`](https://www.oxfordlearnersdictionaries.com/definition/english/an_2), Cambridge Grammar Today's [nationality and language forms](https://dictionary.cambridge.org/grammar/british-grammar/nationalities-languages-countries-and-regions), and the World English Historical Dictionary [`-an`](https://www.wehd.com/3/-an.html); the Dictionary of the Scots Language [`-ie`](https://www.dsl.ac.uk/entry/snd/ie) and the scholarly article [*On the Diminutive in English*](https://litere.uvt.ro/publicatii/BAS/pdf/no/bas_2011_articles/27%20321-332.pdf); Cambridge Grammar Today's [verb forms](https://dictionary.cambridge.org/grammar/british-grammar/verbs-forms), [possessives](https://dictionary.cambridge.org/grammar/british-grammar/possessives), and *The Cambridge Guide to English Usage* discussion of `-s`.

The current MorphyNet inventory contains 254 source edge records labelled `-an`, 335 labelled `-ie`, and 327 labelled `-s`. These are annotation counts, not verified derivations. The automated triage rules are intentionally conservative: `-an` and `-ie` routes go to sense review, while verb-to-verb `-s` is flagged as likely inflectional and other supported POS patterns require sense review. No positive automatic edge rule is added for these three forms.

All source relationships remain subject to individual human review. No edge is approved and no production vocabulary or family data is modified.


## Sixth batch: geographic, clothing, scandal, and spatial suffixes

Five further high-frequency forms have been classified:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-wide` | Adjectival/adverbial suffix | Throughout the whole of a specified area, organization, or thing. |
| `-free` | Adjectival suffix / free compound element | Without or free from the base; a separate no-charge sense occurs in forms such as `rent-free`. |
| `-wear` | Productive compound-forming suffixoid | Forms clothing-category nouns from noun, verb, and adjective bases. Scholarly analysis notes the boundary between compound, affix, and affixoid is debated. |
| `-gate` | Productive scandal-naming suffix | A modern suffix reanalyzed from `Watergate`, used to name scandals or controversies. Many formations are nonce or ephemeral. |
| `-most` | Spatial superlative suffix | Furthest in a specified direction or position; historical `-mest`, not the independent word `most` or regular `-est`. |

Evidence: Oxford Advanced Learner's Dictionary [`-wide`](https://www.oxfordlearnersdictionaries.com/definition/english/wide_1) and [`-most`](https://www.oxfordlearnersdictionaries.com/definition/english/most_2); Cambridge Dictionary [`-free`](https://dictionary.cambridge.org/dictionary/english/free); Dana Cohen (2020), “Activewear and other vaguer y: A morphological perspective on aggregate-mass,” in *Mass and Count in Linguistics, Philosophy, and Cognitive Science*, pp. 37–58; Cambridge Dictionary blog [“Words of Watergate: Part 2”](https://dictionaryblog.cambridge.org/2013/01/28/words-of-watergate-part-2/) and Etymonline [`-gate`](https://www.etymonline.com/word/-gate).

The MorphyNet inventory contains 106 source records labelled `-wide`, 93 labelled `-free`, 99 labelled `-wear`, 82 labelled `-gate`, and 73 labelled `-most`. These 453 records are annotation counts, not verified relationships. The automated triage rules send all supported POS patterns to sense review. In particular, the -wear boundary between compounding and suffixation, the two senses of -free, scandal semantics for -gate, and spatial superlative semantics for -most must be checked edge by edge.

All edge decisions remain pending. No source graph or production data is modified.


## Seventh batch: technical, historical, surname, and compound-forming endings

Ten further high-frequency labels have been classified. Several are not ordinary bound suffixes:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-in` | Technical chemical noun suffix | Names certain compounds, proteins, enzymes, hormones, cell components, antibodies, and pharmaceuticals; specialized rather than general-purpose. |
| `-le` | Historical homonymous suffixes | Several distinct histories and functions: diminutive, instrumental/agentive, adjectival, and frequentative/diminutive verb patterns. The spelling alone is not one morpheme. |
| `-o` | Colloquial and clipping suffix | Informal shortenings and slang/familiarity formations; clipping and suffixation must be separated. |
| `-son` | Patronymic/matronymic surname suffix | Forms surnames from personal names; often inherited and no longer semantically transparent for current bearers. |
| `-woman` | Gendered free compound/combining element | Role and profession compounds; not a bound suffix. Gender-neutral role terms are often preferred in contemporary usage. |
| `-ville` | Toponymic/informal locative suffixoid | Real place names and playful nonce names for a place, condition, or situation. |
| `-work` | Free compound element | The independent noun `work` as a second element in activity, product, material, or result compounds. |
| `-land` | Free geographic compound element | The independent noun `land` in compounds and place names; not a general bound suffix. |
| `-side` | Locative compound-forming suffixoid | Nouns, adjectives, and adverbs denoting an area alongside or a position relative to a landmark/boundary; compound/suffixoid boundary retained. |
| `-fest` | Event-forming combining form | From German `Fest`, used for festivals, gatherings, special occasions, and colloquial event names. |

Evidence: Taber's Medical Dictionary [`-in`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/758447/all/_in); World English Historical Dictionary [`-le`](https://wehd.com/53/-le.html), Etymonline [`-le`](https://www.etymonline.com/word/-le), and the scholarly article [*On the Diminutive in English*](https://litere.uvt.ro/publicatii/BAS/pdf/no/bas_2011_articles/27%20321-332.pdf); Collins [`-o`](https://www.collinsdictionary.com/us/dictionary/english/o), Etymonline [`-o`](https://www.etymonline.com/word/-o), and Elisa Mattiello, [*An Introduction to English Slang*](https://arpi.unipi.it/retrieve/e0d6c926-ccc9-fcf8-e053-d805fe0aa794/An%20Introduction%20to%20English%20Slang_2008.pdf); *The Oxford Dictionary of Family Names in Britain and Ireland* and the BMJ article [“Medical patronymics, metronymics, and papponymics”](https://www.bmj.com/content/376/bmj.o437); Collins [`-woman`](https://www.collinsdictionary.com/us/dictionary/english/woman) and *The Cambridge Grammar of the English Language*; Cambridge [`-ville`](https://dictionary.cambridge.org/dictionary/english/ville), Collins [`-ville`](https://www.collinsdictionary.com/us/dictionary/english/ville), and Etymonline; Cambridge's [compound-word guidance](https://dictionary.cambridge.org/grammar/british-grammar/compound-words) and Oxford's [land](https://www.oxfordlearnersdictionaries.com/definition/english/land_1) entry; Oxford [`-fest`](https://www.oxfordlearnersdictionaries.com/us/definition/american_english/fest), Etymonline [`-fest`](https://www.etymonline.com/word/-fest), and Mattiello's discussion of the combining form.

The MorphyNet inventory contains 125 source records labelled `-in`, 110 `-le`, 106 `-o`, 103 `-son`, 100 `-woman`, 94 `-ville`, 93 `-work`, 89 `-land`, 89 `-side`, and 76 `-fest`. These 985 source records are annotation counts, not verified relationships. The automated triage rules send supported POS patterns to sense review; no positive automatic edge rule is added. Free compound elements, historical homonyms, clippings, proper names, and specialist terminology require individual inspection.

All edge decisions remain pending. No production vocabulary, family graph, or live application data is modified.


## Eighth batch: common verb, noun, and specialist suffixes

Eight further forms have been classified:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-fy` | Causative/inchoative verb suffix | Make, cause to become, or become. Keep separately labelled `-ify` distinct and preserve stem changes. |
| `-tion` | Abstract noun-forming suffix | Action, process, state, condition, or result. Distinguish `-tion` from `-ation`, `-sion`, and `-ion`; stems may be Latinate or altered. |
| `-eer` | Agent/association suffix | A person connected with or doing an activity; also occurs in some often-disapproving verbs and back-formations. |
| `-ics` | Field/activity/quality noun suffix | Names fields, sciences, arts, practices, activities, and properties. Field names usually take singular agreement; other senses may be plural. |
| `-ative` | Tendency/relation adjective suffix | Doing or tending to do, or of/relating to/serving a function. Often layered `-ate + -ive`. |
| `-arian` | Person/adherent noun and adjective suffix | Belief, practice, advocacy, or association; often layered `-ary + -an`. |
| `-iform` | Adjectival shape combining form | Normally `-i- + -form`, meaning shaped like, resembling, or having a specified number of forms. |
| `-osis` | Process/condition noun suffix | Process, state, condition, formation, or increase; common in medical/scientific terms but not limited to disease. |

Evidence: Oxford [`-fy`](https://www.oxfordlearnersdictionaries.com/definition/english/fy), Collins [`-tion`](https://www.collinsdictionary.com/dictionary/english/tion), Oxford [`-eer`](https://www.oxfordlearnersdictionaries.com/definition/english/eer), Cambridge [`-ics`](https://dictionary.cambridge.org/dictionary/english/ics) and Stahlke, Cheng, and Sung (2007), [“English nominalizations in /-s/”](https://www.tandfonline.com/doi/pdf/10.1080/00437956.2007.11432573); Oxford [`-ative`](https://www.oxfordlearnersdictionaries.com/definition/english/ative) and Collins [`-ative`](https://www.collinsdictionary.com/us/dictionary/english/ative); Collins [`-arian`](https://www.collinsdictionary.com/dictionary/english/arian); Collins [`-form`](https://www.collinsdictionary.com/dictionary/english/form) and Etymonline [`-form`](https://www.etymonline.com/word/-form); Taber's [`-osis`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/736397/0/_osis) and Collins [`-osis`](https://www.collinsdictionary.com/dictionary/english/osis).

The MorphyNet inventory contains 60 source records labelled `-fy`, 60 `-tion`, 54 `-eer`, 54 `-ics`, 53 `-ative`, 52 `-arian`, 51 `-iform`, and 42 `-osis`. These 426 records are source annotations, not verified relationships. All supported POS patterns are routed to sense review rather than positive automatic triage because of stem alternations, layered morphology, semantic variation, and specialized terminology.

All human decisions remain pending. No edge approval or production approval is granted by this form-level classification.


## Ninth batch: historical, technical, and modern combining elements

Ten additional labels have been classified, preserving their different morphological statuses:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-kin` | Historical diminutive suffix | Small/familiar noun or name; limited today. The homonymous free element `kin` in `otherkin` means kind/community and is a separate analysis. |
| `-ium` | Technical Latinized noun suffix | Chemical elements, positive ions, biological structures, and other Latinized technical nouns. |
| `-iferous` | Adjectival bearing combining form | Bearing, having, or producing; normally includes linking `-i-`. |
| `-ferous` | Adjectival bearing combining form | Bearing, producing, yielding, containing, or conveying; related to but kept separate from `-iferous`. |
| `-phile` | Person/thing affinity combining form | A person or thing with strong liking, enthusiasm, or affinity; variants include `-phil` and `-ophile`. |
| `-ure` | Multisense abstract noun suffix | Action, process, result, product, state, function, office, rank, or collective body; often inherited or lexicalized. |
| `-athon` | Event-forming suffix/libfix | A prolonged activity, contest, gathering, or event; released from `marathon`. Academic morphology also analyses it as a libfix. |
| `-core` | Modern style/genre combining form | Music genres and, increasingly, clothing, fashion, art, and internet aesthetics; reanalysed from `hardcore`. |
| `-ual` | Historical/allomorphic adjective ending | Often reflects Latin `-ualis` or a thematic `-u-` plus `-al`, not a productive independent suffix. |
| `-ably` | Layered `-able + -ly` sequence | Adverbs normally formed from an adjective in `-able`; the immediate base is often the adjective, not the source verb. |

Evidence: Oxford [`-kin`](https://classic.net.bible.org/lexicon.php?word=-kin) and Etymonline [`-kin`](https://www.etymonline.com/word/-kin); Taber's [`-ium`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/737451/all/_ium) and Collins [`-ium`](https://www.collinsdictionary.com/dictionary/english/ium); Oxford [`-ferous`](https://classic.net.bible.org/lexicon.php?word=-ferous) and Collins [`-ferous`](https://www.collinsdictionary.com/dictionary/english/ferous); Oxford [`-phile`](https://www.oxfordlearnersdictionaries.com/us/definition/english/phile) and Taber's [`-phile`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/748180/0/_phile__phil); Oxford [`-ure`](https://www.oxfordlearnersdictionaries.com/definition/english/ure), Collins [`-ure`](https://www.collinsdictionary.com/dictionary/english/ure), and Etymonline [`-ure`](https://www.etymonline.com/word/-ure); Cambridge [`-athon`](https://dictionary.cambridge.org/dictionary/english/athon) and the academic discussion of `-(a)thon` as a libfix; Cambridge [`-core`](https://dictionary.cambridge.org/dictionary/english/core) and Oxford [`-core`](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/core_4); Oxford [`-al`](https://www.oxfordlearnersdictionaries.com/definition/english/al_2) and Etymonline [`-al`](https://www.etymonline.com/word/-al); Cambridge's [adjective formation](https://dictionary.cambridge.org/grammar/british-grammar/adjectives-forms) and *The Oxford Guide to English Usage* discussion of [`-able` and `-ly`](https://scritub.com/limba/engleza/grammar/The-Oxford-Guide-to-English-Us17217653.php).

The MorphyNet inventory contains 46 source records labelled `-kin`, 45 `-ium`, 41 `-iferous`, 39 `-ferous`, 39 `-phile`, 39 `-ure`, 36 `-athon`, 31 `-core`, 32 `-ual`, and 38 `-ably`. These 386 records are annotation counts, not verified relationships. All supported POS patterns are routed to sense review. No positive automatic edge rule is added, especially for historical homonyms, technical coinages, modern libfixes, and layered morphology.

All human edge decisions remain pending. No production vocabulary or family graph is changed by form classification.

## Tenth batch: numerical, technical, and compound-forming elements

Four further labels have been classified, with their morphological boundaries kept explicit:

| Form | Classification | Main sense / caution |
|---|---|---|
| -fold | Numerical multiplicative adjective/adverb suffix | Combines with numbers or quantity expressions to mean having the stated number of parts or multiplied by that number. Confirm that each base is numerical; the independent noun/verb fold is unrelated in many matches. |
| -craft | Free compound-forming second element | Means skill, trade, or activity in compounds such as woodcraft, witchcraft, and spacecraft. Older grammars list it as a suffix, but this review treats it as a free compound element, not a bound suffix. |
| -omics | Technical layered field-forming suffix | Names the study/analysis of large sets of entities or data, especially in biology. Taber's analyses it as -ome + -ics; preserve the layered technical structure. |
| -aholic | Humorous addiction-forming libfix | Extracted from alcoholic; forms informal or facetious nouns for strong attachment/obsession. Variant -oholic; clipping and nonce formations are common. |

Evidence: Oxford [-fold](https://www.oxfordlearnersdictionaries.com/definition/english/fold_2), Collins [-fold](https://www.collinsdictionary.com/dictionary/english/fold), and the University of Edinburgh's [Key to Lexels and Grammels](https://www.ling.ed.ac.uk/ihd-archive/ihdvk/TagKeySufGrNum.html); The Alberta Public School Speller (1908), [word-building and -craft](https://www.gutenberg.org/cache/epub/48877/pg48877-images.html); Taber's Medical Dictionary, [-omics](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/748842/all/_omics); Cambridge [-aholic](https://dictionary.cambridge.org/dictionary/english/aholic) and Oxford [-aholic](https://www.oxfordlearnersdictionaries.com/us/definition/english/aholic).

The MorphyNet inventory contains 30 source records labelled -fold, 59 -craft, 30 -omics, and 40 -aholic, for 159 source annotations. These counts are not verified relationships. All supported POS patterns are routed to individual sense review; none receives automatic edge approval. The -craft records are explicitly treated as compounds, and -omics as a layered technical element.

All human decisions remain pending. No production vocabulary or family graph is changed by this form-level classification.


## Eleventh batch: ambiguous endings, scientific suffixes, and compound elements

Eight further labels have been classified:

| Form | Classification | Main sense / caution |
|---|---|---|
| `-t` | Heterogeneous surface ending | Includes the `/-t/` allomorph of past-tense/past-participle inflection, but many matches are unrelated endings or false segmentations. |
| `-n` | Heterogeneous surface ending | Includes the `/-n/` irregular past-participle allomorph; not a general derivational suffix. Keep `-an`, `-en`, and `-ian` distinct. |
| `-ar` | Multisense agent/relation suffix | Person nouns such as beggar and adjectives meaning connected with or similar to, such as circular and angular. |
| `-on` | Technical particle/minimal-unit suffix | Names subatomic particles, quanta, molecular/genetic units, and some inert gases. |
| `-et` | Historical diminutive noun suffix | Old French-derived diminutive, now opaque in many borrowings; distinct from `-ette` and `-let`. |
| `-ton` | Historical toponymic settlement element | From Old English `tūn`, enclosure/farmstead/settlement; primarily in place names, not common-word derivation. |
| `-speak` | Modern compound-forming element | From `Newspeak`; names the jargon or style of a group, institution, or situation. |
| `-kind` | Free category compound element | The independent noun `kind` meaning type/category in forms such as humankind, womankind, and animalkind. |

Evidence: Halle and Marantz (1993), [“Pieces of Inflection”](https://web.mit.edu/morrishalle/pubworks/papers/1993_Halle_Marantz_Hale_Keyser_Distributed_Morphology_Pieces_of_Inflection.pdf), and Cambridge's [irregular verbs](https://dictionary.cambridge.org/grammar/british-grammar/irregular-verbs); Oxford [`-ar`](https://www.oxfordlearnersdictionaries.com/definition/american_english/ar_1); Collins [`-on`](https://www.collinsdictionary.com/us/dictionary/english/on), Etymonline [`-on`](https://www.etymonline.com/word/-on), and *Complex Words in English*; Etymonline [`-et`](https://www.etymonline.com/word/-et) and Oxford [circlet](https://www.oxfordlearnersdictionaries.com/us/definition/english/circlet); the Society for Name Studies in Britain and Ireland's [place-name interpretation guide](https://www.snsbi.org.uk/exploring-names/interpreting-place-names/) and Etymonline [`-ton`](https://www.etymonline.com/word/-ton); the *Oxford Companion to the English Language* entry for [`-speak`](https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/speak), Dictionary.com [Newspeak](https://www.dictionary.com/browse/newspeak), and Cambridge [kind](https://dictionary.cambridge.org/dictionary/english/kind).

The MorphyNet inventory contains 78 source records labelled `-t`, 70 `-n`, 69 `-ar`, 64 `-on`, 59 `-et`, 46 `-ton`, 45 `-speak`, and 44 `-kind`. These 475 records are source annotations, not verified relationships. The `-t` and `-n` buckets are heterogeneous surface endings, and the place-name and free compound elements are not bound suffixes. All supported POS patterns are routed to sense review or inflectional review; no positive automatic edge rule is added.

All human decisions remain pending. No production vocabulary or family graph is changed by this classification.

## Twelfth batch: classical, technical, and compound-forming elements

Eight additional labels have been classified, with inherited endings, technical morphology, and compound elements kept distinct:

| Form | Classification | Main sense / caution |
|---|---|---|
| -ia | Classical noun-forming and plural ending | Appears in place names, disease/flower names, and abstract nouns; also marks certain inherited Latin/Greek plurals. Not every final -ia is derivational. |
| -ide | Technical chemical compound suffix | Names binary and other classes of chemical compounds/elements. Verify the actual chemical relationship and source stem. |
| -ridden | Participial compound second element | Independent participial adjective used in compounds meaning full of, burdened by, or afflicted with something unpleasant. Not a bound suffix. |
| -burger | Food-name combining form | Extracted from hamburger and used in food compounds such as cheeseburger and baconburger; also became an independent noun. |
| -atory | Historical adjective suffix / affix-replacement pattern | Learned adjectives on Latinate bases, often corresponding to nouns in -ation. Probably no longer productive; affix replacement may be the better analysis. |
| -genic | Layered generation/suitability adjective element | Analysed as -gen + -ic; means producing/causing, produced/caused by, gene-related, or suitable for a medium. |
| -phobic | -phobe + -ic adjective-forming element | Fear/hatred/aversion or scientific repulsion/avoidance. Distinguish from -phobia and -phobe. |
| -holic | Variant addiction-forming libfix | Variant of -aholic, extracted from alcoholic; informal and often humorous, with clipped and nonce formations. |

Evidence: Etymonline [-ia](https://www.etymonline.com/word/-ia) and Oxford English Vocabulary [-ia](https://slovar-vocab.com/english/oxford-vocab/ia-6695221.html); Collins [-ide](https://www.collinsdictionary.com/dictionary/english/ide) and Taber's [-ide/-id](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/742950/all/_ide___id); Oxford [ridden](https://www.oxfordlearnersdictionaries.com/us/definition/english/ridden_1); Collins [-burger](https://www.collinsdictionary.com/dictionary/english/burger) and Soudek (1971), [The Development and Use of the Morpheme Burger in American English](https://www.degruyterbrill.com/document/doi/10.1515/ling.1971.9.68.61/html); The Cambridge Grammar of the English Language, [-ory/-atory](https://content.fimsschools.com/academy.fims.org.pk/The%20Cambridge%20Grammar%20of%20the%20English%20Language.pdf#page=1722); Collins [-genic](https://www.collinsdictionary.com/dictionary/english/genic) and Taber's [-genic](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/741887/all/_genic); Collins [-phobic](https://www.collinsdictionary.com/dictionary/english/phobic) and [-holic](https://www.collinsdictionary.com/us/dictionary/english/holic).

The MorphyNet inventory contains 41 source records labelled -ia, 39 -ide, 36 -ridden, 35 -burger, 30 -atory, 29 -genic, 29 -phobic, and 26 -holic, for 265 source annotations. These counts are not verified relationships. All supported POS patterns are routed to individual sense review. The -ridden records are treated as compounds, -atory as a historical/affix-replacement pattern, -genic as a layered technical element, and -holic as a variant of -aholic. No edge or production approvals are created.

All human edge decisions remain pending. No production vocabulary or family graph is changed by form classification.

## Thirteenth batch: compounds, technical forms, and layered sequences

Eight additional labels have been classified, preserving the difference between free compound elements, combining forms, and suffix sequences:

| Form | Classification | Main sense / caution |
|---|---|---|
| -bound | Multisense free compound-forming adjective element | Direction toward a place, restriction, or prevention by a condition (eastbound, college-bound, fogbound, homebound). It is an independent adjective/participle, not a bound suffix. |
| -ologist | Subject-expert combining form | Names an expert in a subject of study (biologist, geologist). Related to -ology/-logy plus -ist; nonce and humorous formations occur. |
| -bot | Modern secreted combining form | Extracted from robot; commonly denotes an automated program/software agent (chatbot, knowbot, newsbot). Distinguish from independent bot. |
| -centric | Center/focus adjective-forming combining form | Having a specified center or focused around the named thing (geocentric, egocentric, Afrocentric). |
| -emia | Medical blood-condition suffix | Names a blood condition; variants include -hemia and non-US -aemia/-haemia. |
| -oma | Medical tumor suffix | Names a tumor/neoplasm; verify the clinical meaning and do not classify every word ending in -oma this way. |
| -ious | Adjective-forming variant/allomorph related to -ous | Often characterized by/full of; may involve Latin stem material or correspond to nouns in -ion/-ity. |
| -icity | Layered -ic + -ity abstract-noun sequence | Replaces adjective-final -ic to form a noun naming a state, quality, or behaviour (authentic/authenticity, eccentric/eccentricity). |

Evidence: Oxford [bound](https://www.oxfordlearnersdictionaries.com/us/definition/english/bound_1) and [-ologist](https://www.oxfordlearnersdictionaries.com/definition/english/ologist); Mattiello (2023), [The Development of ESP Lexicon Through New Combining Forms](https://ccsenet.org/journal/index.php/ijel/article/view/0/49767), and Oxford [bot](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/bot); Collins [-centric](https://www.collinsdictionary.com/dictionary/english/centric); Taber's [-emia/-hemia](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/754039/0/_emia__hemia) and [-oma](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/732009/all/_oma); Collins [-ious](https://www.collinsdictionary.com/dictionary/english/ious) and [-icity](https://www.collinsdictionary.com/dictionary/english/icity).

The MorphyNet inventory contains 27 source records labelled -bound, 26 -ologist, 25 -bot, 24 -centric, 24 -emia, 25 -oma, 25 -ious, and 25 -icity, for 201 source annotations. These counts are not verified relationships. All supported POS patterns are routed to individual sense review. The -bound records are treated as compounds; -ologist and -bot as combining forms; -emia and -oma as technical medical suffixes; -ious as an allomorphic variant of -ous; and -icity as a layered -ic + -ity sequence. No edge or production approvals are created.

All human edge decisions remain pending. No production vocabulary or family graph is changed by form classification.

## Fourteenth batch: specialized suffixes, compounds, and sensitive libfixes

Nine more labels have been reviewed. Their distinct functions and register constraints are preserved:

| Form | Classification | Main sense / caution |
|---|---|---|
| -phobe | Person-noun combining form | Nouns for a person or thing with a strong fear, hatred, or aversion to the named thing; corresponds to -phobia and -phobic. |
| -ana | Collection/memorabilia noun suffix | Collection of objects, facts, stories, or sayings associated with a person, place, period, or field; variant -iana. |
| -ty | Two homonymous suffixes | Old English -tig in multiples of ten (twenty, thirty) and Latin/Old French -té/-tas in abstract quality nouns (cruelty, safety). Keep the two senses separate. |
| -yl | Chemical radical suffix | Technical chemical suffix used to name radicals/substituent groups under systematic nomenclature. |
| -aceous | Learned adjective suffix | Relating to, belonging to, resembling, or made of; especially scientific/botanical. Distinguish it from -acious, where -ac- belongs to the stem and -ious is the suffix. |
| -person | Gender-neutral role/number compound element | Forms role nouns and number-based adjectives (chairperson, two-person). It is a combining form/free element, not always a bound suffix. |
| -off | Particle-derived compound noun element | Competition/event nouns (bake-off, dance-off) and lexicalized phrasal-verb nouns (drop-off, brush-off). These are distinct patterns, not one unrestricted suffix. |
| -ass | Vulgar colloquial intensifying/nominalizing element | A US colloquial form used as an intensifier and sometimes to form person nouns. Register is vulgar; linguistic analyses differ on suffix, clitic, and constructional status. Not a neutral learner-facing pattern. |
| -tard | Highly derogatory ableist libfix | Extracted from a slur and used in insulting coinages. Included only for morphological documentation; no learner examples and no production approval. |

Evidence: Collins [-phobe](https://www.collinsdictionary.com/us/english-language-learning/phobe) and Cambridge [-phobe](https://dictionary.cambridge.org/dictionary/english/phobe); Oxford [-ana](https://www.oxfordlearnersdictionaries.com/definition/english/ana); Collins [-ty](https://www.collinsdictionary.com/dictionary/english/ty) and Etymonline [-ty](https://www.etymonline.com/word/-ty); IUPAC [Blue Book, radical suffix -yl](https://iupac.qmul.ac.uk/BlueBook/P7.html); Collins [-aceous](https://www.collinsdictionary.com/dictionary/english/aceous); Collins [-person](https://www.collinsdictionary.com/dictionary/english/person); Cambridge [-off](https://dictionary.cambridge.org/dictionary/english/off); Collins [-ass](https://www.collinsdictionary.com/dictionary/english/ass), Siddiqi (2011), [The English intensifier ass](https://www.ledonline.it/snippets/allegati/snippets23006.pdf), and Sánchez Fajardo (2022), [Pejorative Suffixes and Combining Forms in English](https://doi.org/10.1075/slcs.222); Zwicky (2010), [Libfixes](https://arnoldzwicky.org/2010/01/23/libfixes/), and Berry (2022), [Neologasming: Topics in Modern English Word Formation](https://ling.yale.edu/media/225/download?inline=).

The MorphyNet inventory contains 24 source records labelled -phobe, 25 -ana, 26 -ty, 26 -yl, 23 -aceous, 23 -person, 22 -off, 32 -ass, and 34 -tard, for 235 source annotations. These counts are not verified relationships. All supported POS patterns are routed to human sense review. The -ty homonyms remain separate; -person and -off are compound/particle elements; -ass and -tard are marked for register and sensitivity, with no learner-facing examples. No edge or production approvals are created.

-ce remains unclassified because its records usually reflect -ance/-ence with stem alternation, not a suffix -ce. -sies has since been examined as a heterogeneous playful surface ending: some forms use a nonce -sies element, while others contain a lexicalized base plus ordinary plural marking. It is not treated as one stable productive derivational suffix.

All human edge decisions remain pending. No production vocabulary or family graph is changed by form classification.



## Fourteenth batch: learned suffixes and technical combining forms

Twelve additional labels have been classified. This batch distinguishes ordinary learned suffixes from technical final combining forms and layered formations:

| Form | Classification | Main sense / caution |
|---|---|---|
| -ent | Multisense adjective and agent-noun suffix | Adjectival formations and learned agent/instrument nouns are separate functions. |
| -atic | Learned multisense adjective suffix | Relating to or characterized by the base; often learned and potentially overlapping with longer formations. |
| -itude | Abstract quality/state noun suffix | State, condition, quality, or degree; often Latinate with stem changes. |
| -fication | Layered -fy + -ation sequence | Usually nominalizes a corresponding -fy verb; source-to-target paths that skip the verb need review. |
| -metry | Technical measurement combining form | Measurement or method/field of measuring; related to -meter. |
| -scope | Instrument combining form | Device for viewing, observing, or examining. |
| -genesis | Origin/formation combining form | Process or origin of formation/production. |
| -mania | Preoccupation noun-forming element | Ranges from clinical compulsion to informal or humorous enthusiasm. |
| -pathy | Multisense feeling/disease combining form | Feeling/relationship, disease/disorder, or therapeutic system; sense-specific. |
| -ocracy | Government/rule combining form | System of government or power held by a specified class/group. |
| -ose | Multisense suffix | Adjectival 'full of/characterized by' sense and technical sugar nomenclature are distinct. |
| -ule | Diminutive/part noun suffix | Small unit, structure, or part; segmentation is often historical or technical. |

Evidence: the U.S. National Library of Medicine [Lexical Tools suffix list](https://lhncbc.nlm.nih.gov/LSG/Projects/lvg/current/docs/designDoc/UDF/derivations/suffixList.html); Prćić (2019), [A bare-bones inferential dictionary of English lexical suffixes](https://lexikos.journals.ac.za/pub/article/download/1527/919/0); the University of Liverpool repository's [OED suffix inventory](https://livrepository.liverpool.ac.uk/3192220/1/18603506.pdf#page=199); and Project Gutenberg's historical [New Word-Analysis](https://www.gutenberg.org/cache/epub/19346/pg19346-images.html). The NLM inventory directly documents -ent, -itude, -metry, -mania, -ocracy, -ose, and -scope; the academic suffix inventories support learned adjectival and nominal forms, while the historical source supports the diminutive/part-forming -ule analysis.

The 12 labels account for 230 MorphyNet source edge records in the current full inventory. This is a prioritization count, not a validation count. Every edge remains pending individual review, and no automatic positive triage rules or production approvals were added.

## Seventeenth batch: learned, technical, and compound-forming endings

Ten further labels have been classified. The review deliberately distinguishes actual suffixes from stem replacements, splinters, and free compound elements:

| Form | Classification | Main sense / caution |
|---|---|---|
| -ean | Orthographic allomorph in the -an/-ian family | Geographical/relational adjectives; the source label groups spelling variants and does not guarantee a single suffix boundary. |
| -rix | Residue of feminine agent ending -trix | Usually a stem-replacement pattern corresponding to -tor/-trix, not an independently added -rix suffix. Historical, restricted, and often marked. |
| -uria | Medical urine-condition suffix | Presence/excretion of a substance or organism in urine, or a urine condition. |
| -mobile | Automobile-extracted vehicle/service combining form | Mobile vehicles or service units associated with the first element; many playful/commercial coinages. |
| -cast | Broadcast-extracted media/data splinter | Transmission/distribution terms such as podcast, webcast, and datacast; may form nouns and verbs. |
| -ene | Homonymous chemical and demonymic/lexical endings | Chemical nomenclature for alkenes and separate learned/geographical forms such as Cairene. Keep senses distinct. |
| -ergic | Technical activated/sensitive/releasing combining form | Medical/biochemical adjectives such as cholinergic and adrenergic. Restricted technical use. |
| -tastic | Playful evaluative libfix from fantastic | Informal adjectives; can be positive, sarcastic, or negative. Not a neutral general suffix. |
| -long | Duration/direction free compound element | Duration compounds (weeklong, lifelong) and separate lexicalized direction/manner forms (headlong). Not a bound suffix. |
| -ade | Multisense noun suffix | Action/process, result/product, participant/group, and beverage senses; many lexicalized formations. |

Evidence: Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms*, [-an/-ian/-ean](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf); Collins [-trix](https://www.collinsdictionary.com/dictionary/english/trix); Taber's [-uria](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/746278/all/_uria); Collins [-mobile](https://www.collinsdictionary.com/dictionary/english/mobile); Norde and Sippach (2019), [Nerdalicious scientainment: A network analysis of English libfixes](https://doi.org/10.3366/word.2019.0153), Cambridge [podcast](https://dictionary.cambridge.org/dictionary/english/podcast), and Oxford [webcast](https://www.oxfordlearnersdictionaries.com/definition/english/webcast); IUPAC [Blue Book -ene](https://iupac.qmul.ac.uk/BlueBook/P3.html) and [OpenStax alkene nomenclature](https://openstax.org/books/organic-chemistry/pages/7-3-alkenes); Collins [-ergic](https://www.collinsdictionary.com/dictionary/english/ergic) and the American Heritage Dictionary [-ergic](https://ahdictionary.com/word/search.html?q=-ERGIC); Domínguez González (2025), [libfixes including -tastic](https://dspace.hnpu.edu.ua/server/api/core/bitstreams/d454b4b6-c877-465f-8630-085f9721b534/content#page=62); Oxford [week-long](https://www.oxfordlearnersdictionaries.com/definition/english/week-long), [lifelong](https://www.oxfordlearnersdictionaries.com/definition/english/lifelong), and ELT Concourse [compound adjectives](https://www.eltconcourse.com/training/inservice/lexicology/compounds.html); Collins [-ade](https://www.collinsdictionary.com/dictionary/english/ade).

The MorphyNet inventory contains 26 source records labelled -ean, 22 -rix, 22 -uria, 21 -mobile, 20 -cast, 20 -ene, 20 -ergic, 20 -tastic, 19 -long, and 18 -ade, for 208 source annotations. These are source-edge counts, not verified relationships. All supported POS transitions remain in human sense review. The -rix label is documented as a stem-replacement residue; -mobile and -cast as extracted splinters; -long as a free compound element; and -ene as multiple homonymous senses. No edge or production approvals are created.

All human edge decisions remain pending. No production vocabulary or family graph is changed by form classification.


## Sixteenth batch: technical, expressive, and inflectional endings

Six further labels have been classified, including a technical chemical suffix, a linguistic-unit combining form, a modern person-forming suffix, a collection suffix, and two endings that must not be mistaken for ordinary derivation:

| Form | Classification | Main sense / caution |
|---|---|---|
| -ane | Chemical nomenclature suffix | Saturated hydrocarbon parent names; not a general English noun suffix. |
| -eme | Linguistic-unit combining form | Names a minimal unit in a linguistic system (phoneme, morpheme, lexeme). |
| -ista | Person/follower noun suffix | Supporter, follower, practitioner, or enthusiast; informal and sometimes disapproving. |
| -iana | Collection noun suffix | Collection of objects, facts, or stories associated with a person/place/period. |
| -n't | Negative auxiliary inflection | Inflectional negative suffix on finite auxiliaries, not derivational word formation. |
| -sies | Heterogeneous playful surface ending | Nonce, informal, and lexicalized formations; no single productive suffix is assumed. |

Evidence: University of Illinois [IUPAC nomenclature rules](https://www.chem.uiuc.edu/GenChemReferences/nomenclature_rules.html); the U.S. National Library of Medicine [suffix list](https://lhncbc.nlm.nih.gov/LSG/Projects/lvg/current/docs/designDoc/UDF/derivations/suffixList.html); Oxford's [-ista](https://www.oxfordlearnersdictionaries.com/definition/english/ista) and [-iana](https://www.oxfordlearnersdictionaries.com/definition/english/iana); and the *Cambridge Grammar of the English Language* on [negative -n't](https://content.fimsschools.com/academy.fims.org.pk/The%20Cambridge%20Grammar%20of%20the%20English%20Language.pdf#page=1620), with Cambridge Dictionary's [usage guidance](https://dictionary.cambridge.org/grammar/british-grammar/not_2).

The six labels account for 88 MorphyNet source edge records. This is a workload count, not validation. The -n't label is inflectional; -sies is not treated as one productive morpheme. All individual edge decisions remain pending and no positive edge rules or production approvals are created.

## Eighteenth batch: chemical, linguistic, loan, and inflectional endings

Six further labels have been examined:

| Form | Classification | Main sense / caution |
|---|---|---|
| -ane | Chemical saturated-hydrocarbon suffix | Names alkanes in systematic organic nomenclature (methane, ethane, propane). Technical chemical naming only. |
| -eme | Linguistic-unit combining form | Names a minimal unit in a linguistic system (phoneme, morpheme, grapheme, lexeme). Not a general noun suffix. |
| -iana | Variant of collection suffix -ana | Collective nouns for items or facts associated with a person, place, period, or field. Preserve as a spelling/formation variant of -ana. |
| -ista | Person/follower/enthusiast noun suffix | Often borrowed from Spanish/Italian; names practitioners, followers, or enthusiasts (barista, fashionista). Register and lexical status vary. |
| -n't | Negative auxiliary contraction/clitic | Grammatical contraction in forms such as isn't and can't, not a derivational suffix and not a lexical word-family edge. |
| -sies | Heterogeneous playful surface ending | Includes childish or informal formations such as backsies, funsies, and elevensies. These do not establish one stable derivational operation; assess each word separately. |

Evidence: University of Illinois [IUPAC organic nomenclature rules for -ane](https://www.chem.uiuc.edu/GenChemReferences/nomenclature_rules.html); U.S. National Library of Medicine [Lexical Tools suffix list, -eme](https://lhncbc.nlm.nih.gov/LSG/Projects/lvg/current/docs/designDoc/UDF/derivations/suffixList.html); Oxford [-ista](https://www.oxfordlearnersdictionaries.com/definition/english/ista) and [-iana](https://www.oxfordlearnersdictionaries.com/definition/english/iana); The Cambridge Grammar of the English Language, [negative auxiliary -n't](https://content.fimsschools.com/academy.fims.org.pk/The%20Cambridge%20Grammar%20of%20the%20English%20Language.pdf#page=1620), and Cambridge [not/n’t](https://dictionary.cambridge.org/grammar/british-grammar/not_2); Wiktionary entries for [backsie](https://en.wiktionary.org/wiki/backsie), [funsies](https://en.wiktionary.org/wiki/funsies), and [elevensies](https://en.wiktionary.org/wiki/elevensies).

The MorphyNet inventory contains source records for all six labels, but the -n't records are grammatical rather than derivational and are triaged as non-derivational. The -sies records remain heterogeneous and require individual review. No edge or production approvals are created.


## Seventeenth batch: technical, compound, and allomorphic suffix labels

Eleven labels have been classified, including true derivational suffixes, technical combining forms, free compound elements, and source annotations that are not independent suffixes:

| Form | Classification | Main sense / caution |
|---|---|---|
| -cide | Multisense Latin-derived combining form | A killer or an act of killing; keep the two senses separate. |
| -ator | Agent/instrument noun suffix | Person or thing performing an action; distinguish from -or/-er and inspect base allomorphy. |
| -ol | Chemical nomenclature suffix | Marks an alcohol hydroxyl group in systematic organic names. |
| -phone | Multisense sound combining form | Speech sound, sound-producing device/instrument, or language speaker; distinguish free phone compounds. |
| -plex | Numerical/building combining form | Number of parts/folds, and modern building/facility formations. |
| -mate | Free compound second element | Fellow, companion, or partner; not a bound suffix. |
| -burg | Toponymic proper-name element | Fortified place/settlement in place names, not a general common-noun suffix. |
| -ress | Rare gendered agent suffix | Historical and restricted; often dated, and gender-neutral alternatives are common. |
| -verse | Modern universe-derived suffixoid | Totality/domain or fictional world; distinct from free verse in poetry. |
| -ition | Allomorph of -ion | Action/result nominalizer with lexically conditioned stem changes. |
| -ce | Residual fragment of -ance/-ence | Surface sequence in allomorphic nominalizations, not an independent productive suffix. |

Evidence: Collins entries for [-cide](https://www.collinsdictionary.com/dictionary/english/cide), [-phone](https://www.collinsdictionary.com/us/dictionary/english/phone), [-plex](https://www.collinsdictionary.com/us/dictionary/english/plex), and [mate](https://www.collinsdictionary.com/dictionary/english/mate); Oxford's [-ator](https://www.oxfordlearnersdictionaries.com/definition/english/ator); IUPAC [alcohol nomenclature](https://publications.iupac.org/pac/pdf/1965/pdf/1101x0001.pdf#page=82); historical [toponymic -burg](https://en.wiktionary.org/wiki/-burg); Fowler's [discussion of -ess/-ress](https://alexandriaesl.pbworks.com/f/The%2BNew%2BFowler%27s%2BModern%2BEnglish%2BUsage.pdf#page=289); modern [-verse](https://en.wiktionary.org/wiki/-verse); Bauer and Nation (1993) on [-ition as a co-allomorph of -ion](https://www.lextutor.ca/morpho/fam_affix/bauer_nation_1993.pdf#page=26); and the NLM [suffix list](https://lhncbc.nlm.nih.gov/LSG/Projects/lvg/current/docs/designDoc/UDF/derivations/suffixList.html) plus NSW [morpheme sequence](https://education.nsw.gov.au/content/dam/main-education/en/home/teaching-and-learning/curriculum/literacy-and-numeracy/professional-learning/myplfile/morphemes-suggested-sequence.pdf#page=15) for -ance/-ence.

The 11 labels account for 218 MorphyNet source edge records. This is a workload count, not validation. No positive edge-triage rules or human approvals were created by this form-level pass.


## Eighteenth batch: agent, technical, and orthographic endings

Seven further labels have been classified, with historical and technical senses kept distinct:

| Form | Classification | Main sense / caution |
|---|---|---|
| -nik | Person-associated noun suffix | Person associated with a state, belief, quality, or cause; often informal or derogatory. |
| -tron | Instrument/electron-derived combining form | Instrument or apparatus, and separately electron-derived particle names. |
| -one | Heterogeneous chemical suffix/free compound element | Chemical ketone suffix, free element in anyone/everyone, and unrelated lexicalized endings. |
| -ancy | Abstract state/quality noun suffix | State or quality; related to -ance/-ency and often involving stem alternation. |
| -ard | Person-characterizing noun suffix | Often excessive, critical, or pejorative; many words are lexicalized. |
| -ier | Multisense person/trade suffix variant | Variant of -er/-eer and French/Latin-derived occupational/person nouns. |
| -ey | Orthographic variant of adjectival -y | Sometimes represents -y in adjectives; many nouns ending in -ey are not suffixal. |

Evidence: Collins entries for [-nik](https://www.collinsdictionary.com/dictionary/english/nik), [-tron](https://www.collinsdictionary.com/dictionary/english/tron), [-ard](https://www.collinsdictionary.com/dictionary/english/ard), and [-ier](https://www.collinsdictionary.com/dictionary/english/ier); Oxford's [-ancy](https://www.oxfordlearnersdictionaries.com/definition/english/ancy); IUPAC's [ketone nomenclature](https://iupac.qmul.ac.uk/BlueBook/P6.html); Cambridge's [Guide to English Usage](https://content.fimsschools.com/ebooks/English%2001/The%20Cambridge%20Guide%20to%20English%20Usage.pdf#page=599) and research on [English suffix spelling](https://linguistics.stonybrook.edu/faculty/mark.aronoff/files/Self-organization%20in%20the%20spelling%20of%20English%20suffixes.pdf#page=21).

The seven labels account for 105 MorphyNet source edge records. This is a workload count, not validation. No edge approvals or positive automatic rules were added.


## Nineteenth batch: technical suffixes, libfixes, and free compounds

Six additional labels have been classified:

| Form | Classification | Main sense / caution |
|---|---|---|
| -lysis | Technical noun combining form | Loosening, decomposition, dissolving, breakdown; medical relief/reduction sense also occurs. |
| -ac | Limited Greek adjective suffix variant of -ic | Used with Greek stems ending in -i; a separate pharmacological drug-name use is documented. |
| -and | Technical patient/operand noun ending | Small specialist set such as analysand, maximand, integrand; not a general agent suffix. |
| -gasm | Orgasm-derived expressive libfix | Informal formations for an intensely pleasurable experience; register-sensitive. |
| -sicle | Popsicle/icicle-derived informal suffix | Playful cold/frozen thing formations; limited productivity. |
| -water | Free compound second element | Water from a specified source, state, or use; not a bound suffix. |

Evidence: Collins [-lysis](https://www.collinsdictionary.com/dictionary/english/lysis) and Taber's [-ac](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/763340/0/_ac); Wiktionary's [patient/operand -and formations](https://en.wiktionary.org/wiki/Category:English_terms_suffixed_with_-and_(patients)); Lablypedia's [libfix inventory](https://lably.in/encyclopedia/libfix) and Cambridge's [definition of libfix](https://dictionary.cambridge.org/dictionary/english/libfix); Wiktionary's [-sicle](https://en.wiktionary.org/wiki/-sicle); and Cambridge's [compound-word guidance](https://dictionary.cambridge.org/grammar/british-grammar/compound-words).

The six labels account for 83 MorphyNet source edge records. This is a workload count, not validation. In particular, -water is a free compound element, and -gasm/-sicle are modern expressive libfixes. All edge decisions remain pending.


## Twentieth batch: reanalysed suffixes and blend splinters

Two further labels have been classified conservatively:

| Form | Classification | Main sense / caution |
|---|---|---|
| -icide | Reanalysed/allomorphic variant of -cide | Some formations include a linking i; scholarly work documents reanalysis, so this is not assumed to be a separate productive suffix in every word. |
| -sploitation | Exploitation blend splinter/libfix candidate | Arises in blend families such as blaxploitation/sexploitation; later forms need individual analysis and register/context review. |

Evidence: Collins [-cide](https://www.collinsdictionary.com/dictionary/english/cide); Hamans, [Recognition as a factor in lexical change](https://edition.fi/ufy/catalog/download/1039/1039/3863?inline=1#page=5), which discusses reanalysis of -icide; Mattiello, [Paradigmatic morphology: splinters, combining forms, and secreted affixes](https://www.researchgate.net/publication/326325965_Paradigmatic_morphology_splinters_combining_forms_and_secreted_affixes), which analyses blaxploitation/sexploitation as blends; and Cambridge's [definition of libfix](https://dictionary.cambridge.org/dictionary/english/libfix).

The two labels account for 33 MorphyNet source edge records. This is a workload count, not validation. No edge approvals or automatic positive rules were added.


## Twenty-first batch: borrowed, expressive, and technical final elements

Four additional final forms have been classified:

| Form | Classification | Main sense / caution |
|---|---|---|
| -ino | Multisense physics and diminutive suffix | In particle physics it names a fermionic supersymmetric partner of a boson; informal endearing/diminutive formations are a separate sense. |
| -ji | South Asian honorific suffix | Hindi-derived respect marker after a person's name, title, or kinship term; preserve cultural/pragmatic function. |
| -licious | Expressive blend splinter / emerging suffix | Reanalysed from delicious; morphological status is debated, and register/context must be reviewed. |
| -vore | Final eater/consumer combining form | Names an eater or consumer of the first element; a bound final combining form, not a generic agent suffix. |

Evidence: Dictionary.com [-vore](https://www.dictionary.com/browse/vore) and [-ji](https://www.dictionary.com/browse/ji); the Government of Canada's [Language Portal -vore guidance](https://our-languages.canada.ca/en/writing-tips-plus/-vore); *The Handbook of World Englishes* [discussion of -ji](https://content.fimsschools.com/ebooks/english%20book/The%20Handbook%20of%20World%20Englishes.pdf#page=159); Brian Williams Smith's [study of -licious formations](https://brianwilliamsmith.github.io/papers/bws_licious.pdf#page=48) and Mattiello's [discussion of splinters and secreted affixes](https://www.academia.edu/12068801/morphology); and the [Fermilab thesis on supersymmetric particle nomenclature](https://lss.fnal.gov/archive/thesis/1900/fermilab-thesis-1998-09.pdf#page=43) plus Wiktionary's [English -ino entry](https://en.wiktionary.org/wiki/-ino).

The four labels account for 49 MorphyNet source edge records. This is a workload count, not validation. The -ino label is explicitly multisense, -ji is a borrowed honorific, -licious remains a marginal/expressive formation, and -vore is retained as a combining form. All individual edge decisions remain pending.
