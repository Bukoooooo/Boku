import unittest
from research.datasets.unimorph_segmentation_field_logic import classify_segmentation_fields

class UniMorphSegmentationFieldLogicTests(unittest.TestCase):
    def test_expected_four_fields(self):
        result=classify_segmentation_fields(["lemma","form","features","segmentation"])
        self.assertEqual(result["classification"],"expected_field_count")
        self.assertFalse(result["safe_to_trim"])

    def test_extra_trailing_empty_field_is_structurally_trim_safe(self):
        result=classify_segmentation_fields(["lemma","form","features","segmentation",""])
        self.assertEqual(result["classification"],"extra_trailing_empty_fields")
        self.assertTrue(result["safe_to_trim"])
        self.assertEqual(result["extra_field_count"],1)

    def test_extra_nonempty_field_is_not_trim_safe(self):
        result=classify_segmentation_fields(["lemma","form","features","segmentation","unexpected"])
        self.assertEqual(result["classification"],"extra_nonempty_fields")
        self.assertFalse(result["safe_to_trim"])

    def test_missing_field_is_not_repaired_automatically(self):
        result=classify_segmentation_fields(["lemma","form","features"])
        self.assertEqual(result["classification"],"missing_fields")
        self.assertFalse(result["safe_to_trim"])
        self.assertEqual(result["missing_field_count"],1)

if __name__=="__main__":
    unittest.main()
