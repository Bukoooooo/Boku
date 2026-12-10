# Boundary Placeholder Endpoint Diagnostic Note

## Scope

This note records a focused inspection of the 188 split-boundary proposals in the successful research workflow artifact. It distinguishes generic source placeholders from graph endpoints that exist as lemmas but lack a POS-specific node.

## Findings

The relationship-shape diagnostic classified 19 proposals as `unresolved_placeholder_endpoint`.

- **16 proposals** have the literal source lemma `prefix` in the pinned MorphyNet source row. This is a generic source token, not a lexical base. Their source-row audit status is `placeholder_endpoint_unresolved`.
- **3 proposals** involve graph endpoints represented by unresolved POS-specific nodes:
  - `twain#adjective → between#unknown` (source row 799)
  - `till#noun → until#unknown` (source row 2095)
  - `roundaround#unknown → around#unknown` (source row 2790)

The latter cases should not be described as proof that the written lemmas are non-words. In two cases, the lemma itself has lexical attestations but the graph endpoint is missing the required POS-specific node. The `roundaround` source endpoint also lacks external lexical support in the audit.

## Diagnostic wording correction

The classifier rationale was refined from “non-lexical placeholder” to:

> At least one endpoint is represented by a placeholder node, often because its required POS-specific node is missing; resolve the endpoint before linguistic review.

A regression test covers a lexical lemma whose POS-specific endpoint node is missing.

## Decision boundary

These labels remain diagnostic routing hints only. They do not validate or invalidate a derivational relationship, alter source rows, change family membership, or approve/reject any proposal.

- Total proposals: 188
- Placeholder-endpoint diagnostics: 19
- Human decisions pending: 188
- Approved proposals: 0
- Production approvals: 0
