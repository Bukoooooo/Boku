import unittest
from research.datasets.normalize_linguabase_group_resources import (
    parse_csv_members, category_resources, category_antonym_resource,
    opposite_pair_resource
)

class GroupResourceNormalizerTests(unittest.TestCase):
    def test_csv_quoted_commas_and_empty_tokens(self):
        self.assertEqual(parse_csv_members('alpha,"beta, gamma"')[0],["alpha","beta, gamma"])
        self.assertIsNone(parse_csv_members("alpha,,beta")[0])

    def test_category_membership_tiers_are_distinct(self):
        raw={"category":"demo","n_members":2,"members":"alpha,beta",
             "members_core":"alpha","members_loose":"beta"}
        rows=[x for x,issue in category_resources("x",1,raw,{"alpha"}) if x]
        self.assertEqual(len(rows),2)
        self.assertEqual({x["group"]["membership_tier"] for x in rows},{"full","core"})
        self.assertTrue(all(x["validation"]["audience_review_status"]=="pending" for x in rows))

    def test_category_antonym_rating_and_axis_are_preserved(self):
        raw={"category":"demo","axis":"temperature","opposite_names":["cold"],
             "opposite_members":["alpha:5","beta:7"]}
        item,issues=category_antonym_resource("x",2,raw,{"alpha"})
        self.assertFalse(issues)
        self.assertEqual(item["group"]["members"][0]["rating"],5)
        self.assertEqual(item["group"]["axis"],"temperature")

    def test_opposite_topics_keep_separate_member_roles(self):
        raw={"topic_a":"warm","topic_b":"cold","topic_a_members":["alpha"],
             "topic_b_members":["beta"],"score":0.8,"axis":"temperature"}
        item,issues=opposite_pair_resource("x",3,raw,{"alpha"})
        self.assertFalse(issues)
        self.assertEqual([x["member_role"] for x in item["group"]["members"]],
                         ["topic_a_member","topic_b_member"])
        self.assertEqual(item["metadata"]["score"],0.8)

    def test_non_target_groups_are_not_exported(self):
        raw={"category":"demo","n_members":1,"members":"gamma",
             "members_core":"gamma","members_loose":"gamma"}
        rows=[x for x,issue in category_resources("x",1,raw,{"alpha"}) if x]
        self.assertEqual(rows,[])

if __name__=="__main__":
    unittest.main()
