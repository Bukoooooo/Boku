import unittest
from pathlib import Path
import json
from jsonschema import Draft202012Validator
from research.datasets.normalize_linguabase_clue_bundles import clue_value, build_bundle, CLUE_COLUMNS, validate_columns

class ClueBundleNormalizerTests(unittest.TestCase):
    def test_star_markers_are_parsed_and_raw_value_retained(self):
        item,issue=clue_value("clue_W1","short clue***")
        self.assertIsNone(issue)
        self.assertEqual(item["recommendation_stars"],3)
        self.assertEqual(item["raw_value"],"short clue***")
        self.assertEqual(item["normalized_display_text"],"short clue")

    def test_na_and_empty_clues_are_not_usable(self):
        for value in (None,"","N/A","  n/a  "):
            with self.subTest(value=value):
                self.assertFalse(clue_value("clue_W1",value)[0]["usable"])

    def test_duplicate_word_meaning_rows_are_preserved_for_review(self):
        raw={"word":"alpha","meaning":"main","senses":["sense"],
             "sense_words":["beta"],**{field:None for field in CLUE_COLUMNS}}
        raw["clue_W1"]="short clue"
        bundle,reasons=build_bundle("clues.core.parquet",1,raw,"core",True)
        self.assertIsNotNone(bundle)
        self.assertIn("duplicate_word_meaning_key",reasons)
        self.assertFalse(bundle["validation"]["automatic_approval"])
        self.assertEqual(bundle["validation"]["audience_review_status"],"pending")

    def test_bundle_conforms_to_schema_and_contains_all_26_fields(self):
        raw={"word":"alpha","meaning":"main","senses":["sense"],
             "sense_words":["beta"],**{field:None for field in CLUE_COLUMNS}}
        raw["clue_W1"]="short clue"
        bundle,_=build_bundle("clues.core.parquet",1,raw,"core")
        schema=json.loads(Path("schemas/clue-bundle.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(list(Draft202012Validator(schema).iter_errors(bundle)),[])
        self.assertEqual(len(bundle["clues"]),26)

    def test_verified_26_column_contract(self):
        columns=["word","meaning","senses","sense_words",*CLUE_COLUMNS]
        self.assertEqual(validate_columns(columns),([],[]))
        self.assertIn("clue_ASS",CLUE_COLUMNS)
        self.assertNotIn("clue_ASSOC",CLUE_COLUMNS)
        missing,unexpected=validate_columns(columns[:-1])
        self.assertIn("clue_E3",missing)
        self.assertEqual(unexpected,[])

    def test_no_usable_clues_and_long_clues_are_flagged(self):
        raw={"word":"alpha","meaning":"main","senses":[],"sense_words":[],
             **{field:None for field in CLUE_COLUMNS}}
        bundle,reasons=build_bundle("clues.core.parquet",1,raw,"core")
        self.assertIn("no_usable_clues",reasons)
        raw["clue_W1"]="x"*201
        bundle,reasons=build_bundle("clues.core.parquet",2,raw,"core")
        self.assertTrue(any("length_or_word_count_outlier" in x for x in reasons))
        self.assertEqual(bundle["validation"]["audience_review_status"],"pending")

    def test_missing_meaning_is_not_fabricated(self):
        raw={"word":"alpha","meaning":None,"senses":[],"sense_words":[],
             **{field:None for field in CLUE_COLUMNS}}
        bundle,reasons=build_bundle("clues.core.parquet",1,raw,"core")
        self.assertIsNone(bundle)
        self.assertEqual(reasons,["missing_word_or_meaning"])

if __name__=="__main__":
    unittest.main()
