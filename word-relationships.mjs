/**
 * Read-only lookup helpers for the typed learner relationship index.
 *
 * The index is a reviewed projection, not a research candidate graph.
 * The helper keeps derivations, inflections, semantic relations and etymology
 * in separate collections and never infers relationships from spelling.
 */

const DEFAULT_KINDS = ["derivation", "inflection", "semantic_relation", "etymology"];

function normalizeForm(value) {
  return String(value ?? "").trim().toLocaleLowerCase("en");
}

function isDisplayableRelationship(row) {
  return row?.editorial_review?.status === "accepted"
    && row?.rights_review?.status === "cleared_for_this_distribution";
}

function endpointMatches(endpoint, form) {
  return normalizeForm(endpoint?.form) === normalizeForm(form);
}

function orientRelationship(row, selectedForm) {
  const subjectMatches = endpointMatches(row.subject, selectedForm);
  const objectMatches = endpointMatches(row.object, selectedForm);
  const direction = row.relation?.direction;

  if (direction === "symmetric") {
    if (subjectMatches) return { relationship: row, direction: "symmetric", other: row.object };
    if (objectMatches) return { relationship: row, direction: "symmetric", other: row.subject };
    return null;
  }

  if (subjectMatches) return { relationship: row, direction: "outgoing", other: row.object };
  if (objectMatches) return { relationship: row, direction: "incoming", other: row.subject };
  return null;
}

/**
 * Return direct, typed relationships for a word.
 * Derivational parents and children are separate from grammatical inflections.
 */
export function getWordRelationshipContext(index, form, options = {}) {
  const selected = normalizeForm(form);
  if (!selected || !Array.isArray(index?.relationships)) {
    return { word: String(form ?? ""), derivation: { parents: [], children: [] },
      inflections: [], semantic: [], etymology: [] };
  }

  const allowedKinds = new Set(options.kinds ?? DEFAULT_KINDS);
  const result = {
    word: String(form),
    derivation: { parents: [], children: [] },
    inflections: [],
    semantic: [],
    etymology: []
  };

  for (const row of index.relationships) {
    if (!allowedKinds.has(row?.kind) || !isDisplayableRelationship(row)) continue;
    const oriented = orientRelationship(row, selected);
    if (!oriented) continue;

    const item = {
      relationshipId: row.relationship_id,
      relation: row.relation,
      other: oriented.other,
      direction: oriented.direction
    };

    if (row.kind === "derivation") {
      if (oriented.direction === "incoming") result.derivation.parents.push(item);
      else result.derivation.children.push(item);
    } else if (row.kind === "inflection") {
      result.inflections.push(item);
    } else if (row.kind === "semantic_relation") {
      result.semantic.push(item);
    } else if (row.kind === "etymology") {
      result.etymology.push(item);
    }
  }

  for (const collection of [
    result.derivation.parents, result.derivation.children,
    result.inflections, result.semantic, result.etymology
  ]) {
    collection.sort((a, b) => normalizeForm(a.other?.form).localeCompare(normalizeForm(b.other?.form)));
  }

  return result;
}
