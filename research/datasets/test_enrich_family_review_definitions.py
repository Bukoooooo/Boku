import csv
import json
import tempfile
import unittest
from pathlib import Path

from enrich_family_review_definitions import enrich_shortlist, load_oewn_definitions


class FamilyReviewDefinitionEnrichmentTests(unittest.TestCase):
    def test_definitions_attach_to_candidate_and_actual_family_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oewn = root / "oewn"
            oewn.mkdir()
            (oewn / "noun.act.json").write_text(
                json.dumps({
                    "synset1": {
                        "partOfSpeech": "n",
                        "definition": ["a deed or action"],
                        "members": ["act%1:04:00::"],
                    },
                    "synset2": {
                        "partOfSpeech": "n",
                        "definition": ["the quality of being acceptable"],
                        "members": ["acceptability%1:07:00::"],
                    },
                    "synset3": {
                        "partOfSpeech": "n",
                        "definition": ["the trait of being active"],
                        "members": ["activeness%1:07:00::"],
                    },
                    "synset5": {
                        "partOfSpeech": "n",
                        "definition": ["one act or deed"],
                        "members": ["act%1:04:01::"],
                    },
                    "synset6": {
                        "partOfSpeech": "n",
                        "definition": ["suitable for acceptance"],
                        "members": ["acceptability%1:07:01::"],
                    },
                    "synset7": {
                        "partOfSpeech": "n",
                        "definition": ["capable of being accepted"],
                        "members": ["acceptability%1:07:02::"],
                    },
                    "synset8": {
                        "partOfSpeech": "n",
                        "definition": ["the quality of being admitted"],
                        "members": ["acceptability%1:07:03::"],
                    },
                }),
                encoding="utf-8",
            )
            (oewn / "verb.act.json").write_text(
                json.dumps({
                    "synset4": {
                        "partOfSpeech": "v",
                        "definition": ["perform an action"],
                        "members": ["act%2:36:00::"],
                    }
                }),
                encoding="utf-8",
            )
            definitions = load_oewn_definitions(oewn)
            self.assertEqual(len(definitions["act"]), 3)

            shortlist = root / "shortlist.csv"
            with shortlist.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "family_base", "candidate_word", "candidate_pos_values", "oewn_pos_values",
                    "linguabase_familiarity_rank",
                ])
                writer.writeheader()
                writer.writerow({
                    "family_base": "act", "candidate_word": "acceptability",
                    "candidate_pos_values": "V", "oewn_pos_values": "n", "linguabase_familiarity_rank": "20",
                })
                writer.writerow({
                    "family_base": "act", "candidate_word": "activeness",
                    "candidate_pos_values": "N", "oewn_pos_values": "v", "linguabase_familiarity_rank": "10",
                })
            crosscheck = root / "crosscheck.csv"
            with crosscheck.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "candidate_word", "known_anchor", "anchor_status",
                    "anchor_family_bases", "oewn_derivation_pair_match",
                ])
                writer.writeheader()
                for candidate in ["acceptability", "activeness"]:
                  for anchor in ["act", "action", "actor", "activity"]:
                    writer.writerow({
                        "candidate_word": candidate, "known_anchor": anchor,
                        "anchor_status": "curated_family_anchor",
                        "anchor_family_bases": "act",
                        "oewn_derivation_pair_match": "same_direction",
                    })
            output, summary_path = root / "enriched.csv", root / "summary.json"
            summary = enrich_shortlist(shortlist, crosscheck, oewn, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["shortlist_rows_enriched"], 2)
            self.assertEqual(rows[0]["candidate_word"], "activeness")
            self.assertEqual(rows[0]["oewn_candidate_definition_selection_status"], "exact_preferred_pos_match")
            self.assertEqual(rows[0]["oewn_candidate_expected_pos_values"], "n")
            self.assertEqual(rows[0]["review_priority_order"], "1")
            self.assertEqual(rows[1]["candidate_word"], "acceptability")
            self.assertEqual(rows[1]["oewn_candidate_definition_selection_status"], "pos_fallback_no_exact_match")
            self.assertEqual(rows[1]["oewn_candidate_available_pos_values"], "n")
            self.assertEqual(rows[1]["oewn_candidate_expected_pos_values"], "v")
            fallback_context = json.loads(rows[1]["oewn_candidate_definitions"])
            self.assertEqual(fallback_context[0]["selection_status"], "pos_fallback_no_exact_match")
            self.assertEqual(fallback_context[0]["preferred_pos_values"], ["v"])
            self.assertEqual(fallback_context[0]["available_lemma_pos_values"], ["n"])
            self.assertEqual(summary["candidate_pos_fallback_rows"], 1)
            self.assertEqual(summary["candidate_no_definition_rows"], 0)
            fallback_counts = json.loads(rows[1]["oewn_candidate_definition_counts"])
            self.assertEqual(fallback_counts, {"available": 4, "selected": 3, "truncated": True})
            self.assertEqual(summary["candidate_rows_with_truncated_definition_context"], 1)
            self.assertEqual(summary["candidate_total_available_definitions"], 5)
            self.assertEqual(summary["candidate_total_selected_definitions"], 4)
            self.assertEqual(summary["anchor_rows_with_any_truncated_definition_context"], 2)
            self.assertEqual(summary["rows_with_truncated_matched_anchor_list"], 2)
            self.assertEqual(summary["matched_anchor_words_available_total"], 8)
            self.assertEqual(summary["matched_anchor_words_with_definition_context_total"], 6)
            self.assertEqual(
                json.loads(rows[0]["oewn_matched_anchor_context_counts"]),
                {"available": 4, "selected": 3, "truncated": True},
            )
            self.assertEqual(summary["family_base_rows_with_truncated_definition_context"], 2)
            self.assertIn("truncation totals", summary["definition_truncation_policy"])
            self.assertIn("explicitly labelled fallback", summary["candidate_pos_selection_policy"])
            self.assertEqual(rows[0]["oewn_matched_anchor_words"], "act;action;activity;actor")
            candidate_context = json.loads(rows[0]["oewn_candidate_definitions"])
            anchor_context = json.loads(rows[0]["oewn_matched_anchor_definitions"])
            self.assertIn("the trait of being active", rows[0]["oewn_candidate_definitions"])
            self.assertIn("a deed or action", rows[0]["oewn_matched_anchor_definitions"])
            self.assertEqual(candidate_context[0]["synset_id"], "synset3")
            self.assertEqual(candidate_context[0]["sense_key"], "activeness%1:07:00::")
            self.assertEqual(candidate_context[0]["lemma"], "activeness")
            self.assertEqual(anchor_context[0]["definitions"][0]["synset_id"], "synset1")
            self.assertEqual(anchor_context[0]["definition_counts"], {"available": 3, "selected": 2, "truncated": True})
            self.assertIn("synset-linked sense context", summary["warning"])
            self.assertIn("sense_locator_policy", summary)
            self.assertFalse(summary["automatic_import"])


if __name__ == "__main__":
    unittest.main()
