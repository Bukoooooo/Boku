"""Synthetic-only tests for source-partition attribution notice generation."""
import unittest
import json
from pathlib import Path

from research.datasets.build_source_partition_notices import build_notices, validate_license_register, LICENSE_REGISTER_KEYS, strict_json_loads
from research.datasets.build_lineage_dependency_requirements import build_requirements, SOURCE_REGISTER_KEYS
from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID

MANIFEST = {
    "snapshot": {"repository": "synthetic-fixture", "revision": "a" * 40},
    "sources": [{
        "id": "morphynet",
        "name": "Synthetic MorphyNet source",
        "licence": "CC BY-SA 3.0",
        "licence_id": "CC-BY-SA-3.0",
        "attribution": "Synthetic attribution",
        "status": "review_required",
        "cautions": ["Synthetic caution."],
        "upstream_data_dependencies": ["Wiktionary", "CogNet"],
        "upstream_repository": "https://example.org/morphynet",
        "upstream_doi": "10.1234/example",
    }]
}
ROOT = Path(__file__).resolve().parents[2]
PINNED_MANIFEST = json.loads((ROOT / "data/research/dataset_source_manifest_2026-12-12.json").read_text())
PINNED_REGISTER = json.loads((ROOT / "research/datasets/source_license_register.json").read_text())

LICENSE_REGISTER = {
    "schema_version": 1,
    "purpose": "Synthetic source licence register fixture.",
    "datasets": {
        "MorphyNet": {
            "license": "CC BY-SA 3.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/3.0/",
            "conditions": ["Preserve attribution.", "Share adaptations alike."],
            "integration_status": "review_required",
        }
    }
}
REQUIREMENTS = build_requirements(MANIFEST, LICENSE_REGISTER)
SNAPSHOT_DIGEST = build_snapshot_digest_index(MANIFEST)["morphynet"]


def assertion(source_file="english.tsv"):
    return {
        "assertion_id": "assertion:synthetic:0001",
        "source": {
            "dataset_id": "morphynet",
            "dataset_version": MANIFEST["snapshot"]["revision"],
            "source_file": source_file,
            "source_record_locator": "row:17",
            "source_record_hash": "a" * 64,
            "source_snapshot_sha256": SNAPSHOT_DIGEST,
            "transformation_id": TRANSFORMATION_ID,
            "licence_id": "CC-BY-SA-3.0",
            "attribution_id": "Synthetic attribution",
        },
    }


class SourcePartitionNoticeTests(unittest.TestCase):
    def test_duplicate_json_keys_in_notice_inputs_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"source":"one","source":"two"}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"source":{"dataset_id":"morphynet","dataset_id":"catvar"}}')

    def test_pinned_source_license_register_matches_schema(self):
        validate_license_register(PINNED_REGISTER)

    def test_source_license_register_missing_data_license_url_is_rejected(self):
        invalid = json.loads(json.dumps(LICENSE_REGISTER))
        del invalid['datasets']['MorphyNet']['license_url']
        with self.assertRaisesRegex(ValueError, 'schema validation failed'):
            validate_license_register(invalid)

    def test_source_license_register_invalid_license_url_is_rejected(self):
        invalid = json.loads(json.dumps(LICENSE_REGISTER))
        invalid['datasets']['MorphyNet']['license_url'] = 'not-a-url'
        with self.assertRaisesRegex(ValueError, 'schema validation failed'):
            validate_license_register(invalid)
    def test_upstream_dependency_requires_license_and_repository_links(self):
        invalid = json.loads(json.dumps(PINNED_REGISTER))
        del invalid['datasets']['MorphyNet']['upstream_dependencies']['CogNet']['license_url']
        with self.assertRaisesRegex(ValueError, 'schema validation failed'):
            validate_license_register(invalid)

    def test_upstream_dependency_rejects_relative_repository_reference(self):
        invalid = json.loads(json.dumps(PINNED_REGISTER))
        invalid['datasets']['MorphyNet']['upstream_dependencies']['CogNet']['repository'] = 'relative/path'
        with self.assertRaisesRegex(ValueError, 'schema validation failed'):
            validate_license_register(invalid)
    def test_every_dataset_maps_to_an_existing_license_register_entry(self):
        source_ids = {row["id"] for row in PINNED_MANIFEST["sources"]}
        self.assertTrue(source_ids.issubset(LICENSE_REGISTER_KEYS))
        for dataset_id in source_ids:
            register_key = LICENSE_REGISTER_KEYS[dataset_id]
            self.assertEqual(register_key, SOURCE_REGISTER_KEYS[dataset_id])
            self.assertIn(register_key, PINNED_REGISTER["datasets"])
            entry = PINNED_REGISTER["datasets"][register_key]
            self.assertTrue(entry.get("license_url") or entry.get("data_license_url"), dataset_id)



    def test_wrong_transformation_id_blocks_notice_generation(self):
        row = assertion()
        row["source"]["transformation_id"] = "other-transform"
        with self.assertRaisesRegex(ValueError, "transformation ID"):
            build_notices([row], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)

    def test_dataset_version_mismatch_blocks_notice_generation(self):
        row = assertion()
        row["source"]["dataset_version"] = "other-version"
        with self.assertRaisesRegex(ValueError, "does not match pinned source manifest"):
            build_notices([row], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)

    def test_snapshot_digest_mismatch_blocks_notice_generation(self):
        row = assertion()
        row["source"]["source_snapshot_sha256"] = "f" * 64
        with self.assertRaisesRegex(ValueError, "does not match pinned source manifest"):
            build_notices([row], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)

    def test_tampered_condition_inventory_is_rejected(self):
        forged = json.loads(json.dumps(REQUIREMENTS))
        forged["sources"][0]["review_condition_ids"] = []
        with self.assertRaisesRegex(ValueError, "does not match the pinned source registers"):
            build_notices([assertion()], MANIFEST, LICENSE_REGISTER, forged)
    def test_same_partition_rows_create_one_notice(self):
        notices = build_notices([assertion(), assertion()], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)
        self.assertEqual(len(notices), 1)
        self.assertEqual(notices[0]["source_partition"], "english.tsv")

    def test_different_source_files_create_separate_notices(self):
        notices = build_notices(
            [assertion("english.tsv"), assertion("segmentation.tsv")],
            MANIFEST, LICENSE_REGISTER, REQUIREMENTS,
        )
        self.assertEqual(len(notices), 2)
        self.assertNotEqual(notices[0]["notice_id"], notices[1]["notice_id"])

    def test_notice_preserves_conditions_and_lineage_warnings(self):
        notice = build_notices([assertion()], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)[0]
        self.assertEqual(len(notice["licence_conditions"]), 2)
        self.assertEqual(notice["upstream_dependency_notes"], ["Wiktionary", "CogNet"])
        self.assertEqual(len(notice["source_references"]), 2)
        self.assertEqual(notice["licence_url"], "https://creativecommons.org/licenses/by-sa/3.0/")
        self.assertIsNone(notice["source_notice_url"])
        self.assertEqual(notice["upstream_dependency_references"], [])
        self.assertEqual(notice["review_condition_ids"], ["cond:morphynet:001", "cond:morphynet:002"])
        self.assertFalse(notice["rights_cleared"])
        self.assertFalse(notice["production_authorized"])

    def test_catvar_notice_preserves_osl_1_1_license_reference(self):
        versions = build_dataset_version_index(PINNED_MANIFEST)
        digests = build_snapshot_digest_index(PINNED_MANIFEST)
        source_meta = next(row for row in PINNED_MANIFEST['sources'] if row['id'] == 'catvar')
        row = {'source': {
            'dataset_id': 'catvar',
            'dataset_version': versions['catvar'],
            'source_file': 'catvar.tsv',
            'source_snapshot_sha256': digests['catvar'],
            'transformation_id': TRANSFORMATION_ID,
            'licence_id': source_meta['licence_id'],
            'attribution_id': source_meta['attribution'],
        }}
        requirements = build_requirements(PINNED_MANIFEST, PINNED_REGISTER)
        notice = build_notices([row], PINNED_MANIFEST, PINNED_REGISTER, requirements)[0]
        self.assertEqual(notice['licence_url'], 'https://spdx.org/licenses/OSL-1.1.html')
    def test_etymology_db_notice_uses_data_license_not_code_license(self):
        versions = build_dataset_version_index(PINNED_MANIFEST)
        digests = build_snapshot_digest_index(PINNED_MANIFEST)
        source_meta = next(row for row in PINNED_MANIFEST['sources'] if row['id'] == 'etymology_db')
        row = {'source': {
            'dataset_id': 'etymology_db',
            'dataset_version': versions['etymology_db'],
            'source_file': 'etymology.jsonl',
            'source_snapshot_sha256': digests['etymology_db'],
            'transformation_id': TRANSFORMATION_ID,
            'licence_id': source_meta['licence_id'],
            'attribution_id': source_meta['attribution'],
        }}
        requirements = build_requirements(PINNED_MANIFEST, PINNED_REGISTER)
        notice = build_notices([row], PINNED_MANIFEST, PINNED_REGISTER, requirements)[0]
        self.assertEqual(notice['licence_url'], PINNED_REGISTER['datasets']['Etymology-DB']['data_license_url'])
        self.assertNotEqual(notice['licence_url'], PINNED_REGISTER['datasets']['Etymology-DB']['code_license_url'])
    def test_pinned_oewn_notice_preserves_exact_underlying_license_notice(self):
        versions = build_dataset_version_index(PINNED_MANIFEST)
        digests = build_snapshot_digest_index(PINNED_MANIFEST)
        source_meta = next(row for row in PINNED_MANIFEST['sources'] if row['id'] == 'open_english_wordnet')
        row = {'source': {
            'dataset_id': 'open_english_wordnet',
            'dataset_version': versions['open_english_wordnet'],
            'source_file': 'dict/index.noun',
            'source_snapshot_sha256': digests['open_english_wordnet'],
            'transformation_id': TRANSFORMATION_ID,
            'licence_id': source_meta['licence_id'],
            'attribution_id': source_meta['attribution'],
        }}
        requirements = build_requirements(PINNED_MANIFEST, PINNED_REGISTER)
        notice = build_notices([row], PINNED_MANIFEST, PINNED_REGISTER, requirements)[0]
        self.assertEqual(notice['licence_url'], 'https://creativecommons.org/licenses/by/4.0/')
        self.assertEqual(notice['source_notice_url'], PINNED_REGISTER['datasets']['Open-English-WordNet']['source_notice_url'])
        self.assertIn('WNDB_License.txt', notice['source_notice_url'])
    def test_pinned_morphynet_notice_preserves_cognet_license_reference(self):
        versions = build_dataset_version_index(PINNED_MANIFEST)
        digests = build_snapshot_digest_index(PINNED_MANIFEST)
        source_meta = next(row for row in PINNED_MANIFEST['sources'] if row['id'] == 'morphynet')
        row = {'source': {
            'dataset_id': 'morphynet',
            'dataset_version': versions['morphynet'],
            'source_file': 'english/eng.derivational.v1.tsv',
            'source_snapshot_sha256': digests['morphynet'],
            'transformation_id': TRANSFORMATION_ID,
            'licence_id': source_meta['licence_id'],
            'attribution_id': source_meta['attribution'],
        }}
        requirements = build_requirements(PINNED_MANIFEST, PINNED_REGISTER)
        notice = build_notices([row], PINNED_MANIFEST, PINNED_REGISTER, requirements)[0]
        self.assertEqual(notice['licence_url'], 'https://creativecommons.org/licenses/by-sa/3.0/')
        self.assertEqual(len(notice['upstream_dependency_references']), 1)
        cognet = notice['upstream_dependency_references'][0]
        self.assertEqual(cognet['name'], 'CogNet')
        self.assertEqual(cognet['license_display'], 'CC BY-NC-SA 4.0')
        self.assertEqual(cognet['licence_url'], 'https://creativecommons.org/licenses/by-nc-sa/4.0/')
        self.assertIn('not proven', cognet['exact_release_status'])
    def test_row_locators_and_hashes_are_not_exported(self):
        notice = build_notices([assertion()], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)[0]
        serialized = str(notice)
        self.assertNotIn("row:17", serialized)
        self.assertNotIn("a" * 64, serialized)
        self.assertNotIn("source_record_locator", serialized)
        self.assertNotIn("source_record_hash", serialized)

    def test_mismatched_licence_is_rejected(self):
        row = assertion()
        row["source"]["licence_id"] = "MIT"
        with self.assertRaisesRegex(ValueError, "licence ID"):
            build_notices([row], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)

    def test_mismatched_attribution_is_rejected(self):
        row = assertion()
        row["source"]["attribution_id"] = "Other attribution"
        with self.assertRaisesRegex(ValueError, "attribution"):
            build_notices([row], MANIFEST, LICENSE_REGISTER, REQUIREMENTS)

    def test_missing_license_register_entry_is_rejected(self):
        empty_register = {"schema_version": 1, "purpose": "Empty synthetic register.", "datasets": {}}
        with self.assertRaisesRegex(ValueError, "source-license-register entry is missing"):
            build_notices([assertion()], MANIFEST, empty_register, REQUIREMENTS)

    def test_notice_order_is_deterministic(self):
        rows = [assertion("z.tsv"), assertion("a.tsv")]
        forward = build_notices(rows, MANIFEST, LICENSE_REGISTER, REQUIREMENTS)
        reverse = build_notices(list(reversed(rows)), MANIFEST, LICENSE_REGISTER, REQUIREMENTS)
        self.assertEqual(forward, reverse)



if __name__ == "__main__":
    unittest.main()
