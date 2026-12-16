"""Synthetic-only tests for independent private candidate package inspection."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from research.datasets.inspect_private_candidate_package import inspect_package, strict_json_loads
from research.datasets.resolve_owner_allowlist import assertion_digest
from research.datasets.build_private_candidate_package import load_schema
from research.datasets.test_private_candidate_package import (
    build, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER,
)

ROOT = Path(__file__).resolve().parents[2]
ASSERTION_SCHEMA = load_schema(ROOT / "schemas/dataset-assertion.schema.json")


def candidate():
    tmp = tempfile.TemporaryDirectory()
    path = Path(tmp.name) / "candidate.json"
    build(tmp.name)
    return tmp, json.loads(path.read_text(encoding="utf-8"))


class PrivateCandidateInspectorTests(unittest.TestCase):
    def test_duplicate_json_keys_in_inspected_package_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"candidate_only":true,"candidate_only":false}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"source_notices":[{"rights_cleared":false,"rights_cleared":true}]}')

    def test_valid_private_candidate_passes_inspection(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertTrue(summary["private_candidate_package_valid"])
        self.assertFalse(summary["production_authorized"])

    def test_assertion_content_tampering_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["records"][0]["assertion"]["subject"]["form"] = "altered"
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["assertion_content_digest_mismatch"], 1)

    def test_missing_source_notice_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["source_notices"] = []
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["source_notice_coverage_mismatch"], 1)

    def test_duplicate_assertion_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["records"].append(copy.deepcopy(package["records"][0]))
        package["assertion_count"] = 2
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["duplicate_assertion_id"], 1)

    def test_production_authorization_must_remain_false(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["production_authorized"] = True
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["production_authorization_flag_must_be_false"], 1)

    def test_notice_cannot_claim_rights_clearance(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["source_notices"][0]["rights_cleared"] = True
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["notice_overstates_rights_or_authorization"], 1)


    def test_duplicate_notice_review_condition_refs_are_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["source_notices"][0]["review_condition_ids"] = ["cond:synthetic:001", "cond:synthetic:001"]
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["notice_review_condition_references_invalid"], 1)


    def test_missing_review_condition_reference_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["source_notices"][0]["review_condition_ids"] = ["cond:morphynet:forged"]
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["notice_review_condition_inventory_mismatch"], 1)

    def test_notice_for_unknown_inventory_dataset_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["source_notices"][0]["dataset_id"] = "unknown-dataset"
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["notice_dataset_missing_from_lineage_inventory"], 1)


    def test_forged_lineage_inventory_is_rejected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        forged = copy.deepcopy(LINEAGE_REQUIREMENTS)
        forged["sources"][0]["review_condition_ids"] = ["cond:morphynet:forged"]
        summary = inspect_package(
            package, ASSERTION_SCHEMA, forged, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["lineage_inventory_not_canonical"], 1)





    def test_assertion_dataset_version_must_match_manifest(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        record = package["records"][0]
        record["assertion"]["source"]["dataset_version"] = "unapproved-version"
        record["rights_scope"]["dataset_version"] = "unapproved-version"
        record["assertion_content_sha256"] = assertion_digest(record["assertion"])
        summary = inspect_package(
            package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["assertion_dataset_version_not_manifest_pinned"], 1)

    def test_assertion_snapshot_must_match_pinned_source_manifest(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        record = package["records"][0]
        record["assertion"]["source"]["source_snapshot_sha256"] = "f" * 64
        record["rights_scope"]["source_snapshot_sha256"] = "f" * 64
        record["assertion_content_sha256"] = assertion_digest(record["assertion"])
        summary = inspect_package(
            package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["assertion_snapshot_descriptor_not_manifest_pinned"], 1)


    def test_notice_snapshot_scope_mismatch_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["source_notices"][0]["source_snapshot_sha256"] = "f" * 64
        summary = inspect_package(
            package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["source_notice_coverage_mismatch"], 1)


    def test_rights_scope_transformation_mismatch_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["records"][0]["rights_scope"]["transformation_id"] = "other-transform"
        summary = inspect_package(
            package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["rights_scope_transformation_mismatch"], 1)

    def test_rights_scope_snapshot_mismatch_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["records"][0]["rights_scope"]["source_snapshot_sha256"] = "f" * 64
        summary = inspect_package(
            package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["rights_scope_snapshot_mismatch"], 1)

    def test_rights_scope_partition_mismatch_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["records"][0]["rights_scope"]["source_partition"] = "other-partition.tsv"
        summary = inspect_package(
            package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER
        )
        self.assertEqual(summary["error_categories"]["rights_scope_partition_mismatch"], 1)

    def test_rights_scope_source_mismatch_is_detected(self):
        tmp, package = candidate()
        self.addCleanup(tmp.cleanup)
        package["records"][0]["rights_scope"]["dataset_version"] = "other-version"
        summary = inspect_package(package, ASSERTION_SCHEMA, LINEAGE_REQUIREMENTS, PACKAGE_MANIFEST, PACKAGE_LICENSE_REGISTER)
        self.assertEqual(summary["error_categories"]["rights_scope_source_mismatch"], 1)


if __name__ == "__main__":
    unittest.main()
