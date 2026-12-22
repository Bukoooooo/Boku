import test from "node:test";
import assert from "node:assert/strict";
import { getWordRelationshipContext } from "../word-relationships.mjs";

const review = {
  editorial_review: { status: "accepted" },
  rights_review: { status: "cleared_for_this_distribution" }
};

function edge(id, kind, subject, object, direction = "subject_to_object", status = "accepted") {
  return {
    relationship_id: id,
    kind,
    subject: { form: subject, language: "en", part_of_speech: ["noun"] },
    object: { form: object, language: "en", part_of_speech: ["noun"] },
    relation: { label: kind, direction },
    editorial_review: { status, reviewer_ref: "test", reviewed_at: "2026-12-22T00:00:00Z", rationale: "test", evidence_ref: "test" },
    rights_review: { status: "cleared_for_this_distribution", decision_ref: "test" }
  };
}

test("separates derivational parents, children and inflections", () => {
  const index = { relationships: [
    edge("a", "derivation", "create", "creation"),
    edge("b", "derivation", "creation", "recreation"),
    edge("c", "inflection", "create", "creates")
  ] };
  const result = getWordRelationshipContext(index, "Creation");
  assert.deepEqual(result.derivation.parents.map(x => x.other.form), ["create"]);
  assert.deepEqual(result.derivation.children.map(x => x.other.form), ["recreation"]);
  assert.deepEqual(result.inflections, []);
});

test("does not expose unreviewed or rights-pending relationships", () => {
  const candidate = edge("a", "derivation", "create", "creation", "subject_to_object", "candidate");
  const pendingRights = edge("b", "derivation", "create", "creative");
  pendingRights.rights_review.status = "pending";
  const result = getWordRelationshipContext({ relationships: [candidate, pendingRights] }, "create");
  assert.equal(result.derivation.children.length, 0);
});

test("keeps symmetric semantic relations distinct", () => {
  const synonym = edge("a", "semantic_relation", "large", "big", "symmetric");
  const result = getWordRelationshipContext({ relationships: [synonym] }, "big");
  assert.equal(result.semantic.length, 1);
  assert.equal(result.semantic[0].other.form, "large");
  assert.equal(result.derivation.children.length, 0);
});

test("returns an empty typed structure for unknown words", () => {
  const result = getWordRelationshipContext({ relationships: [] }, "unknown");
  assert.deepEqual(result.derivation, { parents: [], children: [] });
  assert.deepEqual(result.inflections, []);
});
