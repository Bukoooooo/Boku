import csv
import tempfile
import unittest
from pathlib import Path

from rank_morphynet_candidates import build_family_group_index_from_relations, compare_candidate_pos_to_oewn, crosscheck_morphynet_relations, inspect_oewn_schema, load_oewn_derivation_pairs, load_oewn_pos_map, load_oewn_words, rank_candidates


class CandidateRankingTests(unittest.TestCase):
    def test_adjective_pos_accepts_either_oewn_adjective_label(self):
        self.assertEqual(compare_candidate_pos_to_oewn({"J"}, {"a"}), "match")
        self.assertEqual(compare_candidate_pos_to_oewn({"J"}, {"s"}), "match")
        self.assertEqual(compare_candidate_pos_to_oewn({"J", "N"}, {"a", "n"}), "match")
        self.assertEqual(compare_candidate_pos_to_oewn({"J", "N"}, {"a"}), "partial_match")
        self.assertEqual(compare_candidate_pos_to_oewn({"J"}, {"n"}), "mismatch")

    def test_oewn_schema_inspection_reports_field_names_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "entries-a.json").write_text(
                '{"apple":{"n":{"sense":[{"id":"sense1"}]}},"run":{"v":{"sense":[{"id":"sense2"}]}}}',
                encoding="utf-8",
            )
            summary = inspect_oewn_schema(root)
            self.assertEqual(summary["files_inspected"], 1)
            self.assertEqual(summary["possible_pos_field_names"], {})
            self.assertFalse(summary["raw_lexical_values_emitted"])

    def test_family_group_index_keeps_relation_evidence_scoped_to_each_group(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            queue = root / "queue.csv"
            fields = [
                "source_word", "target_word", "candidate_word", "candidate_pos",
                "anchor_family_bases", "review_status", "source_pos", "target_pos",
                "affix_type", "morpheme", "relation_direction", "anchor_status",
                "known_anchor", "morphology_review_flag", "morphology_review_note",
            ]
            with queue.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerow({
                    "source_word": "act", "target_word": "react", "candidate_word": "react",
                    "candidate_pos": "N", "anchor_family_bases": "act",
                    "review_status": "new_vocabulary_candidate_review",
                    "source_pos": "V", "target_pos": "N", "affix_type": "prefix",
                    "morpheme": "re", "relation_direction": "source_to_target",
                    "anchor_status": "curated_family_anchor", "known_anchor": "act",
                    "morphology_review_flag": "no_common_inflection_pattern_flag",
                    "morphology_review_note": "No common pattern detected",
                })
                writer.writerow({
                    "source_word": "science", "target_word": "react", "candidate_word": "react",
                    "candidate_pos": "V", "anchor_family_bases": "science",
                    "review_status": "new_vocabulary_candidate_review",
                    "source_pos": "V", "target_pos": "V", "affix_type": "prefix",
                    "morpheme": "re", "relation_direction": "source_to_target",
                    "anchor_status": "curated_family_anchor", "known_anchor": "science",
                    "morphology_review_flag": "possible_inflection",
                    "morphology_review_note": "Potential grammatical form",
                })
            output = root / "group-index.csv"
            summary = build_family_group_index_from_relations(
                queue, {"react": {"n"}}, {("act", "react")}, output
            )
            with output.open(encoding="utf-8", newline="") as handle:
                rows = {r["family_base"]: r for r in csv.DictReader(handle)}
            self.assertEqual(summary["candidate_family_memberships"], 2)
            self.assertEqual(summary["strict_shortlist_eligible"], 1)
            self.assertEqual(rows["act"]["candidate_pos_values"], "N")
            self.assertEqual(rows["act"]["oewn_pos_status"], "match")
            self.assertEqual(rows["act"]["oewn_derivation_curated_family_match"], "yes")
            self.assertEqual(rows["science"]["candidate_pos_values"], "V")
            self.assertEqual(rows["science"]["oewn_pos_status"], "mismatch")
            self.assertEqual(rows["science"]["oewn_derivation_curated_family_match"], "no")
            self.assertIn('"morpheme": "re"', rows["act"]["morphynet_relation_evidence"])


    def test_matched_edge_pos_is_recorded_separately_from_group_pos(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            queue = root / "queue.csv"
            fields = [
                "source_word", "target_word", "candidate_word", "candidate_pos",
                "anchor_family_bases", "review_status", "source_pos", "target_pos",
                "affix_type", "morpheme", "relation_direction", "anchor_status",
                "known_anchor", "morphology_review_flag", "morphology_review_note",
            ]
            with queue.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerow({
                    "source_word": "act", "target_word": "react", "candidate_word": "react",
                    "candidate_pos": "N", "anchor_family_bases": "act",
                    "review_status": "new_vocabulary_candidate_review",
                    "source_pos": "V", "target_pos": "N", "affix_type": "prefix",
                    "morpheme": "re", "relation_direction": "source_to_target",
                    "anchor_status": "curated_family_anchor", "known_anchor": "act",
                    "morphology_review_flag": "no_common_inflection_pattern_flag",
                    "morphology_review_note": "No common pattern detected",
                })
                writer.writerow({
                    "source_word": "science", "target_word": "react", "candidate_word": "react",
                    "candidate_pos": "J", "anchor_family_bases": "act",
                    "review_status": "new_vocabulary_candidate_review",
                    "source_pos": "N", "target_pos": "J", "affix_type": "suffix",
                    "morpheme": "ive", "relation_direction": "source_to_target",
                    "anchor_status": "curated_family_anchor", "known_anchor": "science",
                    "morphology_review_flag": "no_common_inflection_pattern_flag",
                    "morphology_review_note": "No common pattern detected",
                })
            output = root / "group-index.csv"
            summary = build_family_group_index_from_relations(
                queue, {"react": {"n"}}, {("act", "react")}, output
            )
            with output.open(encoding="utf-8", newline="") as handle:
                row = next(csv.DictReader(handle))
            self.assertEqual(row["candidate_pos_values"], "J;N")
            self.assertEqual(row["oewn_pos_status"], "partial_match")
            self.assertEqual(row["oewn_derivation_matched_pos_values"], "N")
            self.assertEqual(row["oewn_derivation_matched_pos_status"], "match")
            self.assertEqual(summary["strict_shortlist_eligible"], 0)

    def test_family_group_index_accepts_single_adjective_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            queue = root / "queue.csv"
            fields = [
                "source_word", "target_word", "candidate_word", "candidate_pos",
                "anchor_family_bases", "review_status", "source_pos", "target_pos",
                "affix_type", "morpheme", "relation_direction", "anchor_status",
                "known_anchor", "morphology_review_flag", "morphology_review_note",
            ]
            with queue.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerow({
                    "source_word": "act", "target_word": "active", "candidate_word": "active",
                    "candidate_pos": "J", "anchor_family_bases": "act",
                    "review_status": "new_vocabulary_candidate_review",
                    "source_pos": "N", "target_pos": "J", "affix_type": "suffix",
                    "morpheme": "ive", "relation_direction": "source_to_target",
                    "anchor_status": "curated_family_anchor", "known_anchor": "act",
                    "morphology_review_flag": "no_common_inflection_pattern_flag",
                    "morphology_review_note": "No common pattern detected",
                })
            output = root / "group-index.csv"
            build_family_group_index_from_relations(
                queue, {"active": {"a"}}, {("act", "active")}, output
            )
            with output.open(encoding="utf-8", newline="") as handle:
                row = next(csv.DictReader(handle))
            self.assertEqual(row["oewn_pos_status"], "match")

    def test_oewn_derivation_crosscheck_marks_same_and_reverse_edges(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            queue = root / "queue.csv"
            queue.write_text(
                "source_word,target_word,candidate_word\n"
                "teacher,teach,teacher\n"
                "teach,teacher,teacher\n"
                "teach,teaching,teaching\n",
                encoding="utf-8",
            )
            output = root / "crosscheck.csv"
            summary = crosscheck_morphynet_relations(
                queue, {("teacher", "teach")}, output
            )
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["oewn_derivation_pair_match"], "same_direction")
            self.assertEqual(rows[1]["oewn_derivation_pair_match"], "reverse_direction")
            self.assertEqual(rows[2]["oewn_derivation_pair_match"], "no_oewn_derivation_match")
            self.assertEqual(summary["matched_relation_rows"], 2)

    def test_oewn_derivation_pairs_are_extracted_from_sense_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "entries-t.json").write_text(
                '{"teacher":{"n":{"sense":[{"id":"teacher%1:18:00::","derivation":["teach%2:32:00::"]}]}}}',
                encoding="utf-8",
            )
            pairs, counts = load_oewn_derivation_pairs(root)
            self.assertIn(("teacher", "teach"), pairs)
            self.assertEqual(counts["unique_directed_pairs"], 1)

    def test_oewn_pos_map_reads_pos_buckets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "entries-a.json").write_text(
                '{"apple":{"n":{"sense":[{"id":"s1"}]},"a":{"sense":[{"id":"s2"}]}}}',
                encoding="utf-8",
            )
            mapping = load_oewn_pos_map(root)
            self.assertEqual(mapping, {"apple": {"n", "a"}})
            self.assertEqual(load_oewn_words(root), {"apple"})

    def test_oewn_pos_partial_match_is_not_reported_as_full_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "index.csv"
            source.write_text(
                "candidate_word,review_status,relation_count,source_pos_values,target_pos_values,candidate_pos_values,anchor_statuses\n"
                "adaptable,new_vocabulary_candidate_review,1,J,N,N;J,vocabulary_only_anchor\n",
                encoding="utf-8",
            )
            output = root / "ranked.csv"
            summary = rank_candidates(
                source, {}, {"adaptable": {"n"}},
                {}, output,
            )
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["oewn_pos_status"], "partial_match")
            self.assertEqual(summary["oewn_pos_status_counts"]["partial_match"], 1)

    def test_family_anchor_evidence_precedes_broad_discovery_signals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "index.csv"
            source.write_text(
                "candidate_word,review_status,relation_count,source_pos_values,target_pos_values,candidate_pos_values,anchor_statuses\n"
                "teacher,new_vocabulary_candidate_review,2,V,N,N,vocabulary_only_anchor\n"
                "teach,already_in_vocabulary_family_review,1,V,V,V,vocabulary_only_anchor\n"
                "multi word,manual_review_multiword,1,N,N,N,vocabulary_only_anchor\n"
                "zoology,new_vocabulary_candidate_review,4,N,N,N,vocabulary_only_anchor\n"
                "artistry,new_vocabulary_candidate_review,1,N,N,N,vocabulary_only_anchor\n"
                "friendly,new_vocabulary_candidate_review,1,J,R,R,vocabulary_only_anchor\n"
                "careful,new_vocabulary_candidate_review,1,N,J,J,curated_family_anchor\n",
                encoding="utf-8",
            )
            output = root / "ranked.csv"
            metadata = {
                "teacher": {"familiarity_score": 0.9, "familiarity_rank": 10, "is_mwe": False, "n_words": 1},
                "friendly": {"familiarity_score": 0.7, "familiarity_rank": 20, "is_mwe": False, "n_words": 1},
            }
            summary = rank_candidates(source, metadata, {"teacher": {"n"}, "friendly": {"a"}, "artistry": {"n"}}, {"teacher": {"anchor_types": {"curated_family_anchor"}, "family_bases": {"teach"}, "relation_count": 1}, "artistry": {"anchor_types": {"vocabulary_only_anchor"}, "family_bases": set(), "relation_count": 1}}, output)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["candidate_word"], "careful")
            self.assertEqual(rows[0]["priority_band"], "new_word_curated_family_extension")
            self.assertEqual(rows[1]["candidate_word"], "teach")
            self.assertEqual(rows[1]["priority_band"], "existing_word_vocabulary_relation_review")
            self.assertEqual(rows[2]["candidate_word"], "teacher")
            self.assertEqual(rows[3]["candidate_word"], "friendly")
            self.assertEqual(rows[4]["candidate_word"], "artistry")
            self.assertEqual(rows[4]["priority_band"], "oewn_attested_outside_core")
            self.assertEqual(rows[5]["candidate_word"], "zoology")
            self.assertEqual(rows[-1]["candidate_word"], "multi word")
            self.assertEqual(summary["unique_candidates_ranked"], 7)
            self.assertEqual(summary["linguabase_core_matches"], 2)
            self.assertEqual(summary["oewn_headword_matches"], 3)
            self.assertEqual(summary["oewn_derivation_candidate_matches"], 2)
            self.assertEqual(summary["oewn_derivation_curated_family_candidate_matches"], 1)
            self.assertEqual(rows[2]["oewn_derivation_curated_family_match"], "yes")
            self.assertEqual(rows[4]["oewn_derivation_curated_family_match"], "no")
            self.assertEqual(rows[2]["oewn_derivation_pair_match"], "yes")
            self.assertEqual(rows[2]["oewn_pos_status"], "match")
            self.assertEqual(rows[3]["oewn_pos_status"], "mismatch")
            self.assertFalse(summary["automatic_import"])


if __name__ == "__main__":
    unittest.main()
