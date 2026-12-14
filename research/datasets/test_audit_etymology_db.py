import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path

from audit_etymology_db import audit_etymology_db, term_shape


FIELDS = [
    "term_id", "lang", "term", "reltype", "related_term_id",
    "related_lang", "related_term", "position", "group_tag",
    "parent_tag", "parent_position",
]


class EtymologyDBAuditTests(unittest.TestCase):
    def test_term_shape_separates_hyphenated_compounds_from_single_tokens(self):
        self.assertEqual(term_shape("know-it-all"), "hyphenated_compound")
        self.assertEqual(term_shape("co-responsibility"), "hyphenated_compound")
        self.assertEqual(term_shape("train‑mate"), "hyphenated_compound")
        self.assertEqual(term_shape("-preneur"), "affix_or_bound_form")
        self.assertEqual(term_shape("act of"), "multiword")
        self.assertEqual(term_shape("counteractive"), "single_token")

    def test_english_language_name_alias_is_recognized(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "etymology.csv.gz"
            with gzip.open(source, "wt", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(FIELDS)
                writer.writerow(["1", "English", "color", "derived_from", "2", "English", "colour", "0", "", "", ""])
            vocabulary = root / "vocabulary.json"
            vocabulary.write_text(json.dumps([["color"]]), encoding="utf-8")
            families = root / "families.json"
            families.write_text(json.dumps({"groups": []}), encoding="utf-8")
            codes = root / "codes.csv"
            codes.write_text("en,English\n", encoding="utf-8")
            summary = audit_etymology_db(source, vocabulary, families, codes, root / "out")
            self.assertEqual(summary["english_term_rows"], 1)
            self.assertEqual(summary["english_to_english_relation_rows"], 1)
            self.assertEqual(summary["candidate_relation_rows"], 1)

    def test_english_crosswalk_preserves_relation_types_and_lineage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "etymology.csv.gz"
            rows = [
                ["1", "en", "act", "has_prefix", "2", "en", "react", "0", "", "", ""],
                ["3", "en", "accept", "derived_from", "4", "en", "accepted", "0", "", "", ""],
                ["5", "en", "act", "compound_of", "6", "en", "act of", "0", "", "", ""],
                ["7", "fr", "amour", "borrowed_from", "8", "en", "love", "0", "", "", ""],
                ["9", "en", "science", "has_suffix", "10", "en", "scientist", "0", "", "", ""],
                ["11", "en", "root", "root", "", "", "", "", "", "", ""],
            ]
            with gzip.open(source, "wt", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(FIELDS)
                writer.writerows(rows)
            vocabulary = root / "vocabulary.json"
            vocabulary.write_text(json.dumps([["accept"], ["science"]]), encoding="utf-8")
            families = root / "families.json"
            families.write_text(json.dumps({"groups": [{"base": "act", "words": ["act"]}]}), encoding="utf-8")
            codes = root / "codes.csv"
            codes.write_text("en,English\nfr,French\n", encoding="utf-8")

            output = root / "out"
            summary = audit_etymology_db(source, vocabulary, families, codes, output)
            with (output / "etymology-db-english-candidate-review-queue.csv").open(
                encoding="utf-8", newline=""
            ) as handle:
                candidates = list(csv.DictReader(handle))

            self.assertEqual(summary["total_relation_rows"], 6)
            self.assertEqual(summary["english_to_english_relation_rows"], 4)
            self.assertEqual(summary["english_cross_language_relation_rows"], 1)
            self.assertEqual(summary["candidate_relation_rows"], 4)
            self.assertEqual(summary["unique_candidate_term_surfaces"], 4)
            self.assertEqual(summary["candidate_relation_category_counts"]["derived_from_requires_review"], 1)
            self.assertEqual(summary["candidate_relation_category_counts"]["affix_component_relation"], 2)
            self.assertEqual(summary["candidate_relation_category_counts"]["word_formation"], 1)
            self.assertEqual(summary["automatic_import"], False)
            by_word = {row["candidate_term"]: row for row in candidates}
            self.assertEqual(by_word["react"]["anchor_status"], "curated_family_anchor")
            self.assertEqual(by_word["accepted"]["relation_category"], "derived_from_requires_review")
            self.assertEqual(by_word["act of"]["candidate_term_shape"], "multiword")
            self.assertEqual(by_word["scientist"]["anchor_status"], "vocabulary_only_anchor")
            self.assertEqual(by_word["react"]["source_license"], "CC BY-SA 3.0")


if __name__ == "__main__":
    unittest.main()
