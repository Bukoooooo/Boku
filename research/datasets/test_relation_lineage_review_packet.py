import unittest
from research.datasets.relation_lineage_review_packet import build_difference_packet

class RelationLineageReviewPacketTests(unittest.TestCase):
    def test_preserves_direction_provenance_and_blank_decision(self):
        pair=("base","derived")
        packet=build_difference_packet(
            {pair}, set(),
            {pair:{("N","V","-ize","suffix")}}, {},
            {pair:[17]}, {pair:["a"*64]}, {}, {},
            "pinned-revision",
        )
        self.assertEqual(packet["summary"]["total_items"],1)
        item=packet["review_items"][0]
        self.assertEqual(item["source_word"],"base")
        self.assertEqual(item["target_word"],"derived")
        self.assertEqual(item["morphynet_row_locators"],["row:17"])
        self.assertEqual(item["morphynet_analyses"],[["N","V","-ize","suffix"]])
        self.assertIsNone(item["review_decision"])
        self.assertEqual(item["review_status"],"needs_review")

    def test_handles_unimorph_only_direction(self):
        pair=("stem","form")
        packet=build_difference_packet(
            set(), {pair}, {}, {pair:{("N:N","-s")}},
            {}, {}, {pair:[3]}, {pair:["b"*64]},
            "pinned-revision",
        )
        item=packet["review_items"][0]
        self.assertEqual(item["difference"],"unimorph_only_directed_pair")
        self.assertEqual(item["unimorph_row_locators"],["row:3"])

if __name__ == "__main__":
    unittest.main()
