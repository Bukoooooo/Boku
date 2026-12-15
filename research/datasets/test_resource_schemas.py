import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator
from research.datasets.source_snapshot_identity import TRANSFORMATION_ID
from research.datasets.source_snapshot_identity import TRANSFORMATION_ID

ROOT=Path(__file__).resolve().parents[2]
SOURCE={
    "dataset_id":"linguabase","dataset_version":"fixture",
    "source_file":"fixture.parquet","source_record_locator":"row:1",
    "source_record_hash":"a"*64,"source_snapshot_sha256":"b"*64,"transformation_id":TRANSFORMATION_ID,"licence_id":"CC0-1.0",
    "attribution_id":"Linguabase","lineage_group":"linguabase"
}

class ResourceSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.group=json.loads((ROOT/"schemas/group-resource.schema.json").read_text())
        cls.clue=json.loads((ROOT/"schemas/clue-bundle.schema.json").read_text())
        Draft202012Validator.check_schema(cls.group)
        Draft202012Validator.check_schema(cls.clue)
        cls.group_validator=Draft202012Validator(cls.group)
        cls.clue_validator=Draft202012Validator(cls.clue)

    def test_category_antonym_group_rating_bounds(self):
        row={
            "schema_version":"1.0.0","resource_id":"b"*64,
            "resource_kind":"category_antonym_group","source":SOURCE,
            "group":{"group_id":"cat-ant-1","members":[
                {"form":"alpha","normalized_form":"alpha","language":"en","member_role":"opposite","rating":7}
            ]},
            "metadata":{"content_rating":"PG"},
            "validation":{"status":"candidate","automatic_approval":False,"audience_review_status":"pending"}
        }
        self.group_validator.validate(row)
        row["group"]["members"][0]["rating"]=8
        self.assertTrue(list(self.group_validator.iter_errors(row)))

    def test_topic_pair_keeps_two_member_pools_separate(self):
        row={
            "schema_version":"1.0.0","resource_id":"c"*64,
            "resource_kind":"opposite_topic_pair","source":SOURCE,
            "group":{"group_id":"pair-1","members":[],
                "topic_a_members":[{"form":"alpha","normalized_form":"alpha","language":"en","member_role":"topic_a_member"}],
                "topic_b_members":[{"form":"beta","normalized_form":"beta","language":"en","member_role":"topic_b_member"}]},
            "validation":{"status":"candidate","automatic_approval":False,"audience_review_status":"pending"}
        }
        self.group_validator.validate(row)

    def test_clue_bundle_requires_all_fields_and_pending_audience_review(self):
        fields=["clue_W1","clue_W2","clue_W3","clue_W4","clue_W5","clue_SYN","clue_DEF","clue_CAT","clue_FUN","clue_ASS","clue_PRO","clue_CON","clue_FIG","clue_EX","clue_ACT","clue_NEG","clue_SIT","clue_LOC","clue_SND","clue_OBV","clue_L1","clue_L2","clue_L3","clue_E1","clue_E2","clue_E3"]
        clues={name:None for name in fields}
        clues["clue_W1"]={"source_field":"clue_W1","raw_value":"animal***","recommendation_stars":3,"usable":True,"normalized_display_text":"animal"}
        row={
            "schema_version":"1.0.0","bundle_id":"d"*64,"source":SOURCE,
            "word":{"form":"alpha","normalized_form":"alpha","language":"en"},
            "meaning":"main","senses":[],"sense_words":[],"clues":clues,
            "validation":{"status":"candidate","automatic_approval":False,"audience_review_status":"pending","review_reasons":[]}
        }
        self.clue_validator.validate(row)
        row["validation"]["automatic_approval"]=True
        self.assertTrue(list(self.clue_validator.iter_errors(row)))

if __name__=="__main__":
    unittest.main()
