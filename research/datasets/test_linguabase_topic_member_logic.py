import unittest
from research.datasets.linguabase_topic_member_logic import classify_topic_members

class TopicMemberCountTests(unittest.TestCase):
    def test_matching_count(self):
        self.assertEqual(classify_topic_members(2,["a","b"])["classification"],"valid")

    def test_mismatch_requires_review(self):
        result=classify_topic_members(3,["a","b"])
        self.assertEqual(result["classification"],"member_count_mismatch")
        self.assertTrue(result["review_required"])

    def test_null_or_invalid_members_require_review(self):
        self.assertEqual(classify_topic_members(2,None)["classification"],"members_not_list")
        self.assertEqual(classify_topic_members(2,["a",""])["classification"],"invalid_member_value")

    def test_invalid_member_count_requires_review(self):
        self.assertEqual(classify_topic_members(None,[])["classification"],"member_count_missing_or_invalid")

if __name__=="__main__":
    unittest.main()
