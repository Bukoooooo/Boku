"""Static safety and YAML syntax checks for the opt-in private review publisher."""
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW_PATH = ROOT / ".github/workflows/private-review-batch-publish.yml"


class PrivateReviewPublishWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow_text = WORKFLOW_PATH.read_text(encoding="utf-8")
        cls.workflow = yaml.load(cls.workflow_text, Loader=yaml.BaseLoader)

    def test_workflow_is_manual_only(self):
        self.assertEqual(set(self.workflow["on"]), {"workflow_dispatch"})

    def test_publication_requires_explicit_boolean_opt_in(self):
        option = self.workflow["on"]["workflow_dispatch"]["inputs"]["publish_private_batches"]
        self.assertEqual(option["type"], "boolean")
        self.assertEqual(option["required"], "true")
        self.assertEqual(option["default"], "false")
        steps = self.workflow["jobs"]["prepare-and-publish"]["steps"]
        publish = next(step for step in steps if step.get("name") == "Publish and verify private packet in Hugging Face")
        self.assertEqual(publish["if"], "${{ inputs.publish_private_batches }}")

    def test_private_upload_is_byte_verified(self):
        steps = self.workflow["jobs"]["prepare-and-publish"]["steps"]
        publish = next(step for step in steps if step.get("name") == "Publish and verify private packet in Hugging Face")
        self.assertIn("secrets.HF_TOKEN", publish["env"]["HF_TOKEN"])
        self.assertIn("api.create_branch", publish["run"])
        self.assertIn("api.upload_folder", publish["run"])
        self.assertIn("api.list_repo_files", publish["run"])
        self.assertIn("hf_hub_download", publish["run"])
        self.assertIn("sha256(local)", publish["run"])
        self.assertIn("sha256(remote_path)", publish["run"])

    def test_runner_local_sensitive_files_are_always_cleaned(self):
        steps = self.workflow["jobs"]["prepare-and-publish"]["steps"]
        cleanup = next(step for step in steps if step.get("name") == "Remove private review queue, batches and upload staging")
        self.assertEqual(cleanup["if"], "always()")
        for required in ("relation-audit", "private-review-preflight", "private-review-upload"):
            self.assertIn(required, cleanup["run"])
        self.assertIn('rm -rf "$HOME/.cache/huggingface"', cleanup["run"])

    def test_only_batches_and_non_payload_metadata_are_staged_for_upload(self):
        assemble = next(
            step for step in self.workflow["jobs"]["prepare-and-publish"]["steps"]
            if step.get("name") == "Assemble private packet and aggregate summary"
        )
        self.assertIn('shutil.copytree(batch_dir, upload / "batches")', assemble["run"])
        self.assertIn('"contains_raw_lexical_payloads": False', assemble["run"])
        self.assertIn('"contains_source_record_locators_and_hashes": True', assemble["run"])
        self.assertIn('"automatic_decisions_made": False', assemble["run"])
        self.assertIn("from research.datasets.source_snapshot_identity import TRANSFORMATION_ID", assemble["run"])
        self.assertIn('"transformation_id": TRANSFORMATION_ID', assemble["run"])
        self.assertNotIn("private-review-queue.jsonl", assemble["run"])


if __name__ == "__main__":
    unittest.main()
