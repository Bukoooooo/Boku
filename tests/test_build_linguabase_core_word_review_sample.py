import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.build_linguabase_core_word_review_sample import build


class LinguabaseCoreWordReviewSampleTests(unittest.TestCase):
    fields = [
        "word", "in_core", "core_rank", "familiarity_rank",
        "in_boku_vocabulary", "is_mwe", "review_priority",
        "source_row_id", "source_revision", "morphynet_pos", "wordnet_pos",
        "scowl_attested", "scores_labels_match_status",
        "content_rating_values", "sensitivity_values",
        "content_rating_review_bucket", "content_safety_review_status",
    ]

    def test_selects_lowest_core_ranks_and_preserves_safety_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, output = root / "input.tsv.gz", root / "output.tsv.gz"
            summary, report = root / "summary.json", root / "report.md"
            rows = [
                dict(word="later", in_core="true", core_rank="30", familiarity_rank="30",
                     in_boku_vocabulary="false", is_mwe="false", review_priority="P1",
                     source_row_id="row-30", source_revision="rev", morphynet_pos="noun",
                     wordnet_pos="noun", scowl_attested="true", scores_labels_match_status="exact_word_match",
                     content_rating_values="G", sensitivity_values="low",
                     content_rating_review_bucket="G", content_safety_review_status="pending_human_review"),
                dict(word="the", in_core="true", core_rank="1", familiarity_rank="1",
                     in_boku_vocabulary="false", is_mwe="false", review_priority="P2",
                     source_row_id="row-1", source_revision="rev", morphynet_pos="",
                     wordnet_pos="", scowl_attested="true", scores_labels_match_status="exact_word_match",
                     content_rating_values="G", sensitivity_values="low",
                     content_rating_review_bucket="G", content_safety_review_status="pending_human_review"),
                dict(word="don't", in_core="true", core_rank="2", familiarity_rank="2",
                     in_boku_vocabulary="false", is_mwe="false", review_priority="P2",
                     source_row_id="row-2", source_revision="rev", morphynet_pos="verb",
                     wordnet_pos="", scowl_attested="true", scores_labels_match_status="exact_word_match",
                     content_rating_values="PG", sensitivity_values="medium",
                     content_rating_review_bucket="PG", content_safety_review_status="pending_human_review"),
                dict(word="already", in_core="true", core_rank="3", familiarity_rank="3",
                     in_boku_vocabulary="true", is_mwe="false", review_priority="P1",
                     source_row_id="row-boku", source_revision="rev", morphynet_pos="adv",
                     wordnet_pos="adv", scowl_attested="true", scores_labels_match_status="exact_word_match",
                     content_rating_values="G", sensitivity_values="low",
                     content_rating_review_bucket="G", content_safety_review_status="pending_human_review"),
                dict(word="in spite of", in_core="true", core_rank="4", familiarity_rank="4",
                     in_boku_vocabulary="false", is_mwe="true", review_priority="P2",
                     source_row_id="row-mwe", source_revision="rev", morphynet_pos="",
                     wordnet_pos="", scowl_attested="false", scores_labels_match_status="no_exact_word_match",
                     content_rating_values="", sensitivity_values="",
                     content_rating_review_bucket="missing_scores_labels", content_safety_review_status="pending_human_review"),
                dict(word="noncore", in_core="false", core_rank="5", familiarity_rank="5",
                     in_boku_vocabulary="false", is_mwe="false", review_priority="P3",
                     source_row_id="row-noncore", source_revision="rev", morphynet_pos="noun",
                     wordnet_pos="noun", scowl_attested="true", scores_labels_match_status="exact_word_match",
                     content_rating_values="G", sensitivity_values="low",
                     content_rating_review_bucket="G", content_safety_review_status="pending_human_review"),
            ]
            with gzip.open(source, "wt", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=self.fields, delimiter="\t")
                writer.writeheader()
                writer.writerows(rows)

            build(SimpleNamespace(input=source, output=output, summary=summary,
                                  report=report, limit=2))
            with gzip.open(output, "rt", encoding="utf-8", newline="") as stream:
                selected = list(csv.DictReader(stream, delimiter="\t"))

            self.assertEqual([r["word"] for r in selected], ["the", "don't"])
            self.assertEqual(selected[0]["source_row_id"], "row-1")
            self.assertEqual(selected[0]["core_review_status"], "pending_human_review")
            self.assertEqual(selected[0]["core_review_approved"], "false")
            self.assertIn("possible_contraction_review", selected[1]["surface_review_flags"])
            self.assertEqual(selected[1]["content_rating_values"], "PG")
            self.assertEqual(selected[1]["content_safety_review_status"], "pending_human_review")

            data = json.loads(summary.read_text(encoding="utf-8"))
            self.assertEqual(data["stats"]["selected_candidates"], 2)
            self.assertEqual(data["stats"]["existing_boku_rows_excluded"], 1)
            self.assertEqual(data["stats"]["multiword_rows_excluded"], 1)
            self.assertEqual(data["stats"]["non_core_rows_excluded"], 1)
            self.assertTrue(data["policy"]["no_vocabulary_entries_approved"])

    def test_content_safety_triage_keeps_all_ratings_pending(self):
        from scripts.build_linguabase_core_word_review_sample import content_safety_triage
        self.assertEqual(content_safety_triage("G"), "source_G_rating_pending_human_review")
        self.assertEqual(content_safety_triage("PG"), "source_PG_rating_pending_human_review")
        self.assertEqual(content_safety_triage("X"), "elevated_source_rating_hold_pending_human_review")
        self.assertEqual(content_safety_triage("R"), "elevated_source_rating_hold_pending_human_review")
        self.assertEqual(content_safety_triage("missing_scores_labels"), "missing_source_labels_hold_pending_human_review")
        self.assertEqual(content_safety_triage("rating_missing"), "missing_rating_hold_pending_human_review")
        self.assertEqual(content_safety_triage("conflicting_duplicate_ratings"), "conflicting_ratings_hold_pending_human_review")

    def test_surface_flags_are_review_hints_not_decisions(self):
        from scripts.build_linguabase_core_word_review_sample import surface_flags
        flags = surface_flags("They're")
        self.assertIn("capitalization_or_proper_name_review", flags)
        self.assertIn("apostrophe_or_contraction_review", flags)
        self.assertIn("possible_contraction_review", flags)


if __name__ == "__main__":
    unittest.main()
