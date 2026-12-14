import csv
import tempfile
import unittest
from pathlib import Path

from prioritize_source_only_pair_queues import build_priorities


class SourceOnlyPriorityQueueTests(unittest.TestCase):
    def write_csv(self, path, fields, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_deduplicates_pairs_and_prioritizes_anchor_and_morphology_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edb = root / "edb.csv"
            self.write_csv(edb, [
                "candidate_term", "candidate_term_shape", "known_anchor", "morphynet_pair_status",
                "anchor_status", "anchor_family_bases", "reltype",
                "term_id", "related_term_id", "source_license", "source_url", "source_citation",
                "relation_direction",
            ], [
                {"candidate_term": "active", "candidate_term_shape": "single_token", "known_anchor": "act", "morphynet_pair_status": "etymology_db_only_vs_morphynet", "anchor_status": "curated_family_anchor", "anchor_family_bases": "act", "reltype": "has_prefix_with_root", "term_id": "1", "related_term_id": "2", "source_license": "CC BY-SA 3.0", "source_url": "edb", "source_citation": "cite", "relation_direction": "term_to_related"},
                {"candidate_term": "active", "known_anchor": "act", "morphynet_pair_status": "etymology_db_only_vs_morphynet", "anchor_status": "curated_family_anchor", "anchor_family_bases": "act", "reltype": "has_prefix_with_root", "term_id": "3", "related_term_id": "4", "source_license": "CC BY-SA 3.0", "source_url": "edb", "source_citation": "cite", "relation_direction": "related_to_term"},
                {"candidate_term": "scientist", "candidate_term_shape": "single_token", "known_anchor": "science", "morphynet_pair_status": "etymology_db_only_vs_morphynet", "anchor_status": "vocabulary_only_anchor", "anchor_family_bases": "", "reltype": "has_suffix_with_root", "term_id": "5", "related_term_id": "6", "source_license": "CC BY-SA 3.0", "source_url": "edb", "source_citation": "cite", "relation_direction": "term_to_related"},
                {"candidate_term": "-preneur", "candidate_term_shape": "affix_or_bound_form", "known_anchor": "entrepreneur", "morphynet_pair_status": "etymology_db_only_vs_morphynet", "anchor_status": "curated_family_anchor", "anchor_family_bases": "entrepreneur", "reltype": "back-formation_from", "term_id": "7", "related_term_id": "8", "source_license": "CC BY-SA 3.0", "source_url": "edb", "source_citation": "cite", "relation_direction": "related_to_term"},
                {"candidate_term": "act of", "candidate_term_shape": "multiword", "known_anchor": "act", "morphynet_pair_status": "etymology_db_only_vs_morphynet", "anchor_status": "curated_family_anchor", "anchor_family_bases": "act", "reltype": "compound_of", "term_id": "9", "related_term_id": "10", "source_license": "CC BY-SA 3.0", "source_url": "edb", "source_citation": "cite", "relation_direction": "term_to_related"},
            ])

            morphynet = root / "morphynet.csv"
            self.write_csv(morphynet, [
                "candidate_word", "known_anchor", "etymology_db_pair_status",
                "anchor_status", "anchor_family_bases", "affix_type", "morpheme",
                "source_pos", "target_pos", "candidate_pos", "relation_direction",
                "morphology_review_flag", "morphology_review_note", "source_license",
                "source_url", "source_citation",
            ], [
                {"candidate_word": "active", "known_anchor": "act", "etymology_db_pair_status": "morphynet_only_vs_etymology_db", "anchor_status": "curated_family_anchor", "anchor_family_bases": "act", "affix_type": "suffix", "morpheme": "-ive", "source_pos": "N", "target_pos": "J", "candidate_pos": "J", "relation_direction": "source_to_target", "morphology_review_flag": "no_common_inflection_pattern_flag", "morphology_review_note": "note", "source_license": "CC BY-SA 3.0", "source_url": "morphynet", "source_citation": "cite"},
                {"candidate_word": "active", "known_anchor": "act", "etymology_db_pair_status": "morphynet_only_vs_etymology_db", "anchor_status": "curated_family_anchor", "anchor_family_bases": "act", "affix_type": "suffix", "morpheme": "-ive", "source_pos": "N", "target_pos": "J", "candidate_pos": "J", "relation_direction": "source_to_target", "morphology_review_flag": "possible_inflection", "morphology_review_note": "review", "source_license": "CC BY-SA 3.0", "source_url": "morphynet", "source_citation": "cite"},
                {"candidate_word": "scientific", "known_anchor": "science", "etymology_db_pair_status": "morphynet_only_vs_etymology_db", "anchor_status": "vocabulary_only_anchor", "anchor_family_bases": "", "affix_type": "suffix", "morpheme": "-ific", "source_pos": "N", "target_pos": "J", "candidate_pos": "J", "relation_direction": "source_to_target", "morphology_review_flag": "no_common_inflection_pattern_flag", "morphology_review_note": "note", "source_license": "CC BY-SA 3.0", "source_url": "morphynet", "source_citation": "cite"},
                {"candidate_word": "teacher", "known_anchor": "teach", "etymology_db_pair_status": "morphynet_only_vs_etymology_db", "anchor_status": "vocabulary_only_anchor", "anchor_family_bases": "", "affix_type": "suffix", "morpheme": "-er", "source_pos": "V", "target_pos": "N", "candidate_pos": "N", "relation_direction": "source_to_target", "morphology_review_flag": "possible_inflection_or_derivation", "morphology_review_note": "review", "source_license": "CC BY-SA 3.0", "source_url": "morphynet", "source_citation": "cite"},
            ])

            out = root / "out"
            summary = build_priorities(edb, morphynet, out)
            with (out / "etymology-db-only-pair-priority.csv").open(encoding="utf-8", newline="") as handle:
                edb_rows = list(csv.DictReader(handle))
            with (out / "morphynet-only-pair-priority.csv").open(encoding="utf-8", newline="") as handle:
                morphynet_rows = list(csv.DictReader(handle))

            self.assertEqual(summary["etymology_db_only"]["unique_source_only_candidate_anchor_pairs"], 4)
            self.assertEqual(summary["etymology_db_only"]["input_relation_rows_for_status"], 5)
            self.assertEqual(edb_rows[0]["priority_rank"], "1")
            self.assertEqual(edb_rows[0]["source_record_count"], "2")
            self.assertEqual(edb_rows[1]["priority_rank"], "2")
            bound = next(row for row in edb_rows if row["candidate_words"] == "-preneur")
            self.assertEqual(bound["priority_rank"], "3")
            self.assertEqual(bound["priority_band"], "curated_family_bound_form_review")
            multiword = next(row for row in edb_rows if row["candidate_words"] == "act of")
            self.assertEqual(multiword["priority_rank"], "5")
            self.assertEqual(summary["morphynet_only"]["unique_source_only_candidate_anchor_pairs"], 3)
            self.assertEqual(morphynet_rows[0]["priority_rank"], "2")
            self.assertEqual(morphynet_rows[0]["morphology_status"], "flagged_for_review")
            self.assertEqual(morphynet_rows[1]["priority_rank"], "3")
            self.assertEqual(morphynet_rows[2]["priority_rank"], "4")
            self.assertFalse(summary["automatic_import"])


    def test_hyphenated_compounds_are_demoted_to_manual_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edb = root / "edb.csv"
            self.write_csv(edb, [
                "candidate_term", "candidate_term_shape", "known_anchor", "morphynet_pair_status",
                "anchor_status", "anchor_family_bases", "reltype", "term_id", "related_term_id",
                "source_license", "source_url", "source_citation", "relation_direction",
            ], [{
                "candidate_term": "know-it-all",
                "candidate_term_shape": "hyphenated_compound",
                "known_anchor": "know",
                "morphynet_pair_status": "etymology_db_only_vs_morphynet",
                "anchor_status": "curated_family_anchor",
                "anchor_family_bases": "know",
                "reltype": "has_prefix_with_root",
                "term_id": "1", "related_term_id": "2",
                "source_license": "CC BY-SA 3.0", "source_url": "edb",
                "source_citation": "cite", "relation_direction": "related_to_term",
            }])
            morphynet = root / "morphynet.csv"
            self.write_csv(morphynet, [
                "candidate_word", "known_anchor", "etymology_db_pair_status",
                "anchor_status", "anchor_family_bases", "affix_type", "morpheme",
                "source_pos", "target_pos", "candidate_pos", "relation_direction",
                "morphology_review_flag", "morphology_review_note", "source_license",
                "source_url", "source_citation",
            ], [])
            output_dir = root / "out"
            build_priorities(edb, morphynet, output_dir)
            with (output_dir / "etymology-db-only-pair-priority.csv").open(
                encoding="utf-8", newline=""
            ) as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["priority_rank"], "5")
            self.assertEqual(rows[0]["priority_band"], "manual_hyphenated_compound_review")

    def test_hyphenated_morphynet_candidate_is_demoted_to_manual_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edb = root / "edb.csv"
            self.write_csv(edb, [
                "candidate_term", "candidate_term_shape", "known_anchor", "morphynet_pair_status",
                "anchor_status", "anchor_family_bases", "reltype", "term_id", "related_term_id",
                "source_license", "source_url", "source_citation", "relation_direction",
            ], [])
            morphynet = root / "morphynet.csv"
            self.write_csv(morphynet, [
                "candidate_word", "known_anchor", "etymology_db_pair_status",
                "anchor_status", "anchor_family_bases", "affix_type", "morpheme",
                "source_pos", "target_pos", "candidate_pos", "relation_direction",
                "morphology_review_flag", "morphology_review_note", "review_status",
                "source_license", "source_url", "source_citation",
            ], [{
                "candidate_word": "know-it-all", "known_anchor": "know",
                "etymology_db_pair_status": "morphynet_only_vs_etymology_db",
                "anchor_status": "curated_family_anchor", "anchor_family_bases": "know",
                "affix_type": "suffix", "morpheme": "it-all",
                "source_pos": "V", "target_pos": "N", "candidate_pos": "N",
                "relation_direction": "source_to_target",
                "morphology_review_flag": "no_common_inflection_pattern_flag",
                "morphology_review_note": "no common inflection pattern detected",
                "review_status": "manual_review_hyphenated_compound",
                "source_license": "CC BY-SA 3.0", "source_url": "morphynet",
                "source_citation": "cite",
            }])
            output_dir = root / "out"
            build_priorities(edb, morphynet, output_dir)
            with (output_dir / "morphynet-only-pair-priority.csv").open(
                encoding="utf-8", newline=""
            ) as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["priority_rank"], "5")
            self.assertEqual(rows[0]["priority_band"], "manual_hyphenated_compound_review")

if __name__ == "__main__":
    unittest.main()
