import unittest
from research.datasets.oewn_relation_diff import build_boku_edge_review_queue, build_private_boku_edge_review_queue, extract_graphs, compare_graphs, relation_source_overlap, sense_target_resolution, summarize_boku_scope

class RelationGraphTests(unittest.TestCase):
    def test_synset_and_sense_edges_are_separate(self):
        entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","antonym":["s2"],"derivation":["s3"]}]}}}
        synsets={"y":{"hypernym":["z"],"members":["test"],"definition":["gloss"]}}
        graph=extract_graphs(entries,synsets)
        self.assertEqual(graph["synset"]["edges"],{("y","hypernym","z")})
        self.assertEqual(graph["sense"]["edges"],{("s1","antonym","s2"),("s1","derivation","s3")})
    def test_directed_inverse_edges_are_not_collapsed(self):
        before=extract_graphs({},{"a":{"hypernym":["b"]},"b":{"hypernym":[]}})
        after=extract_graphs({},{"a":{"hypernym":[]},"b":{"hypernym":["a"]}})
        diff=compare_graphs(before,after)
        self.assertEqual(diff["levels"]["synset"]["removed_edge_count"],2)
        self.assertEqual(diff["levels"]["synset"]["added_edge_count"],2)

    def test_inverse_edges_are_expanded_when_target_exists(self):
        graph=extract_graphs({},{"a":{"hypernym":["b"]},"b":{}})
        self.assertIn(("b","hyponym","a"),graph["synset"]["edges"])
    def test_sense_to_synset_exemplifies_has_no_backlink(self):
        entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","exemplifies":["z"]}]}}}
        graph=extract_graphs(entries,{"y":{},"z":{}})
        self.assertIn(("s1","exemplifies","z"),graph["sense"]["edges"])
        self.assertNotIn(("z","is_exemplified_by","s1"),graph["synset"]["edges"])
    def test_duplicate_targets_are_set_deduplicated(self):
        graph=extract_graphs({},{"a":{"hypernym":["b","b"]}})
        self.assertEqual(len(graph["synset"]["edges"]),1)
    def test_non_relation_fields_are_excluded(self):
        graph=extract_graphs({},{"a":{"members":["b"],"definition":["gloss"],"wikidata":["Q1"],"sent":["template"],"subcat":["frame"],"hypernym":["b"]}})
        self.assertEqual(len(graph["synset"]["edges"]),1)

    def test_sense_target_resolution_distinguishes_sense_and_synset(self):
        entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","antonym":["s2"],"exemplifies":["z"]},{"id":"s2","synset":"z"}]}}}
        result=sense_target_resolution(entries,{"y":{},"z":{}})
        self.assertEqual(result["antonym"],{"sense":1})
        self.assertEqual(result["exemplifies"],{"synset":1})

    def test_relation_source_overlap_detects_target_type_migration(self):
        before={"test":{"n":{"sense":[{"id":"s1","synset":"y","exemplifies":["s2"]}]}}}
        after={"test":{"n":{"sense":[{"id":"s1","synset":"y","exemplifies":["z"]}]}}}
        result=relation_source_overlap(before,after,"exemplifies")
        self.assertEqual(result["shared_source_senses"],1)
        self.assertEqual(result["shared_sources_with_target_set_changes"],1)
        self.assertEqual(result["before_target_count"],1)
        self.assertEqual(result["after_target_count"],1)

    def test_boku_edge_queue_contains_only_hash_locators(self):
        before_entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","antonym":["s2"]}]}}}
        after_entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","antonym":["s3"]}]}}}
        before_synsets={"y":{}}
        after_synsets={"y":{}}
        before=extract_graphs(before_entries,before_synsets)
        after=extract_graphs(after_entries,after_synsets)
        queue=build_boku_edge_review_queue({"test"},before_entries,after_entries,before,after)
        self.assertEqual(queue["summary"]["total_review_rows"],2)
        self.assertTrue(queue["summary"]["all_rows_need_review"])
        for row in queue["review_rows"]:
            self.assertEqual(len(row["source_locator_sha256"]),64)
            self.assertEqual(len(row["target_locator_sha256"]),64)
            self.assertEqual(len(row["edge_locator_sha256"]),64)
            self.assertNotIn("test",str(row))

    def test_boku_scope_counts_actual_edge_changes_not_linkage_only(self):
        before_entries={"test":{"n":{"sense":[{"id":"s1","synset":"y"}]}}}
        after_entries={"test":{"n":{"sense":[{"id":"s1","synset":"y"}]}}}
        before=extract_graphs(before_entries,{"y":{"hypernym":["z"]},"z":{}})
        after=extract_graphs(after_entries,{"y":{"hypernym":["q"]},"z":{},"q":{}})
        summary=summarize_boku_scope({"test"},before_entries,after_entries,before,after)
        self.assertEqual(summary["synset"]["removed_edges_touching_boku_records"],2)
        self.assertEqual(summary["synset"]["added_edges_touching_boku_records"],2)

    def test_private_queue_contains_context_for_manual_review(self):
        before_entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","antonym":["s2"]},{"id":"s2","synset":"z"}]}}}
        after_entries={"test":{"n":{"sense":[{"id":"s1","synset":"y","antonym":["s3"]},{"id":"s3","synset":"z"}]}}}
        before_synsets={"y":{"partOfSpeech":"n","members":["test"],"definition":["sample concept"]},"z":{"partOfSpeech":"n","members":["other"],"definition":["other concept"]}}
        after_synsets=before_synsets
        before=extract_graphs(before_entries,before_synsets)
        after=extract_graphs(after_entries,after_synsets)
        queue=build_private_boku_edge_review_queue({"test"},before_entries,after_entries,before_synsets,after_synsets,before,after)
        self.assertEqual(queue["summary"]["total_review_rows"],4)
        self.assertEqual(queue["visibility"],"private")
        self.assertEqual(queue["review_rows"][0]["affected_boku_terms"],["test"])
        self.assertIn("record_id",queue["review_rows"][0]["source"])
    def test_invalid_relation_target_is_reported(self):
        graph=extract_graphs({},{"a":{"hypernym":["b",None]}})
        self.assertEqual(graph["synset"]["malformed"]["synset:hypernym:invalid_target"],1)

if __name__=="__main__": unittest.main()
