import unittest, json
from pathlib import Path
from jsonschema import Draft202012Validator
from research.datasets.normalize_linguabase_group_resources import (
    parse_csv_members, category_resources, category_antonym_resource,
    opposite_pair_resource, topic_resource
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

    def test_full_member_count_mismatch_is_not_silently_accepted(self):
        raw={"category":"demo","n_members":3,"members":"alpha,beta",
             "members_core":"alpha","members_loose":"beta"}
        rows=list(category_resources("x",1,raw,{"alpha"}))
        full_issues=[issue for item,issue in rows if issue and issue.get("reason")=="category_member_count_mismatch"]
        emitted=[item for item,issue in rows if item]
        self.assertEqual(len(full_issues),1)
        self.assertEqual({x["group"]["membership_tier"] for x in emitted},{"core"})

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

    def test_topic_group_preserves_headword_sense_and_content_metadata(self):
        raw={"headword":"alpha","sense":"first sense","description":"demo topic",
             "members":["alpha","beta"],"member_count":2,"content_rating":"PG-13",
             "quality_score":0.7}
        item,issues=topic_resource("x",4,raw,{"alpha"})
        self.assertFalse(issues)
        self.assertEqual(item["group"]["headword_sense"],"first sense")
        self.assertEqual(item["metadata"]["content_rating"],"PG-13")
        self.assertEqual(item["validation"]["audience_review_status"],"pending")

    def test_category_antonym_keeps_valid_members_but_flags_invalid_tokens(self):
        raw={"category":"demo","axis":"temperature","opposite_names":["cold"],
             "opposite_members":["alpha:5","broken-token"]}
        item,issues=category_antonym_resource("x",5,raw,{"alpha"})
        self.assertIsNotNone(item)
        self.assertEqual(item["group"]["members"][0]["form"],"alpha")
        self.assertEqual(item["group"]["members"][0]["rating"],5)
        self.assertTrue(issues)
        self.assertIn("Invalid antonym tokens",item["validation"]["review_reason"])

    def test_opposite_topic_invalid_member_is_not_silently_dropped(self):
        raw={"topic_a":"warm","topic_b":"cold","topic_a_members":["alpha",None],
             "topic_b_members":["beta"],"score":0.8}
        item,issues=opposite_pair_resource("x",6,raw,{"alpha"})
        self.assertIsNone(item)
        self.assertTrue(issues)

    def test_all_resource_kinds_validate_against_group_schema(self):
        schema=json.loads(Path("schemas/group-resource.schema.json").read_text(encoding="utf-8"))
        validator=Draft202012Validator(schema)
        raw={"category":"demo","n_members":2,"members":"alpha,beta",
             "members_core":"alpha","members_loose":"beta"}
        category=[x for x,issue in category_resources("x",1,raw,{"alpha"}) if x]
        antonym,_=category_antonym_resource("x",2,
            {"category":"demo","axis":"warm-cold","opposite_names":["cold"],
             "opposite_members":["alpha:5"]},{"alpha"})
        pair,_=opposite_pair_resource("x",3,
            {"topic_a":"warm","topic_b":"cold","topic_a_members":["alpha"],
             "topic_b_members":["beta"],"score":0.8},{"alpha"})
        topic,_=topic_resource("x",4,
            {"headword":"alpha","sense":"sense","description":"demo",
             "members":["alpha","beta"],"member_count":2},{"alpha"})
        resources=category+[antonym,pair,topic]
        self.assertTrue(all(item is not None for item in resources))
        for item in resources:
            with self.subTest(kind=item["resource_kind"]):
                self.assertEqual(list(validator.iter_errors(item)),[])

    def test_duplicate_topic_keys_keep_distinct_source_rows(self):
        raw={"headword":"alpha","sense":"same sense","description":"topic",
             "members":["alpha","beta"],"member_count":2}
        first,_=topic_resource("topics.parquet",10,raw,{"alpha"})
        second,_=topic_resource("topics.parquet",11,raw,{"alpha"})
        self.assertNotEqual(first["resource_id"],second["resource_id"])
        self.assertEqual(first["group"]["headword_sense"],second["group"]["headword_sense"])

    def test_duplicate_normalized_members_are_preserved_but_flagged(self):
        category_raw={"category":"demo","n_members":3,"members":"alpha,Alpha,beta",
                      "members_core":"alpha","members_loose":"beta"}
        category=list(category_resources("x",20,category_raw,{"alpha"}))
        full=[(item,issue) for item,issue in category
              if item and item["group"]["membership_tier"]=="full"][0]
        self.assertEqual(full[1]["reason"],"duplicate_normalized_member_forms")
        self.assertIn("Duplicate normalized member forms",full[0]["validation"]["review_reason"])

        topic_raw={"headword":"alpha","sense":"sense","description":"demo",
                   "members":["alpha"," ALPHA "],"member_count":2}
        topic,issues=topic_resource("x",21,topic_raw,{"alpha"})
        self.assertEqual(issues[0]["reason"],"duplicate_normalized_topic_members")
        self.assertIn("Duplicate normalized topic members",topic["validation"]["review_reason"])

        pair_raw={"topic_a":"warm","topic_b":"cold","topic_a_members":["alpha"],
                  "topic_b_members":[" ALPHA "],"score":0.8}
        pair,issues=opposite_pair_resource("x",22,pair_raw,{"alpha"})
        self.assertEqual(issues[0]["reason"],"duplicate_or_overlapping_opposite_topic_members")
        self.assertIn("overlapping",pair["validation"]["review_reason"])

        antonym_raw={"category":"demo","axis":"temperature","opposite_names":["cold"],
                     "opposite_members":["alpha:5"," ALPHA :6"]}
        antonym,issues=category_antonym_resource("x",23,antonym_raw,{"alpha"})
        self.assertEqual(issues[0]["reason"],"duplicate_normalized_antonym_members")
        self.assertIn("Duplicate normalized antonym members",antonym["validation"]["review_reason"])

    def test_non_target_groups_are_not_exported(self):
        raw={"category":"demo","n_members":1,"members":"gamma",
             "members_core":"gamma","members_loose":"gamma"}
        rows=[x for x,issue in category_resources("x",1,raw,{"alpha"}) if x]
        self.assertEqual(rows,[])

if __name__=="__main__":
    unittest.main()
