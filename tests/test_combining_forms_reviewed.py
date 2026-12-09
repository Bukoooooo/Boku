import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEWED = ROOT / "data" / "research" / "combining_forms_reviewed.json"
CANDIDATES = ROOT / "data" / "research" / "combining_forms_candidates.json"


class ReviewedCombiningFormInventoryTest(unittest.TestCase):
    def test_reviewed_inventory_is_separate_and_non_production(self):
        data = json.loads(REVIEWED.read_text(encoding="utf-8"))
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(data["status"], "curated_research_classifications")
        self.assertFalse(data["policy"]["production_approved"])
        self.assertTrue(data["policy"]["creates_no_word_family_edges"])
        self.assertTrue(data["policy"]["candidate_inventory_remains_unchanged"])

    def test_all_candidate_forms_have_classification_evidence(self):
        data = json.loads(REVIEWED.read_text(encoding="utf-8"))
        records = {item["form"]: item for item in data["records"]}
        self.assertTrue({"micro", "bio", "photo", "neuro", "auto", "electro", "geo", "macro", "mono", "poly", "thermo", "hydro", "psycho", "phono", "chrono", "magneto", "astro", "morpho", "aero", "cyto", "tele", "radio", "theo", "ferro", "ferri", "chemo", "crypto", "zoo", "gen", "logy", "ology"}.issubset(records))
        for record in records.values():
            self.assertEqual(record["review_status"], "reviewed_morpheme_class_only")
            self.assertTrue(record["sources"])
            self.assertTrue(record["senses"])
            if record["position"] == ["initial"]:
                self.assertGreater(record["matched_morphynet_prefix_edges"], 0)
            else:
                self.assertEqual(record["matched_morphynet_prefix_edges"], 0)
            self.assertTrue(all(item["url"].startswith("https://") for item in record["sources"]))
        self.assertEqual(records["auto"]["reviewed_class"], "sense_specific_combining_form")
        self.assertEqual(records["photo"]["matched_morphynet_prefix_edges"], 626)
        self.assertEqual(records["gen"]["reviewed_class"], "final_combining_form")
        self.assertEqual(records["logy"]["position"], ["final"])
        self.assertEqual(records["ology"]["reviewed_class"], "final_combining_form_variant")


    def test_six_additional_final_combining_forms_are_researched_separately(self):
        data = json.loads(REVIEWED.read_text(encoding="utf-8"))
        records = {item["form"]: item for item in data["records"]}
        expected = {"phobia", "cide", "ectomy", "meter", "gram", "graphy"}
        self.assertTrue(expected.issubset(records))
        for form in expected:
            record = records[form]
            self.assertEqual(record["position"], ["final"])
            self.assertEqual(record["reviewed_class"], "final_combining_form")
            self.assertEqual(record["review_status"], "reviewed_morpheme_class_only")
            self.assertEqual(record["matched_morphynet_prefix_edges"], 0)
            self.assertTrue(record["senses"])
            self.assertTrue(record["sources"])
            self.assertTrue(record["caveats"])

    def test_candidate_inventory_remains_unreviewed(self):
        candidates = json.loads(CANDIDATES.read_text(encoding="utf-8"))
        self.assertEqual(candidates["status"], "research_candidates_only")
        self.assertTrue(all(item["review_status"] == "unreviewed" for item in candidates["records"]))


if __name__ == "__main__":
    unittest.main()
