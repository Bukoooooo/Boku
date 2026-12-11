import gzip
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_unanchored_morphynet_components import build_audit, read_oewn_lexical_entries, render_report


def edge(source, target, rows, morpheme="ness", rel="suffix", source_pos="adjective", target_pos="noun"):
    return {
        "source": source, "target": target, "source_pos": source_pos,
        "target_pos": target_pos, "morpheme": morpheme, "type": rel,
        "source_rows": rows, "evidence": "MorphyNet English derivational morphology v1",
    }


class UnanchoredComponentAuditTests(unittest.TestCase):
    def test_separates_anchored_and_unanchored_components(self):
        morph = [edge("kind", "kindness", [1]), edge("guile", "guileful", [2], morpheme="ful")]
        summary, records = build_audit(morph, [], {"kind"}, {"kind", "kindness", "guile"})
        stats = summary["stats"]
        self.assertEqual(stats["anchored_component_count"], 1)
        self.assertEqual(stats["anchored_morphynet_edge_count"], 1)
        self.assertEqual(stats["unanchored_component_count"], 1)
        self.assertEqual(stats["unanchored_morphynet_edge_count"], 1)
        self.assertEqual(records[0]["words"][0]["lemma"], "guile")

    def test_curated_seed_edges_anchor_their_whole_component(self):
        morph = [edge("root", "rooted", [1])]
        seeds = [{
            "source": "curated", "target": "seedword", "source_pos": "unknown",
            "target_pos": "unknown", "morpheme": "", "type": "curated_seed",
            "source_rows": [], "evidence": "Boku existing curated family data",
        }]
        summary, records = build_audit(morph, seeds, {"curated"}, set())
        self.assertEqual(summary["stats"]["unanchored_component_count"], 1)
        self.assertEqual(summary["stats"]["unanchored_morphynet_edge_count"], 1)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["words"][0]["lemma"], "root")

    def test_scowl_evidence_is_member_level_and_edge_level(self):
        morph = [
            edge("merry", "merriment", [1], morpheme="ment", source_pos="adjective"),
            edge("merriment", "merrily", [2], morpheme="ly", source_pos="noun", target_pos="adverb"),
        ]
        summary, records = build_audit(morph, [], set(), {"merry", "merriment"})
        self.assertEqual(summary["stats"]["unanchored_scowl_attested_word_count"], 2)
        self.assertEqual(summary["stats"]["unanchored_edges_both_endpoints_scowl"], 1)
        self.assertEqual(records[0]["scowl_attested_word_count"], 2)
        self.assertTrue(any(word["scowl_attested"] for word in records[0]["words"]))

    def test_oewn_exact_pos_support_is_distinguished_from_any_lemma_match(self):
        morph = [edge("parasite", "parasitic", [1], morpheme="ic", source_pos="noun", target_pos="adjective")]
        oewn = {"parasite": {"noun"}, "parasitic": {"adjective"}}
        summary, records = build_audit(morph, [], set(), set(), oewn)
        stats = summary["stats"]
        self.assertEqual(stats["unanchored_oewn_attested_word_count"], 2)
        self.assertEqual(stats["unanchored_oewn_exact_pos_word_count"], 2)
        self.assertEqual(stats["unanchored_edges_both_endpoints_oewn_exact_pos"], 1)
        self.assertEqual(stats["unanchored_lexically_supported_word_count"], 2)
        self.assertTrue(records[0]["words"][0]["oewn_attested"])

    def test_oewn_reader_maps_adjective_satellite_to_adjective(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "entries.tsv.gz"
            with gzip.open(path, "wt", encoding="utf-8") as stream:
                stream.write("lemma\tpos_label\nclear\tadjective_satellite\n")
            entries = read_oewn_lexical_entries(path)
        self.assertEqual(entries["clear"], {"adjective"})

    def test_oewn_pos_conflict_is_retained_as_evidence(self):
        morph = [edge("root", "rooted", [1], source_pos="verb", target_pos="adjective")]
        oewn = {"root": {"noun"}, "rooted": {"adjective"}}
        summary, records = build_audit(morph, [], set(), set(), oewn)
        self.assertEqual(summary["stats"]["unanchored_oewn_pos_conflict_word_count"], 1)
        self.assertEqual(records[0]["words"][1]["oewn_pos"], ["adjective"])

    def test_pilot_affix_counts_are_discovery_only(self):
        morph = [
            edge("base", "unbase", [1], morpheme="un", rel="prefix", source_pos="adjective", target_pos="adjective"),
            edge("base", "baseness", [2], morpheme="ness"),
        ]
        summary, _ = build_audit(morph, [], set(), set())
        stats = summary["stats"]
        self.assertEqual(stats["unanchored_pilot_affix_edge_count"], 2)
        self.assertEqual(stats["unanchored_pilot_affix_target_count"], 2)
        self.assertEqual(stats["unanchored_pilot_affix_counts"]["prefix:un"], 1)
        self.assertFalse(summary["policy"]["production_approved"])

    def test_source_rows_and_stable_edge_ids_are_preserved(self):
        _, records = build_audit([edge("merry", "merriment", [17, 19])], [], set(), set())
        item = records[0]["edges"][0]
        self.assertEqual(item["source_evidence"]["source_rows"], [17, 19])
        self.assertTrue(item["edge_id"].startswith("edge:"))
        self.assertFalse(item["production_approved"])

    def test_unknown_edge_pos_uses_unambiguous_component_pos(self):
        morph = [
            edge("root", "rooted", [1], source_pos="unknown", target_pos="adjective"),
            edge("root", "rootness", [2], source_pos="unknown", target_pos="noun"),
            edge("other", "root", [3], source_pos="noun", target_pos="adjective"),
        ]
        _, records = build_audit(morph, [], set(), set())
        root_edges = [item for item in records[0]["edges"] if item["source_lemma"] == "root"]
        self.assertTrue(root_edges)
        self.assertEqual({item["source_pos"] for item in root_edges}, {"adjective"})
        self.assertTrue(all(item["source_pos_resolution"] == "single_member_pos_fallback" for item in root_edges))

    def test_word_metadata_can_resolve_unknown_source_pos(self):
        morph = [edge("unanchored", "unanchoredness", [1], source_pos="unknown", target_pos="noun")]
        metadata = {"unanchored": {"pos": ["adjective"]}}
        _, records = build_audit(morph, [], set(), set(), metadata=metadata)
        record = records[0]["edges"][0]
        self.assertEqual(record["source_pos"], "adjective")
        self.assertEqual(record["source_pos_resolution"], "single_member_pos_fallback")

    def test_component_ids_are_stable_under_edge_order(self):
        rows = [edge("a", "b", [1]), edge("b", "c", [2], morpheme="ful")]
        first = build_audit(rows, [], set(), set())[1]
        second = build_audit(list(reversed(rows)), [], set(), set())[1]
        self.assertEqual(first[0]["component_id"], second[0]["component_id"])
        self.assertEqual(first[0]["words"], second[0]["words"])

    def test_size_distribution_counts_unanchored_components(self):
        rows = [edge("a", "b", [1]), edge("c", "d", [2]), edge("d", "e", [3])]
        summary, _ = build_audit(rows, [], set(), set())
        self.assertEqual(summary["stats"]["unanchored_component_size_distribution"]["2-5"], 2)

    def test_report_renders_lexical_evidence_summary(self):
        summary, _ = build_audit(
            [edge("merry", "merriment", [1], morpheme="ment")],
            [], set(), {"merry", "merriment"}, {"merry": {"adjective"}, "merriment": {"noun"}},
        )
        report = render_report(summary)
        self.assertIn("Top lexically supported components", report)
        self.assertIn("Unanchored words with exact OEWN POS match", report)

    def test_no_learner_or_production_approvals_are_created(self):
        summary, records = build_audit([edge("a", "b", [1])], [], set(), set())
        self.assertEqual(summary["policy"]["human_decisions_added"], 0)
        self.assertEqual(summary["policy"]["learner_facing_approvals_added"], 0)
        self.assertFalse(summary["policy"]["production_approved"])
        self.assertEqual(records[0]["anchor_status"], "unanchored")


if __name__ == "__main__":
    unittest.main()
