import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_unanchored_component_review_queue import build_queue, read_jsonl_gzip, render_report


def component(component_id, size=4, coverage=0.9, conflicts=0, pilot=2):
    words = [{"lemma": f"word{i}", "pos": ["noun"]} for i in range(size)]
    edges = [{
        "morpheme_type": "suffix", "morpheme": "ness",
        "source_pos_resolution": "source_annotation",
        "target_pos_resolution": "source_annotation",
        "source_evidence": {"source_rows": [i + 1]},
    } for i in range(pilot)]
    return {
        "component_id": component_id, "word_count": size, "edge_count": len(edges),
        "lexical_coverage": coverage, "lexically_supported_word_count": round(size * coverage),
        "oewn_pos_conflict_word_count": conflicts, "words": words, "edges": edges,
    }


class UnanchoredComponentReviewQueueTests(unittest.TestCase):
    def test_priority_bands_are_explainable(self):
        records = [
            component("p1", 10, 0.9, 0),
            component("p2", 10, 0.6, 0),
            component("p3-large", 30, 0.9, 0),
            component("p3-conflict", 10, 0.9, 1),
            component("p4", 10, 0.4, 0),
        ]
        summary, queue = build_queue(records)
        self.assertEqual([item["priority_band"] for item in queue].count("P1_compact_high_lexical_coverage"), 1)
        self.assertEqual(summary["stats"]["priority_band_counts"]["P2_compact_moderate_lexical_coverage"], 1)
        self.assertEqual(summary["stats"]["priority_band_counts"]["P3_large_or_pos_conflict_review"], 2)
        self.assertEqual(summary["stats"]["priority_band_counts"]["P4_low_coverage_or_insufficient_neighborhood"], 1)

    def test_all_member_and_edge_evidence_is_preserved(self):
        record = component("preserve")
        summary, queue = build_queue([record])
        self.assertEqual(queue[0]["words"], record["words"])
        self.assertEqual(queue[0]["edges"], record["edges"])
        self.assertEqual(queue[0]["edges"][0]["source_evidence"]["source_rows"], [1])

    def test_deterministic_order_is_independent_of_input_order(self):
        records = [component("a"), component("b"), component("c")]
        first = build_queue(records)[1]
        second = build_queue(list(reversed(records)))[1]
        self.assertEqual([x["component_id"] for x in first], [x["component_id"] for x in second])

    def test_duplicate_ids_and_invalid_coverage_are_rejected(self):
        with self.assertRaises(ValueError):
            build_queue([component("dup"), component("dup")])
        with self.assertRaises(ValueError):
            build_queue([component("bad", coverage=1.2)])

    def test_no_approval_is_possible_in_generated_queue(self):
        summary, queue = build_queue([component("pending")])
        self.assertFalse(summary["policy"]["no_edges_or_memberships_are_approved"] is False)
        self.assertEqual(queue[0]["human_decision"], "pending")
        self.assertFalse(queue[0]["learner_facing_approved"])
        self.assertFalse(queue[0]["production_approved"])

    def test_gzip_jsonl_reader_and_report(self):
        record = component("readme")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "components.jsonl.gz"
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                stream.write(json.dumps(record) + "\n")
            loaded = list(read_jsonl_gzip(path))
        summary, _ = build_queue(loaded)
        self.assertIn("Priority rules", render_report(summary))


if __name__ == "__main__":
    unittest.main()
