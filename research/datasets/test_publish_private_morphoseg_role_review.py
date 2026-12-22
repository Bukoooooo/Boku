import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from research.datasets.publish_private_morphoseg_role_review import (
    FILES, PRIVATE_PATH, build_private_zip,
)


class PrivateMorphoSegRoleReviewPublisherTests(unittest.TestCase):
    def test_archive_path_is_revision_versioned(self):
        self.assertRegex(
            PRIVATE_PATH,
            r"^review-queues/morphoseg-fixie-role-review-2026-12-14-[A-Za-z0-9_-]+\.zip$",
        )

    def test_archive_contains_only_private_review_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("private test payload", encoding="utf-8")
            (root / "morphoseg-fixie-private-review/role-review.json").write_text(
                json.dumps({"items": []}), encoding="utf-8")
            (root / "morphoseg-fixie-private-review/integrity-review.json").write_text(
                json.dumps({"priority": "P1_integrity_or_role_label_problem",
                            "automatic_repair": False, "items": [
                                {"item_id": "a" * 64, "word": "p1-example"}
                            ]}), encoding="utf-8")
            (root / "morphoseg-fixie-private-review/priority-2-review.json").write_text(
                json.dumps({"priority": "P2_role_conflict_or_unresolved_alignment",
                            "automatic_role_resolution": False, "items": [
                                {"pair_id": "b" * 64, "word": "p2-example"}
                            ]}), encoding="utf-8")
            (root / "morphoseg-fixie-private-review/priority-3-review.json").write_text(
                json.dumps({"priority": "P3_multiple_analyses",
                            "automatic_analysis_selection": False, "items": [
                                {"item_id": "c" * 64, "word": "p3-example"}
                            ]}), encoding="utf-8")
            (root / "morphoseg-fixie-private-review/priority-4-review.json").write_text(
                json.dumps({"priority": "P4_surface_segmentation_disagreement",
                            "automatic_segmentation_selection": False, "items": [
                                {"item_id": "d" * 64, "word": "p4-example"}
                            ]}), encoding="utf-8")
            report_path = root / "morphoseg-fixie-role-audit/role-audit.json"
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(json.dumps({
                "review_priority_counts_exclusive": {
                    "P1_integrity_or_role_label_problem": 1,
                    "P2_role_conflict_or_unresolved_alignment": 1,
                    "P3_multiple_analyses": 1,
                    "P4_surface_segmentation_disagreement": 1
                },
                "review_queue_items": 4
            }), encoding="utf-8")
            payload = build_private_zip(root)
            archive_path = root / "packet.zip"
            archive_path.write_bytes(payload)
            with zipfile.ZipFile(archive_path) as archive:
                self.assertEqual(set(archive.namelist()), set(FILES))
                self.assertEqual(
                    archive.read("morphoseg-fixie-private-review/role-review.json"),
                    b'{"items": []}',
                )
                integrity = json.loads(archive.read(
                    "morphoseg-fixie-private-review/integrity-review.json"))
                self.assertEqual(len(integrity["items"]), 1)
                self.assertFalse(integrity["automatic_repair"])
                p2 = json.loads(archive.read(
                    "morphoseg-fixie-private-review/priority-2-review.json"))
                self.assertEqual(len(p2["items"]), 1)
                self.assertFalse(p2["automatic_role_resolution"])
                p3 = json.loads(archive.read(
                    "morphoseg-fixie-private-review/priority-3-review.json"))
                self.assertEqual(len(p3["items"]), 1)
                self.assertFalse(p3["automatic_analysis_selection"])
                p4 = json.loads(archive.read(
                    "morphoseg-fixie-private-review/priority-4-review.json"))
                self.assertEqual(len(p4["items"]), 1)
                self.assertFalse(p4["automatic_segmentation_selection"])

    def test_invalid_p1_integrity_packet_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("{}", encoding="utf-8")
            (root / "morphoseg-fixie-private-review/role-review.json").write_text(
                json.dumps({"items": []}), encoding="utf-8")
            report_path = root / "morphoseg-fixie-role-audit/role-audit.json"
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(json.dumps({
                "review_priority_counts_exclusive": {
                    "P1_integrity_or_role_label_problem": 0,
                    "P2_role_conflict_or_unresolved_alignment": 0,
                    "P3_multiple_analyses": 0,
                    "P4_surface_segmentation_disagreement": 0
                },
                "review_queue_items": 0
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                build_private_zip(root)

    def test_missing_private_payload_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                build_private_zip(Path(tmp))


if __name__ == "__main__":
    unittest.main()
