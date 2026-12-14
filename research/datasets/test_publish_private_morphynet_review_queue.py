import tempfile
import unittest
from pathlib import Path
from research.datasets.publish_private_morphynet_review_queue import FILES, PRIVATE_PATH, build_private_zip
import zipfile
import io
import json

WORKFLOW = Path('.github/workflows/morphynet-family-queue-build.yml')

class PrivateMorphyNetQueuePublicationTests(unittest.TestCase):
    def test_zip_contains_exact_expected_review_materials(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("fixture:" + relative, encoding="utf-8")
            payload = build_private_zip(root)
            with zipfile.ZipFile(io.BytesIO(payload)) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(FILES))
                for relative in FILES:
                    self.assertEqual(archive.read(relative).decode("utf-8"), "fixture:" + relative)

    def test_archive_is_deterministic_for_identical_review_materials(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("same:" + relative, encoding="utf-8")
            self.assertEqual(build_private_zip(root), build_private_zip(root))

    def test_private_archive_path_is_revision_versioned(self):
        self.assertRegex(PRIVATE_PATH, r"^review-queues/morphynet-family-review-queue-2026-12-14-[a-zA-Z0-9_-]+\.zip$")

    def test_public_artifact_is_aggregate_only(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        marker = "      - name: Upload aggregate-only review summary"
        self.assertIn(marker, workflow)
        public_step = workflow.split(marker, 1)[1]
        self.assertNotIn("family-review-queue.csv", public_step)
        self.assertNotIn("unique-candidate-index.csv", public_step)
        self.assertNotIn("prioritized-candidates.csv", public_step)
        self.assertNotIn("family-review-decisions-template.csv", public_step)
        self.assertNotIn("oewn-sense-pos-private-review-queue.csv", public_step)
        self.assertNotIn("family-review-sense-pos-annotated.csv", public_step)
        self.assertNotIn("family-review-sense-pos-clean.csv", public_step)
        self.assertNotIn("family-review-sense-pos-hold.csv", public_step)
        self.assertIn("morphynet-family-review-summary.json", public_step)

    def test_raw_review_packet_is_published_to_private_huggingface(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("Publish raw review materials to private Hugging Face repository", workflow)
        self.assertIn("HF_TOKEN: ${{ secrets.HF_TOKEN }}", workflow)
        self.assertIn("publish_private_morphynet_review_queue.py", workflow)
        self.assertIn("private Hugging Face review packet", workflow)

    def test_sense_pos_review_queue_is_private_packet_material(self):
        self.assertIn("dataset-audit/oewn-sense-pos-private-review-queue.csv", FILES)
        self.assertIn("research/datasets/oewn_sense_pos_review_decision_schema.json", FILES)
        self.assertIn("dataset-audit/family-review-sense-pos-annotated.csv", FILES)
        self.assertIn("dataset-audit/family-review-sense-pos-clean.csv", FILES)
        self.assertIn("dataset-audit/family-review-sense-pos-hold.csv", FILES)

    def test_sense_pos_schema_documents_all_review_reasons(self):
        schema_path = Path("research/datasets/oewn_sense_pos_review_decision_schema.json")
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        reason_text = schema["required_fields"]["review_reason"]
        self.assertIn("candidate_sense_pos_mixed", reason_text)
        self.assertIn("candidate_sense_pos_conflict", reason_text)
        self.assertIn("unmapped_morphynet_candidate_pos", reason_text)

    def test_missing_review_material_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                build_private_zip(Path(tmp))

if __name__ == "__main__":
    unittest.main()
