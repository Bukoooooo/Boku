import unittest
from research.datasets.compare_candidate_endpoint_hashes import stats

class CandidateEndpointOverlapTests(unittest.TestCase):
    def test_overlap_union_and_directional_only_counts(self):
        report=stats(["a","b","c"],["b","c","d"])
        self.assertEqual(report,{
            "left_count":3,"right_count":3,"overlap_count":2,
            "union_count":4,"left_only_count":1,"right_only_count":1
        })

    def test_empty_inputs(self):
        self.assertEqual(stats([],[]),{
            "left_count":0,"right_count":0,"overlap_count":0,
            "union_count":0,"left_only_count":0,"right_only_count":0
        })

if __name__=="__main__":
    unittest.main()
