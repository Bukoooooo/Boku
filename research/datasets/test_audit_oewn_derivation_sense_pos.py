import csv
import json
import tempfile
import unittest
from pathlib import Path

from audit_oewn_derivation_sense_pos import audit, parse_sense_key


class OEWNDerivationSensePosTests(unittest.TestCase):
    def test_parses_wordnet_sense_key_pos(self):
        self.assertEqual(parse_sense_key("react%2:30:00::"), ("react", "v"))
        self.assertEqual(parse_sense_key("active%3:00:00::"), ("active", "a"))
        self.assertEqual(parse_sense_key("quick%5:00:00:fast:00"), ("quick", "s"))
        self.assertIsNone(parse_sense_key("react"))

    def test_candidate_pos_uses_exact_candidate_side_sense_pos(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oewn = root / "oewn"
            oewn.mkdir()
            # "act" has a verb sense whose derivation points to the noun sense "action".
            (oewn / "entries-a.json").write_text(json.dumps({
                "act": {"v": {"sense": [{
                    "id": "act%2:41:00::",
                    "derivation": ["action%1:04:00::"]
                }, {
                    "id": "act%2:41:01::",
                    "derivation": ["action%2:41:00::"]
                }]}},
                "action": {"n": {"sense": [{"id": "action%1:04:00::"}]},
                           "v": {"sense": [{"id": "action%2:41:00::"}]}},
                "affix": {"n": {"sense": [{
                    "id": "affix%1:00:00::",
                    "derivation": [{"lemma": "unknown"}]
                }]}}
            }), encoding="utf-8")
            queue = root / "queue.csv"
            fields = ["source_word", "target_word", "candidate_word", "candidate_pos", "source_pos", "target_pos", "morpheme", "affix_type", "relation_direction"]
            with queue.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerow({"source_word": "act", "target_word": "action", "candidate_word": "action", "candidate_pos": "N", "source_pos": "V", "target_pos": "N", "morpheme": "ion", "affix_type": "suffix", "relation_direction": "source_to_target"})
                writer.writerow({"source_word": "act", "target_word": "action", "candidate_word": "act", "candidate_pos": "V", "source_pos": "V", "target_pos": "N", "morpheme": "ion", "affix_type": "suffix", "relation_direction": "source_to_target"})
                writer.writerow({"source_word": "act", "target_word": "action", "candidate_word": "action", "candidate_pos": "R", "source_pos": "V", "target_pos": "N", "morpheme": "ion", "affix_type": "suffix", "relation_direction": "source_to_target"})
                writer.writerow({"source_word": "affix", "target_word": "unknown", "candidate_word": "unknown", "candidate_pos": "X", "source_pos": "N", "target_pos": "N", "morpheme": "unknown", "affix_type": "prefix", "relation_direction": "source_to_target"})
            review_queue = root / "private-review.csv"
            result = audit(queue, oewn, review_queue)
            self.assertEqual(result["counts"]["morphynet_rows_with_oewn_derivation_edge"], 4)
            self.assertEqual(result["counts"]["candidate_pos_concordant_rows"], 2)
            self.assertEqual(result["counts"]["candidate_pos_conflict_rows"], 1)
            self.assertEqual(result["counts"]["matched_rows_with_target_sense_key_pos"], 3)
            self.assertEqual(result["counts"].get("matched_rows_without_candidate_sense_pos", 0), 0)
            self.assertEqual(result["private_human_review_queue_rows"], 3)
            self.assertEqual(result["counts"]["candidate_pos_mixed_sense_pos_rows"], 1)
            self.assertEqual(result["counts"]["candidate_pos_clean_concordant_rows"], 1)
            self.assertEqual(result["pos_comparison"], {"concordant_only": 1, "conflict": 1, "mixed": 1})
            self.assertEqual(result["private_human_review_queue_unique_candidates"], 2)
            self.assertEqual(result["private_human_review_queue_unique_relation_pairs"], 2)
            self.assertEqual(result["private_human_review_queue_candidate_pos_counts"], {"R": 1, "X": 1, "N": 1})
            self.assertEqual(result["private_human_review_queue_affix_type_counts"], {"prefix": 1, "suffix": 2})
            with review_queue.open(encoding="utf-8", newline="") as handle:
                review_rows = list(csv.DictReader(handle))
            self.assertEqual({row["review_reason"] for row in review_rows}, {
                "candidate_sense_pos_conflict", "unmapped_morphynet_candidate_pos",
                "candidate_sense_pos_mixed"
            })
            self.assertTrue(all(not row["review_decision"] for row in review_rows))
            self.assertFalse(result["automatic_import"])
            self.assertFalse(result["raw_lexical_forms_or_sense_identifiers_exported"])


if __name__ == "__main__":
    unittest.main()
