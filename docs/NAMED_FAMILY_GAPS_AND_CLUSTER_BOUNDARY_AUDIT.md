# Named-family gap and cluster-boundary audit

**Date:** 2026-12-11  
**Input:** successful workflow #1083, artifact `16509815774`  
**Branch:** `research/word-family-expansion-2026-12-09`

## Purpose

Investigate the four missing expected forms and three named families spanning multiple exploratory graph clusters. This is a diagnostic/evidence report only. It does not alter the named-family seed list, create edges, approve family membership, or change production data.

## 1. Four expected forms absent from the named-family export

The named-family audit expected 332 forms across 31 families and found 328 in the selected anchored components. The four absent forms do not all represent the same kind of gap.

### `organize`: `disorganized`

**Finding:** The exact word exists in MorphyNet, but its component is unanchored and separated from the `organize` component.

Pinned MorphyNet rows:
- Row 222936: `disorganize\tdisorganized\tV\tJ\ted\tsuffix`
- Row 222935: `disorganize\tdisorganisation\tV\tN\tation\tsuffix`
- Row 95879: `disorganize\tdisorganizer\tV\tN\ter\tsuffix`
- Row 62277: `disorganized\tdisorganizedly\tV\tR\tly\tsuffix`

The unanchored component contains `disorganize`, `disorganized`, `disorganisation`, and related forms, but it has no MorphyNet edge connecting `organize` to `disorganize`. Etymonline traces *disorganize* to French *désorganiser*, from *dés-* + *organiser* (“organize”), and lists *disorganized* as a related form: https://www.etymonline.com/word/disorganize. Webster 1913 explicitly analyzes the formation as prefix `dis-` + `organize`: https://historicdictionary.com/word/disorganize.

**Interpretation:** A plausible evidence-supported route is `organize → disorganize → disorganized`, but the first edge is not present in the pinned MorphyNet graph and must remain a separately sourced candidate. The second edge is explicitly present in MorphyNet. Because the history includes a French borrowing, document the historical route rather than silently inventing an edge. This case is a graph-coverage gap, not a missing lexical form.

### `develop`: `underdeveloped`

**Finding:** The exact word appears in MorphyNet only as the source of a further suffixal form, not as a member connected to the `develop` component.

Pinned MorphyNet row:
- Row 76096: `underdeveloped\tunderdevelopedness\tJ\tN\tness\tsuffix`

The source also contains a different word, `undeveloped`, at:
- Row 6417: `developed\tundeveloped\tJ\tJ\tun\tprefix`

Etymonline explicitly analyzes *underdeveloped* as `under +` the past participle of *develop*, first recorded in photography in 1892: https://www.etymonline.com/word/under-developed.

**Interpretation:** Do not confuse `underdeveloped` with `undeveloped`. The former is formed from the participial form `developed` plus `under-`; the latter has its own MorphyNet `un-` edge from `developed`. A family route may be represented through the participle/inflection layer, but the system must not pretend that `underdeveloped` is a direct suffixal/prefixal derivation from the bare verb `develop`. The word is source-attested and externally attested; its absence from the anchored family is a relation-path coverage gap.

### `develop`: `redeveloped`

**Finding:** The exact form is absent from the pinned MorphyNet derivational TSV. The related base `redevelop` is present:
- Row 27342: `develop\tredevelop\tV\tV\tre\tprefix`
- Row 223200: `redevelop\tredevelopment\tV\tN\tment\tsuffix`

Cambridge identifies *redeveloped* as the past simple and past participle of *redevelop*: https://dictionary.cambridge.org/dictionary/english/redeveloped.

**Interpretation:** This is an inflectional form, not a missing derivational edge. It should be handled by the verb's inflection/conjugation data or a clearly marked participial-adjective sense where independently justified, not added as a new derivational family member merely to satisfy the seed list.

### `manage`: `mismanaged`

**Finding:** The exact form is absent from the pinned MorphyNet derivational TSV. Its derivational base is present:
- Row 25540: `manage\tmismanage\tV\tV\tmis\tprefix`
- Row 215145: `mismanage\tmismanagement\tV\tN\tment\tsuffix`

Dictionary.com identifies *mismanaged* as the past tense and past participle of *mismanage*: https://www.dictionary.com/browse/mismanaged.

**Interpretation:** This is an inflectional form of the already-present derived verb `mismanage`, not a missing derivational edge. Keep it in inflection/conjugation data, not as a separate derivational node unless a distinct lexicalized adjective sense is evidenced.

## 2. Why three named families span multiple graph clusters

### `necessary`

The expected forms divide into two graph clusters:
- Cluster 4562: `necessary`, `necessarily`, `unnecessary`, `unnecessariness`.
- Cluster 4563: `necessity`, `necessitate`, `necessitous`, `necessitously`.

The MorphyNet source has a `necessary → necessarily` suffix edge and `necessary → unnecessary` prefix edge, while `necessity → necessitate` and `necessity → necessitous` are separate branches. The curated external etymology note states that *necessary* derives from Latin *necessarius*, while *necessity* derives from Latin *necessitas*, both ultimately based on *necesse*. It explicitly recommends a shared etymological-root family with multiple English anchors and says not to invent a direct `necessary → necessity` edge. Sources: https://www.etymonline.com/word/necessary and https://www.etymonline.com/word/necessitate.

**Interpretation:** The split is linguistically defensible. It reflects distinct Latin borrowing/formation histories, not necessarily a broken derivational graph. A WordCard may present the words as historically related while keeping the English derivational branches separate.

### `form`

The expected forms span five clusters:
- `form` / `formation` / `transform` / `transformation` and related `inform` / `information` branch.
- `formal` / `formality` / `formalize` branch.
- `formative` branch.
- `reform` / `reformation` branch.
- `conform` / `conformity` / `conformist` branch.

The pinned MorphyNet data does contain specific edges such as `form → formation`, `form → inform`, `formal → formality`, `inform → information`, and `transform → transformation`. However, the curated etymology note explains that several English forms entered through distinct Latin formations or borrowings: *formal* from Latin *formalis*; *transform* from Latin *transformare*; *information* from Latin *informatio/informare*; and *formation* has its own Latin noun history. It cautions that a shared historical base does not imply direct modern English edges between every member. Sources: https://www.etymonline.com/word/form, https://www.etymonline.com/word/formal, https://www.etymonline.com/word/transform, https://www.etymonline.com/word/information.

**Interpretation:** Do not merge all five clusters by spelling or root resemblance. Preserve exact direct edges where independently supported, and represent shared Latin ancestry as a distinct historical relationship layer rather than a synthetic derivational tree.

### `develop`

The two clusters are:
- Cluster 2176: `develop`, `development`, `developer`, `developmental`, `redevelop`, `redevelopment`, and related forms.
- Cluster 2177: `undeveloped` and its derivatives.

MorphyNet row 6417 records `developed → undeveloped`, not `develop → undeveloped`. The graph does not include the inflectional step `develop → developed`, so the participial branch is separated from the base verb. Etymonline traces *develop* through French and Old French; the source graph's split reflects the fact that the participle is not automatically a derivational lemma. Source: https://www.etymonline.com/word/develop.

**Interpretation:** This is an expected consequence of separating inflection from derivation. Preserve the participial bridge in a distinct inflection layer if the learner-facing family design needs to display the relation. Do not add a false direct derivation edge from `develop` to `undeveloped`.

## 3. Implications for Boku's WordCard and data model

1. Derivational families, inflectional forms, and historical/etymological relatives must be distinct relationship types.
2. A missing form in the derivational graph may still be lexically valid and may be reachable through an inflectional bridge or an unanchored intermediate.
3. Do not force graph components together just because a named family seed shares a Latin or Greek root.
4. If the interface displays broader historical relatives, label them separately from direct word-family derivatives.
5. Do not treat the four missing forms as four simple data-import tasks: two are participial/inflectional forms, one is a historical prefixal branch with an unanchored intermediate, and one is a participle-based adjective with an unrepresented inflectional bridge.

## Decision state

All 31 named-family audits remain diagnostic. All family decisions remain pending. This report adds no edges, no approvals, no vocabulary entries, and no production changes.
