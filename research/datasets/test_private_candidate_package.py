"""Synthetic-only tests for private candidate package construction."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from research.datasets.build_private_candidate_package import build_package, load_schema, strict_json_loads
from research.datasets.build_lineage_dependency_requirements import build_requirements
from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index
from research.datasets.test_assertion_rights_mappings import assertion, decision, mapping, human_decision
from research.datasets.test_rights_dependency_closure import attestation
from research.datasets.test_owner_allowlist import owner_decision
PACKAGE_MANIFEST = {
    "snapshot": {"repository": "synthetic-fixture", "revision": "a" * 40},
    "sources": [{
        "id": "morphynet",
        "name": "Synthetic MorphyNet source",
        "licence": "CC BY-SA 3.0",
        "licence_id": "CC-BY-SA-3.0",
        "attribution": "Synthetic attribution",
        "status": "review_required",
        "cautions": [],
        "upstream_data_dependencies": [],
        "upstream_dependencies": [],
        "upstream_release": "synthetic-release-1.0",
        "upstream_commit": "b" * 40,
    }]
}
PACKAGE_LICENSE_REGISTER = {"schema_version": 1, "purpose": "Synthetic source licence register fixture.", "datasets": {"MorphyNet": {"conditions": [], "license": "CC BY-SA 3.0", "license_url": "https://creativecommons.org/licenses/by-sa/3.0/", "integration_status": "review_required"}}}
LINEAGE_REQUIREMENTS = build_requirements(PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)

ROOT = Path(__file__).resolve().parents[2]
SCHEMAS = [
    load_schema(ROOT / "schemas/dataset-assertion.schema.json"),
    load_schema(ROOT / "schemas/rights-decision.schema.json"),
    load_schema(ROOT / "schemas/assertion-rights-mapping.schema.json"),
    load_schema(ROOT / "schemas/lineage-dependency-attestation.schema.json"),
    load_schema(ROOT / "schemas/owner-allowlist-decision.schema.json"),
    load_schema(ROOT / "schemas/human-review-decision.schema.json"),
]


def fixture():
    row, rights = assertion(), decision()
    snapshot_digest = build_snapshot_digest_index(PACKAGE_MANIFEST)["morphynet"]
    dataset_version = build_dataset_version_index(PACKAGE_MANIFEST)["morphynet"]
    row["source"]["dataset_version"] = dataset_version
    rights["scope"]["dataset_version"] = dataset_version
    row["source"]["source_snapshot_sha256"] = snapshot_digest
    rights["scope"]["source_snapshot_sha256"] = snapshot_digest
    row["source"].update({
        "dataset_id": "morphynet",
        "dataset_version": dataset_version,
        "source_file": "eng/eng.derivational.v1.tsv",
        "licence_id": "CC-BY-SA-3.0",
        "attribution_id": "Synthetic attribution",
    })
    rights["scope"].update({
        "dataset_id": "morphynet",
        "dataset_version": dataset_version,
        "source_partition": "eng/eng.derivational.v1.tsv",
    })
    linguistic = human_decision(row, role="linguistic_reviewer")
    audience = human_decision(row, role="audience_reviewer")
    return [row], [rights], [mapping(row=row, rights=rights, linguistic=linguistic, audience=audience)], [attestation(rights["scope"])], [owner_decision(row)], [linguistic, audience]


def build(root, output_name="candidate.json", rows=None, rights=None, maps=None, lineage=None, owners=None, human=None, lineage_requirements=None):
    rows0, rights0, maps0, lineage0, owners0, human0 = fixture()
    return build_package(
        rows if rows is not None else rows0,
        rights if rights is not None else rights0,
        maps if maps is not None else maps0,
        lineage if lineage is not None else lineage0,
        owners if owners is not None else owners0,
        human if human is not None else human0,
        LINEAGE_REQUIREMENTS if lineage_requirements is None else lineage_requirements,
        SCHEMAS, root, output_name, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER,
    )


class PrivateCandidatePackageTests(unittest.TestCase):
    def test_duplicate_json_keys_in_package_inputs_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"package_type":"candidate","package_type":"release"}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"records":[{"assertion_id":"one","assertion_id":"two"}]}')

    def test_valid_gates_build_private_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = build(tmp)
            payload = json.loads((Path(tmp) / "candidate.json").read_text())
            self.assertEqual(result["assertion_count"], 1)
            self.assertTrue(payload["candidate_only"])
            self.assertFalse(payload["production_authorized"])
            self.assertTrue(payload["source_notices_generated"])
            self.assertFalse(payload["source_notices_reviewed"])
            self.assertFalse(payload["source_notices_complete"])
            self.assertEqual(len(payload["source_notices"]), 1)
            self.assertEqual(payload["records"][0]["assertion"]["assertion_id"], "assertion:synthetic:0001")

    def test_failed_mapping_gate_prevents_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows, rights, maps, lineage, owners, human = fixture()
            maps[0]["scope"]["source_partition"] = "wrong"
            with self.assertRaisesRegex(ValueError, "approval gates failed"):
                build(tmp, rows=rows, rights=rights, maps=maps, lineage=lineage, owners=owners, human=human)
            self.assertFalse((Path(tmp) / "candidate.json").exists())


    def test_unpinned_dataset_version_prevents_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows, rights, maps, lineage, owners, human = fixture()
            rows[0]["source"]["dataset_version"] = "unapproved-version"
            rights[0]["scope"]["dataset_version"] = "unapproved-version"
            maps[0]["scope"]["dataset_version"] = "unapproved-version"
            ling = human[0]
            aud = human[1]
            ling["dataset_version"] = "unapproved-version"
            aud["dataset_version"] = "unapproved-version"
            maps[0] = mapping(row=rows[0], rights=rights[0], linguistic=ling, audience=aud)
            from research.datasets.resolve_owner_allowlist import assertion_digest
            owners[0]["assertion_content_sha256"] = assertion_digest(rows[0])
            with self.assertRaisesRegex(ValueError, "approval gates failed"):
                build(tmp, rows=rows, rights=rights, maps=maps, lineage=lineage, owners=owners, human=human)
            self.assertFalse((Path(tmp) / "candidate.json").exists())

    def test_no_owner_approval_prevents_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows, rights, maps, lineage, owners, human = fixture()
            owners[0]["status"] = "deferred"
            with self.assertRaisesRegex(ValueError, "no owner-approved assertions"):
                build(tmp, rows=rows, rights=rights, maps=maps, lineage=lineage, owners=owners)

    def test_existing_output_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "candidate.json"
            target.write_text("preserve", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "new file"):
                build(tmp)
            self.assertEqual(target.read_text(), "preserve")

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "inside the private package root"):
                build(tmp, output_name="../escape.json")

    def test_repository_cannot_be_used_as_private_root(self):
        with self.assertRaisesRegex(ValueError, "outside the repository"):
            build(ROOT / "private-candidate-test")

    def test_build_is_byte_deterministic(self):
        with tempfile.TemporaryDirectory() as left, tempfile.TemporaryDirectory() as right:
            build(left)
            build(right)
            self.assertEqual(
                (Path(left) / "candidate.json").read_bytes(),
                (Path(right) / "candidate.json").read_bytes(),
            )


    def test_tampered_review_condition_inventory_blocks_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            lineage = copy.deepcopy(LINEAGE_REQUIREMENTS)
            lineage["sources"][0]["review_condition_ids"] = ["cond:morphynet:forged"]
            with self.assertRaisesRegex(ValueError, "does not match the pinned source registers"):
                build(tmp, lineage_requirements=lineage)
            self.assertFalse((Path(tmp) / "candidate.json").exists())

    def test_multiple_package_scopes_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows, rights, maps, lineage, owners, human = fixture()
            second = copy.deepcopy(owners[0])
            second["approval_id"] = "e" * 32
            second["assertion_id"] = "assertion:synthetic:0002"
            second["assertion_content_sha256"] = "0" * 64
            second["package_scope"]["package_version"] = "other-version"
            # A distinct, valid second assertion and matching mapping are required before scope comparison.
            row2 = copy.deepcopy(rows[0])
            row2["assertion_id"] = "assertion:synthetic:0002"
            rows.append(row2)
            ling2 = human_decision(row2, role="linguistic_reviewer")
            aud2 = human_decision(row2, role="audience_reviewer")
            maps.append(mapping(row=row2, rights=rights[0], linguistic=ling2, audience=aud2))
            second["assertion_content_sha256"] = __import__(
                "research.datasets.resolve_owner_allowlist", fromlist=["assertion_digest"]
            ).assertion_digest(row2)
            maps[-1]["mapping_id"] = "a" * 32
            with self.assertRaisesRegex(ValueError, "exactly one candidate package scope"):
                build(tmp, rows=rows, rights=rights, maps=maps, lineage=lineage, owners=owners + [second], human=human)


if __name__ == "__main__":
    unittest.main()
