# Morphology case studies: beauty and happy

Date: 2026-12-12

Status: independent lexical/etymological research for human review. This note does not approve graph edges or family memberships.

## Purpose

The named-family seeds include dense, useful examples where multiple suffixes and historical layers converge. These are good tests of whether Boku preserves immediate bases, direction, POS, and uncertain segmentation instead of flattening all relatives into one list.

## Case A: beauty

### Evidence-supported English formations

- `beauty → beautiful`: adjective formed with `-ful`. Etymonline explicitly derives beautiful from beauty + -ful.
- `beautiful → beautifully`: adverb formed with `-ly`; Etymonline lists “Related: Beautifully” under beautiful.
- `beauty → beautify`: verb formed with `-fy`; Etymonline explicitly says beautify is from beauty + -fy.
- `beauty → beauteous`: adjective formed with `-ous`; Etymonline explicitly derives beauteous from beauty + -ous.
- `beauteous → beauteously`: regular adverbial formation is supported by Etymonline's entry, which lists beauteously as a related form.
- `beauty → beautician`: the word is formed from beauty with an ending modeled on technician. This is not simply a productive suffix `-ician` attached to any noun; preserve the lexicalized formation note.
- `beautification`: Etymonline describes it as beauty + `-fication`, while Wiktionary describes it as beautify + `-ication`. These analyses differ in immediate-base segmentation. Keep the word in the broader beauty-related group, but do not force a single direct parent edge until the chosen dictionary/source policy resolves the segmentation.

Sources:
- Etymonline, [beautiful](https://www.etymonline.com/word/beautiful): beautiful from beauty + -ful; lists beautifully as related.
- Etymonline, [beautify](https://www.etymonline.com/word/beautify): beautify from beauty + -fy.
- Etymonline, [beauteous](https://www.etymonline.com/word/beauteous): beauteous from beauty + -ous; lists beauteously and beauteousness as related.
- Etymonline, [beautification](https://www.etymonline.com/word/beautification): beauty + -fication.
- Wiktionary, [beautification](https://en.wiktionary.org/wiki/beautification): beautify + -ication.
- Etymonline, [beautician](https://www.etymonline.com/word/beautician): beauty + ending modeled on technician.

### Graph and WordCard implications

1. Preserve the immediate English bases where sources agree: beauty → beautiful, beauty → beautify, beauty → beauteous.
2. Keep beautiful → beautifully and beauteous → beauteously as separate POS-changing edges.
3. Do not create beautiful → beauteous merely because the words are near-synonyms.
4. Treat beautician as a lexicalized formation with its own evidence, not as proof of a broadly productive `-ician` rule.
5. Keep beautification's immediate parent unresolved until source policy chooses between beauty + -fication and beautify + -ication. A family grouping is not a substitute for a directed edge decision.

## Case B: happy

### Evidence-supported formations

- `hap → happy`: historical derivation from the noun hap (“chance, fortune”) plus adjective-forming `-y`. This is a historical English formation; the base hap should remain visible as the immediate base if represented.
- `happy → happily`: adverb formed with `-ly`.
- `happy → happiness`: noun formed with `-ness`.
- `happy → unhappy`: negative adjective formed with `un-`.
- `unhappy → unhappily` or `happily → unhappily`: Etymonline records both analyses as possible (“un- + happily” or “unhappy + -ly”). This is genuine segmentation ambiguity and should remain unresolved rather than duplicated as two confirmed direct edges without a policy for multiple analyses.

Sources:
- Etymonline, [unhappy](https://www.etymonline.com/word/unhappy): unhappy from un- + happy; happy from hap + -y; gives historical sense development.
- Etymonline, [unhappily](https://www.etymonline.com/word/unhappily): unhappily from un- + happily, or unhappy + -ly.
- Etymonline, [happily](https://www.etymonline.com/word/happily): happily from happy + -ly.

### Graph and WordCard implications

1. Do not treat `hap` and `happy` as interchangeable modern synonyms; the historical base relationship should carry a historical/formation note.
2. Keep happy → happily and happy → happiness as distinct derivations with different POS outcomes.
3. Keep happy → unhappy as a prefixal edge.
4. Preserve the ambiguity of unhappily's immediate base. If the graph supports alternative analyses, label them as competing analyses, not two simultaneously certain derivations.
5. The comparative forms happier and happiest belong to inflection, not derivational family membership.

## Cross-case rules reinforced

- A family view can contain direct derivations, historical bases, and lexicalized relatives, but each displayed relation needs its own type.
- A word's presence in a family does not prove the edge to its apparent neighbor.
- Alternative segmentations must be represented explicitly as ambiguity or competing analyses.
- POS changes are useful evidence, but they do not independently prove derivation.
- No edge, family, or vocabulary record is approved by this note.


### Additional happy-family form

- `unhappiness` is explicitly formed from `unhappy + -ness`, so the immediate base is the adjective `unhappy`, not directly `happy`.

Source: [unhappiness](https://www.etymonline.com/word/unhappiness).
