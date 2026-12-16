import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timezone

from research.datasets.validate_private_review_decisions import validate_decisions, strict_json_loads
from research.datasets.source_snapshot_identity import load_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID


SCHEMA = json.loads(Path("schemas/human-review-decision.schema.json").read_text(encoding="utf-8"))
LINGUABASE_SNAPSHOT = load_snapshot_digest_index()["linguabase"]
LINGUABASE_VERSION = build_dataset_version_index(json.loads(Path("data/research/dataset_source_manifest_2026-12-12.json").read_text()))["linguabase"]


def valid_record():
    return {
        "dataset_id": "linguabase",
        "dataset_version": LINGUABASE_VERSION,
        "source_file": "semantic/associations.parquet",
        "source_record_locator": "row:123",
        "source_record_hash": "a" * 64,
        "source_snapshot_sha256": LINGUABASE_SNAPSHOT,
        "transformation_id": TRANSFORMATION_ID,
        "status": "needs_more_evidence",
        "reason_code": "DUPLICATE_KEY",
        "reviewer_role": "linguistic_reviewer",
        "reviewer_ref": "reviewer:linguistic-01",
        "rationale": "Source inventory conflict prevents a reliable decision.",
        "evidence_ref": "private-review-notes:batch-01:item-01",
        "reviewed_at_utc": datetime.now(timezone.utc).isoformat(),
        "policy_version": "1.0"
    }


class PrivateReviewDecisionTests(unittest.TestCase):
    def test_strict_json_loader_rejects_nested_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"outer":{"status":"accepted","status":"rejected"}}')

    def test_valid_record_emits_aggregate_counts_only(self):
        record = valid_record()
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(summary["valid_unique_decisions"], 1)
        self.assertEqual(summary["status_counts"], {"needs_more_evidence": 1})
        serialized = repr(summary)
        self.assertNotIn(record["source_record_locator"], serialized)
        self.assertNotIn(record["source_record_hash"], serialized)
        self.assertNotIn(record["rationale"], serialized)
        self.assertFalse(summary["source_record_locators_exported"])
        self.assertFalse(summary["source_record_hashes_exported"])

    def test_missing_reviewer_reference_is_rejected(self):
        record = valid_record()
        record.pop("reviewer_ref")
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(any(e["category"] == "schema_validation" for e in errors))

    def test_extra_raw_payload_field_is_rejected(self):
        record = valid_record()
        record["word"] = "private lexical form"
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(any(e["category"] == "schema_validation" for e in errors))
        self.assertNotIn("private lexical form", repr(errors))

    def test_non_utc_timestamp_is_rejected(self):
        record = valid_record()
        record["reviewed_at_utc"] = "2026-12-13T10:00:00+03:00"
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(errors)

    def test_utc_z_timestamp_is_accepted(self):
        record = valid_record()
        record["reviewed_at_utc"] = "2026-12-13T04:00:00Z"
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(summary["valid_unique_decisions"], 1)

    def test_non_object_record_is_rejected_without_echoing_input(self):
        private_payload = "private lexical payload must not appear in diagnostics"
        summary, errors = validate_decisions([private_payload], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(errors, [{"line_number": 1, "category": "record_not_object"}])
        self.assertNotIn(private_payload, repr(summary))
        self.assertNotIn(private_payload, repr(errors))


    def test_missing_snapshot_descriptor_is_rejected(self):
        record = valid_record()
        record.pop("source_snapshot_sha256")
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(any(e["category"] == "schema_validation" for e in errors))

    def test_invalid_hash_is_rejected(self):
        record = valid_record()
        record["source_record_hash"] = "not-a-sha256"
        summary, errors = validate_decisions([record], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertTrue(errors)

    def test_duplicate_decision_identity_is_rejected(self):
        first = valid_record()
        second = copy.deepcopy(first)
        summary, errors = validate_decisions([first, second], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(summary["duplicate_decision_identities"], 1)
        self.assertEqual(sum(e["category"] == "duplicate_decision_identity" for e in errors), 2)



    def test_schema_invalid_duplicate_still_invalidates_first_valid_decision(self):
        first = valid_record()
        second = copy.deepcopy(first)
        second["unexpected_raw_field"] = "must not be echoed"
        summary, errors = validate_decisions([first, second], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(summary["duplicate_decision_identities"], 1)
        categories = {e["category"] for e in errors}
        self.assertIn("duplicate_decision_identity", categories)
        self.assertIn("schema_validation", categories)
        self.assertNotIn("must not be echoed", repr(errors))

    def test_same_source_row_allows_separate_linguistic_and_audience_reviews(self):
        linguistic = valid_record()
        audience = copy.deepcopy(linguistic)
        audience["reviewer_role"] = "audience_reviewer"
        audience["reviewer_ref"] = "reviewer:audience-01"
        summary, errors = validate_decisions([linguistic, audience], SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(summary["valid_unique_decisions"], 2)
        self.assertEqual(summary["status_counts"], {"needs_more_evidence": 2})

    def test_same_source_locator_with_changed_hash_is_duplicate_decision(self):
        first = valid_record()
        second = copy.deepcopy(first)
        second["source_record_hash"] = "b" * 64
        summary, errors = validate_decisions([first, second], SCHEMA)
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(summary["duplicate_decision_identities"], 1)
        self.assertEqual(sum(e["category"] == "duplicate_decision_identity" for e in errors), 2)

    def test_decision_must_match_exact_source_queue_row_and_hash(self):
        record = valid_record()
        source_row = (
            record["dataset_id"], record["dataset_version"], record["source_file"],
            record["source_record_locator"], record["source_record_hash"], record["source_snapshot_sha256"], record["transformation_id"],
        )
        summary, errors = validate_decisions([record], SCHEMA, {source_row})
        self.assertEqual(errors, [])
        self.assertEqual(summary["decisions_matching_source_queue"], 1)
        self.assertTrue(summary["source_queue_checked"])

        changed_hash = copy.deepcopy(record)
        changed_hash["source_record_hash"] = "b" * 64
        summary, errors = validate_decisions([changed_hash], SCHEMA, {source_row})
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(errors[0]["category"], "source_row_not_in_queue")

    def test_decision_for_unqueued_locator_is_rejected(self):
        record = valid_record()
        source_row = (
            record["dataset_id"], record["dataset_version"], record["source_file"],
            "row:another", record["source_record_hash"], record["source_snapshot_sha256"], record["transformation_id"],
        )
        summary, errors = validate_decisions([record], SCHEMA, {source_row})
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(errors[0]["category"], "source_row_not_in_queue")


    def test_decision_must_match_exact_source_snapshot(self):
        record = valid_record()
        source_row = (
            record["dataset_id"], record["dataset_version"], record["source_file"],
            record["source_record_locator"], record["source_record_hash"], "c" * 64, record["transformation_id"],
        )
        summary, errors = validate_decisions([record], SCHEMA, {source_row})
        self.assertEqual(summary["valid_unique_decisions"], 0)
        self.assertEqual(errors[0]["category"], "source_row_not_in_queue")

    def test_distinct_source_snapshots_have_distinct_decision_identities(self):
        first = valid_record()
        second = copy.deepcopy(first)
        second["source_snapshot_sha256"] = "c" * 64
        summary, errors = validate_decisions([first, second], SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(summary["valid_unique_decisions"], 2)

    def test_cli_rejects_malformed_schema_without_traceback(self):
        record = valid_record()
        invalid_schemas = [[], {"type": "not-a-json-schema-type"}]
        for invalid_schema in invalid_schemas:
            with self.subTest(schema=invalid_schema), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                decisions = root / "decisions.jsonl"
                schema_path = root / "schema.json"
                summary_path = root / "summary.json"
                decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
                schema_path.write_text(json.dumps(invalid_schema), encoding="utf-8")
                result = subprocess.run(
                    [
                        sys.executable,
                        "research/datasets/validate_private_review_decisions.py",
                        str(decisions),
                        "--schema",
                        str(schema_path),
                        "--summary",
                        str(summary_path),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 2)
                self.assertIn("invalid decision schema", result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(summary_path.exists())

    def test_cli_end_to_end_writes_aggregate_only_summary(self):
        record = valid_record()
        private_values = [
            record["source_record_locator"],
            record["source_record_hash"],
            record["rationale"],
            record["evidence_ref"],
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            summary_path = root / "summary.json"
            malformed_private_line = '{"private_payload":"DO_NOT_ECHO_THIS"'
            decisions.write_text(
                json.dumps(record) + "\n" + malformed_private_line + "\n",
                encoding="utf-8",
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(summary_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 1)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            self.assertEqual(summary["valid_unique_decisions"], 1)
            self.assertEqual(summary["invalid_json_lines"], 1)
            self.assertEqual(summary["status_counts"], {"needs_more_evidence": 1})
            self.assertFalse(summary["raw_decisions_exported"])
            for private_value in private_values + ["DO_NOT_ECHO_THIS"]:
                self.assertNotIn(private_value, result.stdout)
                self.assertNotIn(private_value, result.stderr)
                self.assertNotIn(private_value, summary_path.read_text(encoding="utf-8"))




    def test_cli_source_queue_rejects_unpinned_dataset_version(self):
        record = valid_record()
        queue_record = {
            "dataset_id": record["dataset_id"],
            "dataset_version": "other-version",
            "source_file": record["source_file"],
            "source_record_locator": record["source_record_locator"],
            "source_record_hash": record["source_record_hash"],
            "source_snapshot_sha256": record["source_snapshot_sha256"],
            "transformation_id": TRANSFORMATION_ID,
            "status": "needs_review",
            "reason_code": "DUPLICATE_KEY",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            queue = root / "queue.json"
            summary_path = root / "summary.json"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            queue.write_text(json.dumps([queue_record]), encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--source-queue", str(queue),
                    "--summary", str(summary_path),
                ],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("dataset_version does not match", result.stderr)
            self.assertFalse(summary_path.exists())

    def test_cli_source_queue_rejects_unpinned_snapshot_digest(self):
        record = valid_record()
        queue_record = {
            "dataset_id": record["dataset_id"],
            "dataset_version": record["dataset_version"],
            "source_file": record["source_file"],
            "source_record_locator": record["source_record_locator"],
            "source_record_hash": record["source_record_hash"],
            "source_snapshot_sha256": "c" * 64,
            "transformation_id": TRANSFORMATION_ID,
            "status": "needs_review",
            "reason_code": "DUPLICATE_KEY",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            queue = root / "queue.json"
            summary_path = root / "summary.json"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            queue.write_text(json.dumps([queue_record]), encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--source-queue", str(queue),
                    "--summary", str(summary_path),
                ],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("does not match the pinned source manifest", result.stderr)
            self.assertFalse(summary_path.exists())

    def test_cli_source_queue_mode_rejects_changed_hash(self):
        record = valid_record()
        queue_record = {
            "dataset_id": record["dataset_id"],
            "dataset_version": record["dataset_version"],
            "source_file": record["source_file"],
            "source_record_locator": record["source_record_locator"],
            "source_record_hash": "b" * 64,
            "source_snapshot_sha256": record["source_snapshot_sha256"],
            "transformation_id": TRANSFORMATION_ID,
            "status": "needs_review",
            "reason_code": "DUPLICATE_KEY",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            queue = root / "queue.json"
            summary_path = root / "summary.json"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            queue.write_text(json.dumps([queue_record]), encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--source-queue", str(queue),
                    "--summary", str(summary_path),
                ],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 1)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            self.assertEqual(summary["valid_unique_decisions"], 0)
            self.assertEqual(summary["error_categories"], {"source_row_not_in_queue": 1})
            self.assertTrue(summary["source_queue_checked"])

    def test_cli_rejects_duplicate_json_keys_without_echoing_values(self):
        record = valid_record()
        duplicate_key_line = '{"private_marker":"DO_NOT_ECHO_A","private_marker":"DO_NOT_ECHO_B"}'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            summary_path = root / "summary.json"
            decisions.write_text(json.dumps(record) + "\n" + duplicate_key_line + "\n", encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(summary_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 1)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            self.assertEqual(summary["valid_unique_decisions"], 1)
            self.assertEqual(summary["invalid_json_lines"], 1)
            self.assertEqual(summary["error_categories"], {"invalid_json": 1})
            for private_value in ("DO_NOT_ECHO_A", "DO_NOT_ECHO_B"):
                self.assertNotIn(private_value, result.stdout)
                self.assertNotIn(private_value, result.stderr)
                self.assertNotIn(private_value, summary_path.read_text(encoding="utf-8"))

    def test_cli_success_exit_code_and_aggregate_only_output(self):
        record = valid_record()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            summary_path = root / "summary.json"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(summary_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            self.assertEqual(summary["valid_unique_decisions"], 1)
            self.assertEqual(summary["invalid_json_lines"], 0)
            self.assertEqual(summary["error_categories"], {})
            for private_value in (
                record["source_record_locator"],
                record["source_record_hash"],
                record["rationale"],
                record["evidence_ref"],
            ):
                self.assertNotIn(private_value, result.stdout)
                self.assertNotIn(private_value, result.stderr)
                self.assertNotIn(private_value, summary_path.read_text(encoding="utf-8"))


    def test_cli_refuses_to_overwrite_private_input_or_schema(self):
        record = valid_record()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            original_decisions = decisions.read_text(encoding="utf-8")
            input_collision = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(decisions),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(input_collision.returncode, 2)
            self.assertEqual(decisions.read_text(encoding="utf-8"), original_decisions)

            schema_path = root / "schema.json"
            schema_path.write_text(json.dumps(SCHEMA), encoding="utf-8")
            original_schema = schema_path.read_text(encoding="utf-8")
            schema_collision = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--schema",
                    str(schema_path),
                    "--summary",
                    str(schema_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(schema_collision.returncode, 2)
            self.assertEqual(schema_path.read_text(encoding="utf-8"), original_schema)


    def test_cli_refuses_to_overwrite_source_queue(self):
        record = valid_record()
        queue_record = {
            "dataset_id": record["dataset_id"],
            "dataset_version": record["dataset_version"],
            "source_file": record["source_file"],
            "source_record_locator": record["source_record_locator"],
            "source_record_hash": record["source_record_hash"],
            "status": "needs_review",
            "reason_code": "DUPLICATE_KEY",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            queue = root / "queue.json"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            queue.write_text(json.dumps([queue_record]), encoding="utf-8")
            original = queue.read_bytes()
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions), "--source-queue", str(queue),
                    "--summary", str(queue),
                ],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(queue.read_bytes(), original)

    def test_cli_refuses_hard_link_output_collisions(self):
        record = valid_record()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            hard_link = root / "summary-hardlink.json"
            try:
                hard_link.hardlink_to(decisions)
            except (OSError, NotImplementedError):
                self.skipTest("Hard links are unavailable on this filesystem")
            original = decisions.read_bytes()
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(hard_link),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(decisions.read_bytes(), original)
            self.assertEqual(hard_link.read_bytes(), original)

            schema_path = root / "schema.json"
            schema_path.write_text(json.dumps(SCHEMA), encoding="utf-8")
            schema_hard_link = root / "schema-hardlink.json"
            try:
                schema_hard_link.hardlink_to(schema_path)
            except (OSError, NotImplementedError):
                self.skipTest("Hard links are unavailable on this filesystem")
            original_schema = schema_path.read_bytes()
            schema_result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--schema",
                    str(schema_path),
                    "--summary",
                    str(schema_hard_link),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(schema_result.returncode, 2)
            self.assertEqual(schema_path.read_bytes(), original_schema)
            self.assertEqual(schema_hard_link.read_bytes(), original_schema)

    def test_cli_refuses_to_overwrite_existing_summary(self):
        record = valid_record()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            summary_path = root / "summary.json"
            summary_path.write_text('{"keep":"original"}\n', encoding="utf-8")
            original = summary_path.read_bytes()
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(summary_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(summary_path.read_bytes(), original)

    def test_cli_refuses_symlink_summary_and_preserves_target(self):
        record = valid_record()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            decisions = root / "decisions.jsonl"
            decisions.write_text(json.dumps(record) + "\n", encoding="utf-8")
            target = root / "protected.json"
            target.write_text('{"keep":"original"}\n', encoding="utf-8")
            link = root / "summary-link.json"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are unavailable on this filesystem")
            original = target.read_bytes()
            result = subprocess.run(
                [
                    sys.executable,
                    "research/datasets/validate_private_review_decisions.py",
                    str(decisions),
                    "--summary",
                    str(link),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(target.read_bytes(), original)

    def test_all_supported_dispositions_are_counted(self):
        records = []
        for index, status in enumerate(["accepted", "rejected", "needs_more_evidence", "not_applicable"]):
            record = valid_record()
            record["source_record_locator"] = f"row:{index}"
            record["status"] = status
            records.append(record)
        summary, errors = validate_decisions(records, SCHEMA)
        self.assertEqual(errors, [])
        self.assertEqual(sum(summary["status_counts"].values()), 4)
        self.assertEqual(set(summary["status_counts"]), {"accepted", "rejected", "needs_more_evidence", "not_applicable"})


if __name__ == "__main__":
    unittest.main()
