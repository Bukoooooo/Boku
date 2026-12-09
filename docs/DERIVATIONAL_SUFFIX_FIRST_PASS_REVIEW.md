# First-pass review of high-frequency derivational suffixes

**Status:** research classification only. No edge approvals and no production changes.

## Scope

The first pass classifies 31 high-frequency suffix labels from the MorphyNet candidate inventory. The list is prioritized by source edge count, not by linguistic importance or validity. Each record describes one or more senses of the suffix form. It does not validate every edge carrying that label.

## Classified suffixes

| Suffix | First-pass classification | Main function / caution |
|---|---|---|
| `-ly` | Mixed derivational | Adverb-forming; also adjective-forming in established words such as *friendly*. |
| `-ness` | Derivational | Abstract nouns for state, quality, or condition. |
| `-er` | Homonymous / multisense | Agentive or instrumental noun suffix versus comparative adjective inflection. |
| `-able` | Derivational | Capable of being or doing; fit/suitable for. |
| `-less` | Derivational | Without or lacking. |
| `-like` | Derivational | Resembling or characteristic of. |
| `-ing` | Mixed derivational / inflectional | Verb inflection, gerund, lexicalized noun, and adjective. |
| `-y` | Mixed derivational | Adjective-forming and some diminutive/familiar noun formations. |
| `-ist` | Derivational | Person associated with a field, practice, or doctrine. |
| `-ism` | Derivational | Doctrine, system, movement, practice, or condition. |
| `-eth` | Inflectional | Archaic third-person singular present-tense verb ending. |
| `-ity` | Derivational | Abstract state, condition, or quality nouns. |
| `-est` | Inflectional | Superlative degree. |
| `-ed` | Mixed inflectional / lexicalized | Past and participle inflection; participial adjectives need separate lexical review. |
| `-al` | Mixed derivational | Adjectives meaning relating to; some action/result nouns. |
| `-ize` | Derivational | Make, cause to become, or characterize as. |
| `-ic` | Derivational | Adjectives meaning relating to or characteristic of. |
| `-ally` | Derivational | Adverbial ending, often layered as `-al + -ly`. |
| `-ish` | Derivational | Somewhat, resembling, approximate, or nationality-related. |
| `-ation` | Derivational | Action, process, state, or result nouns. |
| `-ful` | Derivational | Full of or characterized by. |
| `-ability` | Derivational | Abstract noun from an `-able` adjective; often layered. |
| `-ization` | Derivational | Process/result noun from an `-ize` verb. |
| `-ship` | Derivational | State, relationship, office, skill, or collective status. |
| `-ment` | Derivational | Action, process, result, product, or means. |
| `-ion` | Derivational | Action, process, state, or result nouns; stem alternations are common. |
| `-ian` | Derivational | Person associated with a place, field, or activity; related adjectives. |
| `-or` | Derivational | Agent or instrument nouns. |
| `-ive` | Derivational | Adjectives describing nature, tendency, or function. |
| `-ee` | Derivational | Person receiving or participating in an action; some exceptions are active participants. |
| `-hood` | Derivational | State, period, condition, group, or relationship. |

## Evidence

The first pass uses Cambridge's suffix overview and adjective-form references, Cambridge Grammar of English's distinction between derivational and inflectional suffixes, the U.S. National Library of Medicine's lexical suffix inventory, and Athabasca University's word-formation guide.

- Cambridge Dictionary, Grammar: <https://dictionary.cambridge.org/grammar/british-grammar/suffixes>
- Cambridge Dictionary, Adjectives: forms: <https://dictionary.cambridge.org/uk/grammar/british-grammar/adjectives-ing-and-ed>
- Cambridge Grammar of English, spelling and suffixes: <https://content.fimsschools.com/ebooks/English%2002/Cambridge%20Grammar%20of%20English.pdf#page=865>
- U.S. National Library of Medicine, suffix list: <https://lhncbc.nlm.nih.gov/LSG/Projects/lvg/current/docs/designDoc/UDF/derivations/suffixList.html>
- Athabasca University, word forms: <https://www.athabascau.ca/write-site/english-grammar-handbook/concise-esl-support/word-forms.html>

## Safeguards and next review

- Suffix labels with multiple functions are classified by sense, not treated as one undifferentiated rule.
- Inflectional `-ed`, `-est`, and archaic `-eth` are not accepted as ordinary derivational relationships.
- `-er` keeps agentive noun formation separate from comparative inflection.
- Layered formations such as `-able + -ity` and `-ize + -ation` require immediate-base review.
- Every source edge remains pending human review. No edge is approved and production approval remains false.
- This inventory does not create or delete lexical relationships, and does not modify the Boku application.

The workflow overlays these form-level classifications into the generated affix inventory while preserving all source row IDs and leaving every edge decision pending.
