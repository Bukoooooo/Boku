import csv
import json
import tempfile
import unittest
from pathlib import Path

from morphynet_family_queue import build_candidate_index, build_family_group_index, build_queue, classify_morphology, load_family_map, load_families, load_words


class MorphyNetQueueTests(unittest.TestCase):
    def test_queue_keeps_pos_direction_and_attribution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source.tsv"
            source.write_text(
                "teach\tteacher\tV\tN\ter\tsuffix\n"
                "teacher\tteachers\tN\tN\ts\tsuffix\n"
                "bad\trow\tV\n"
                "care\tcareful\tN\tJ\tful\tsuffix\n",
                encoding="utf-8",
            )
            output = root / "queue.csv"
            counts = build_queue(source, {"teach", "care"}, {"care"}, {"care": ["care"]}, output)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["candidate_word"], "teacher")
            self.assertEqual(rows[0]["source_pos"], "V")
            self.assertEqual(rows[0]["target_pos"], "N")
            self.assertEqual(rows[0]["relation_direction"], "source_to_target")
            self.assertEqual(rows[0]["source_license"], "CC BY-SA 3.0")
            self.assertEqual(rows[0]["anchor_status"], "vocabulary_only_anchor")
            self.assertEqual(rows[1]["anchor_status"], "curated_family_anchor")
            self.assertEqual(rows[1]["anchor_family_bases"], "care")
            self.assertEqual(counts["malformed_rows"], 1)
            self.assertEqual(counts["candidate_rows"], 2)
            index = root / "index.csv"
            index_summary = build_candidate_index(output, index)
            with index.open(encoding="utf-8", newline="") as handle:
                index_rows = list(csv.DictReader(handle))
            self.assertEqual(index_summary["unique_candidate_words"], 2)
            self.assertEqual(len(index_rows), 2)

    def test_hyphenated_candidate_is_routed_to_manual_compound_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source.tsv"
            source.write_text(
                "know\\tknow-it-all\\tV\\tN\\tit-all\\tsuffix\\n",
                encoding="utf-8",
            )
            output = root / "queue.csv"
            counts = build_queue(
                source, {"know"}, {"know"}, {"know": ["know"]}, output
            )
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["review_status"], "manual_review_hyphenated_compound")
            self.assertEqual(counts["hyphenated_compound_candidates"], 1)

    def test_inflectional_looking_patterns_are_flagged_not_removed(self):
        flag, note = classify_morphology("V", "V", "ed", "suffix")
        self.assertEqual(flag, "possible_inflection")
        self.assertIn("past-tense", note)
        flag, note = classify_morphology("V", "N", "ing", "suffix")
        self.assertEqual(flag, "possible_inflection_or_gerund")
        flag, _ = classify_morphology("J", "N", "ness", "suffix")
        self.assertEqual(flag, "no_common_inflection_pattern_flag")


    def test_family_group_index_expands_candidate_memberships(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "index.csv"
            source.write_text(
                "candidate_word,review_status,relation_count,known_anchor_count,anchor_statuses,source_pos_values,target_pos_values,affix_types,relation_directions,curated_family_bases,source_name,source_license,source_url,source_citation\n"
                "action,new_vocabulary_candidate_review,2,1,curated_family_anchor,V,N,suffix,source_to_target,act,MorphyNet,CC BY-SA 3.0,https://example.test,citation\n"
                "reaction,new_vocabulary_candidate_review,1,1,curated_family_anchor,V,N,prefix,source_to_target,act;react,MorphyNet,CC BY-SA 3.0,https://example.test,citation\n",
                encoding="utf-8",
            )
            output = root / "groups.csv"
            summary = build_family_group_index(source, output)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["family_group_count"], 2)
            self.assertEqual(summary["candidate_family_memberships"], 3)
            self.assertEqual([r["family_base"] for r in rows], ["act", "act", "react"])



    def test_loaders_read_existing_boku_shapes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vocabulary = root / "vocab.json"
            vocabulary.write_text(json.dumps([["Teach", "verb"], ["care", "noun"]]), encoding="utf-8")
            families = root / "families.json"
            families.write_text(json.dumps({"groups": [{"base": "care", "words": ["teacher", "careful"]}]}), encoding="utf-8")
            self.assertEqual(load_words(vocabulary), {"teach", "care"})
            self.assertEqual(load_families(families), {"teacher", "careful"})
            self.assertEqual(load_family_map(families), {"teacher": ["care"], "careful": ["care"]})


if __name__ == "__main__":
    unittest.main()
