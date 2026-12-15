"""Static safety tests for the manual-only private human-decision intake workflow."""
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW_PATH = ROOT / ".github/workflows/private-review-decision-intake.yml"


class PrivateReviewDecisionIntakeWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = WORKFLOW_PATH.read_text(encoding="utf-8")
        cls.workflow = yaml.load(cls.text, Loader=yaml.BaseLoader)

    def test_workflow_is_manual_only_and_read_only(self):
        self.assertEqual(set(self.workflow["on"]), {"workflow_dispatch"})
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        self.assertNotIn("push:", self.text)
        self.assertNotIn("api.upload_folder", self.text)
        self.assertNotIn("api.create_branch", self.text)

    def test_inputs_are_required_and_scoped_to_private_review_paths(self):
        inputs = self.workflow["on"]["workflow_dispatch"]["inputs"]
        self.assertEqual(set(inputs), {
            "decision_branch", "decision_file", "source_queue_branch", "source_queue_file"
        })
        self.assertTrue(all(item["required"] == "true" for item in inputs.values()))
        self.assertIn('^research/[a-z0-9][a-z0-9-]{0,80}$', self.text)
        self.assertIn('^review-decisions/[A-Za-z0-9._/-]+[.]jsonl
        self.assertIn('".." in parts', self.text)

    def test_downloads_are_pinned_to_resolved_private_revisions(self):
        self.assertIn('api.dataset_info(repo_id, revision=branch).sha', self.text)
        self.assertIn('revision=revision', self.text)
        self.assertIn('hf_hub_download(', self.text)
        self.assertIn('repo_id = "Gwizdo/Boku-Datasets"', self.text)
        self.assertIn('HF_HUB_DISABLE_PROGRESS_BARS: "1"', self.text)
        self.assertIn('Unable to resolve or download a pinned private review input.', self.text)
        self.assertNotIn('print(os.environ', self.text)

    def test_only_aggregate_summary_is_uploaded(self):
        steps = self.workflow["jobs"]["validate-private-decisions"]["steps"]
        upload = next(step for step in steps if step.get("name") == "Upload aggregate-only validation summary")
        self.assertEqual(upload["with"]["path"], "${{ runner.temp }}/private-decision-intake/aggregate-summary.json")
        self.assertEqual(upload["with"]["retention-days"], "7")
        self.assertNotIn("decisions.jsonl", upload["with"]["path"])
        self.assertNotIn("source-queue.json", upload["with"]["path"])
        self.assertIn("validate_private_review_decisions.py", self.text)
        self.assertIn("--source-queue", self.text)
        self.assertIn("raw_decisions_exported", ROOT.joinpath("research/datasets/validate_private_review_decisions.py").read_text())

    def test_private_inputs_are_removed_even_after_failure(self):
        steps = self.workflow["jobs"]["validate-private-decisions"]["steps"]
        cleanup = next(step for step in steps if step.get("name") == "Remove private decision ledger and source queue")
        self.assertEqual(cleanup["if"], "always()")
        self.assertIn("private-decision-intake", cleanup["run"])
        self.assertIn(".cache/huggingface", cleanup["run"])

    def test_artifact_and_workflow_logs_do_not_stage_private_inputs(self):
        self.assertNotIn("upload_folder", self.text)
        self.assertNotIn("upload-artifact", self.text.split("name: Upload aggregate-only validation summary", 1)[1].split("name: Remove private decision ledger", 1)[0].replace("actions/upload-artifact@v4", ""))
        self.assertIn("if-no-files-found: ignore", self.text)


if __name__ == "__main__":
    unittest.main()
, self.text)
        self.assertIn('^review-queues/[A-Za-z0-9._/-]+[.](?:json|jsonl)
        self.assertIn('".." in parts', self.text)

    def test_downloads_are_pinned_to_resolved_private_revisions(self):
        self.assertIn('api.dataset_info(repo_id, revision=branch).sha', self.text)
        self.assertIn('revision=revision', self.text)
        self.assertIn('hf_hub_download(', self.text)
        self.assertIn('repo_id = "Gwizdo/Boku-Datasets"', self.text)

    def test_only_aggregate_summary_is_uploaded(self):
        steps = self.workflow["jobs"]["validate-private-decisions"]["steps"]
        upload = next(step for step in steps if step.get("name") == "Upload aggregate-only validation summary")
        self.assertEqual(upload["with"]["path"], "${{ runner.temp }}/private-decision-intake/aggregate-summary.json")
        self.assertEqual(upload["with"]["retention-days"], "7")
        self.assertNotIn("decisions.jsonl", upload["with"]["path"])
        self.assertNotIn("source-queue.json", upload["with"]["path"])
        self.assertIn("validate_private_review_decisions.py", self.text)
        self.assertIn("--source-queue", self.text)
        self.assertIn("raw_decisions_exported", ROOT.joinpath("research/datasets/validate_private_review_decisions.py").read_text())

    def test_private_inputs_are_removed_even_after_failure(self):
        steps = self.workflow["jobs"]["validate-private-decisions"]["steps"]
        cleanup = next(step for step in steps if step.get("name") == "Remove private decision ledger and source queue")
        self.assertEqual(cleanup["if"], "always()")
        self.assertIn("private-decision-intake", cleanup["run"])
        self.assertIn(".cache/huggingface", cleanup["run"])

    def test_artifact_and_workflow_logs_do_not_stage_private_inputs(self):
        self.assertNotIn("upload_folder", self.text)
        self.assertNotIn("upload-artifact", self.text.split("name: Upload aggregate-only validation summary", 1)[1].split("name: Remove private decision ledger", 1)[0].replace("actions/upload-artifact@v4", ""))
        self.assertIn("if-no-files-found: ignore", self.text)


if __name__ == "__main__":
    unittest.main()
, self.text)
        self.assertIn('".." in parts', self.text)

    def test_downloads_are_pinned_to_resolved_private_revisions(self):
        self.assertIn('api.dataset_info(repo_id, revision=branch).sha', self.text)
        self.assertIn('revision=revision', self.text)
        self.assertIn('hf_hub_download(', self.text)
        self.assertIn('repo_id = "Gwizdo/Boku-Datasets"', self.text)

    def test_only_aggregate_summary_is_uploaded(self):
        steps = self.workflow["jobs"]["validate-private-decisions"]["steps"]
        upload = next(step for step in steps if step.get("name") == "Upload aggregate-only validation summary")
        self.assertEqual(upload["with"]["path"], "${{ runner.temp }}/private-decision-intake/aggregate-summary.json")
        self.assertEqual(upload["with"]["retention-days"], "7")
        self.assertNotIn("decisions.jsonl", upload["with"]["path"])
        self.assertNotIn("source-queue.json", upload["with"]["path"])
        self.assertIn("validate_private_review_decisions.py", self.text)
        self.assertIn("--source-queue", self.text)
        self.assertIn("raw_decisions_exported", ROOT.joinpath("research/datasets/validate_private_review_decisions.py").read_text())

    def test_private_inputs_are_removed_even_after_failure(self):
        steps = self.workflow["jobs"]["validate-private-decisions"]["steps"]
        cleanup = next(step for step in steps if step.get("name") == "Remove private decision ledger and source queue")
        self.assertEqual(cleanup["if"], "always()")
        self.assertIn("private-decision-intake", cleanup["run"])
        self.assertIn(".cache/huggingface", cleanup["run"])

    def test_artifact_and_workflow_logs_do_not_stage_private_inputs(self):
        self.assertNotIn("upload_folder", self.text)
        self.assertNotIn("upload-artifact", self.text.split("name: Upload aggregate-only validation summary", 1)[1].split("name: Remove private decision ledger", 1)[0].replace("actions/upload-artifact@v4", ""))
        self.assertIn("if-no-files-found: ignore", self.text)


if __name__ == "__main__":
    unittest.main()
