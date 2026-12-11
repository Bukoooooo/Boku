import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.build_linguabase_anchor_pair_review_sample import build


class LinguabaseAnchorPairReviewSampleTests(unittest.TestCase):
    fields = [
        "endpoint_a_casefold", "endpoint_b_casefold", "membership_rows",
        "source_row_ids", "source_membership_refs", "source_membership_records_json",
        "core_membership_rows", "full_membership_rows", "active_morphynet_rows",
        "quarantined_morphynet_rows", "morphynet_evidence_status",
        "boku_both_endpoint_rows", "boku_one_endpoint_rows", "boku_no_endpoint_rows",
        "multiword_endpoint_rows", "affix_like_endpoint_rows",
        "directionality", "relation_semantics", "human_decision", "approved",
        "oewn_exact_derivation_rows", "oewn_exact_pertainym_rows",
        "oewn_exact_participle_rows", "oewn_exact_other_sense_relation_rows",
        "oewn_derivation_a_to_b_rows", "oewn_derivation_b_to_a_rows",
        "oewn_exact_relation_source_sense_pairs", "oewn_exact_relation_evidence_status",
        "oewn_evidence_decision", "oewn_evidence_approved",
    ]

    def row(self, a, b, *, both=0, one=0, none=0, active=0, quarantined=0,
            evidence="no_morphynet_pair_match", multiword=0, affix=0, row_id="row",
            oewn_derivation=0, oewn_pertainym=0, oewn_participle=0, oewn_other=0,
            oewn_a_to_b=0, oewn_b_to_a=0, oewn_sense_pairs=""):
        endpoint_a, endpoint_b = sorted((a.casefold(), b.casefold()))
        return {
            "endpoint_a_casefold": endpoint_a,
            "endpoint_b_casefold": endpoint_b,
            "membership_rows": "1",
            "source_row_ids": row_id,
            "source_membership_refs": row_id + ":1",
            "source_membership_records_json": json.dumps([{
                "source_row_id": row_id, "relative_position": 1,
                "headword": a, "relative": b, "source_tier": "core",
            }]),
            "core_membership_rows": "1",
            "full_membership_rows": "0",
            "active_morphynet_rows": str(active),
            "quarantined_morphynet_rows": str(quarantined),
            "morphynet_evidence_status": evidence,
            "boku_both_endpoint_rows": str(both),
            "boku_one_endpoint_rows": str(one),
            "boku_no_endpoint_rows": str(none),
            "multiword_endpoint_rows": str(multiword),
            "affix_like_endpoint_rows": str(affix),
            "directionality": "undirected",
            "relation_semantics": "morphological_or_etymological_kin_unspecified",
            "human_decision": "pending",
            "approved": "false",
            "oewn_exact_derivation_rows": str(oewn_derivation),
            "oewn_exact_pertainym_rows": str(oewn_pertainym),
            "oewn_exact_participle_rows": str(oewn_participle),
            "oewn_exact_other_sense_relation_rows": str(oewn_other),
            "oewn_derivation_a_to_b_rows": str(oewn_a_to_b),
            "oewn_derivation_b_to_a_rows": str(oewn_b_to_a),
            "oewn_exact_relation_source_sense_pairs": oewn_sense_pairs,
            "oewn_exact_relation_evidence_status": (
                "exact_oewn_sense_relation_match"
                if any((oewn_derivation, oewn_pertainym, oewn_participle, oewn_other))
                else "no_exact_oewn_sense_relation_match"
            ),
            "oewn_evidence_decision": "pending",
            "oewn_evidence_approved": "false",
        }

    def write_input(self, path, rows):
        with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=self.fields, delimiter="\t")
            writer.writeheader()
            writer.writerows(rows)

    def write_graph(self, path, edges=None):
        path.write_text(json.dumps({"edges": edges or []}), encoding="utf-8")

    def graph_edge(self, source, target, source_pos, target_pos, partition="connected"):
        return {
            "edge_id": f"edge:{source}:{target}",
            "source_lemma": source,
            "source_pos": source_pos,
            "source_pos_original": source_pos,
            "source_pos_resolution": "source_annotation",
            "target_lemma": target,
            "target_pos": target_pos,
            "target_pos_original": target_pos,
            "target_pos_resolution": "source_annotation",
            "relation_kind": "derivation",
            "morpheme_type": "suffix",
            "morpheme": "test",
            "partition_status": partition,
            "partition_reason": None if partition == "connected" else "test quarantine",
            "review_status": "candidate",
            "validation": {"status": "review_required", "review_reasons": ["test review"]},
            "source_evidence": {
                "dataset": "MorphyNet fixture",
                "source_name": "MorphyNet fixture",
                "license": "CC BY-SA 3.0",
                "source_url": "https://example.org/morphynet",
                "source_sha256": "a" * 64,
                "source_rows": [1],
            },
            "approved": False,
        }

    def run_build(self, root, rows, suffix, sample_per_stratum=1, graph_edges=None):
        source = root / f"input-{suffix}.tsv.gz"
        graph = root / f"graph-{suffix}.json"
        output = root / f"output-{suffix}.tsv.gz"
        summary = root / f"summary-{suffix}.json"
        report = root / f"report-{suffix}.md"
        self.write_input(source, rows)
        self.write_graph(graph, graph_edges)
        build(SimpleNamespace(
            input=source, graph=graph, output=output, summary=summary, report=report,
            seed="fixed-test-seed", sample_per_stratum=sample_per_stratum,
        ))
        with gzip.open(output, "rt", encoding="utf-8", newline="") as stream:
            selected = list(csv.DictReader(stream, delimiter="\t"))
        return selected, json.loads(summary.read_text(encoding="utf-8")), report.read_text(encoding="utf-8")

    def test_samples_only_word_level_p1_p2_pairs_and_preserves_provenance(self):
        rows = [
            self.row("alpha", "beta", both=1, active=1,
                     evidence="active_morphynet_pair_corroboration", row_id="p1-active",
                     oewn_derivation=1, oewn_a_to_b=1, oewn_sense_pairs="s1>s2"),
            self.row("gamma", "delta", both=1,
                     evidence="no_morphynet_pair_match", row_id="p1-none"),
            self.row("epsilon", "zeta", one=1, active=1,
                     evidence="active_morphynet_pair_corroboration", row_id="p2-active",
                     oewn_pertainym=1, oewn_sense_pairs="s3>s4"),
            self.row("eta", "theta", one=1, active=1, quarantined=1,
                     evidence="mixed_active_and_quarantined_morphynet_evidence", row_id="p2-mixed",
                     oewn_derivation=2, oewn_a_to_b=1, oewn_b_to_a=1,
                     oewn_sense_pairs="s5>s6|s6>s5"),
            self.row("iota", "kappa", one=1,
                     evidence="no_morphynet_pair_match", row_id="p3"),
            self.row("lambda", "mu", none=1, active=1,
                     evidence="active_morphynet_pair_corroboration", row_id="p4"),
            self.row("multi word", "nu", both=1, active=1,
                     evidence="active_morphynet_pair_corroboration", multiword=1, row_id="multi"),
            self.row("omicron", "suffix-like", both=1, active=1,
                     evidence="active_morphynet_pair_corroboration", affix=1, row_id="affix"),
            self.row("xi", "xi", both=1, evidence="no_morphynet_pair_match", row_id="self"),
            self.row("upsilon", "upsilon", none=1, row_id="self-non-p1-p2"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            selected, summary, report = self.run_build(
                Path(directory), rows, "sample",
                graph_edges=[
                    self.graph_edge("alpha", "beta", "noun", "adjective"),
                    self.graph_edge("epsilon", "zeta", "verb", "noun"),
                    self.graph_edge("eta", "theta", "noun", "verb", "connected"),
                    self.graph_edge("theta", "eta", "verb", "noun", "cross_cluster_review"),
                ],
            )
        self.assertEqual(len(selected), 4)
        self.assertEqual({row["review_tier"] for row in selected}, {
            "P1_both_endpoints_in_boku",
            "P2_one_boku_endpoint_active_morphynet",
        })
        self.assertEqual({row["review_stratum"] for row in selected}, {
            "P1_both_endpoints_in_boku__active_morphynet_pair_corroboration",
            "P1_both_endpoints_in_boku__no_morphynet_pair_match",
            "P2_one_boku_endpoint_active_morphynet__active_morphynet_pair_corroboration",
            "P2_one_boku_endpoint_active_morphynet__mixed_active_and_quarantined_morphynet_evidence",
        })
        self.assertTrue(all(row["review_status"] == "pending_human_review" for row in selected))
        self.assertTrue(all(row["human_decision"] == "pending" for row in selected))
        self.assertTrue(all(row["approved"] == "false" for row in selected))
        self.assertTrue(all(row["source_membership_records_json"] for row in selected))
        by_pair = {(row["endpoint_a_casefold"], row["endpoint_b_casefold"]): row for row in selected}
        alpha_edges = json.loads(by_pair[("alpha", "beta")]["morphynet_edge_records_json"])
        self.assertEqual(len(alpha_edges), 1)
        self.assertEqual(alpha_edges[0]["source_pos"], "noun")
        self.assertEqual(alpha_edges[0]["target_pos"], "adjective")
        self.assertEqual(alpha_edges[0]["partition_status"], "connected")
        self.assertEqual(alpha_edges[0]["source_dataset"], "MorphyNet fixture")
        self.assertEqual(alpha_edges[0]["source_name"], "MorphyNet fixture")
        self.assertEqual(alpha_edges[0]["source_license"], "CC BY-SA 3.0")
        self.assertEqual(alpha_edges[0]["source_rows"], [1])
        self.assertFalse(alpha_edges[0]["approved"])
        gamma_edges = json.loads(by_pair[("delta", "gamma")]["morphynet_edge_records_json"])
        self.assertEqual(gamma_edges, [])
        eta_edges = json.loads(by_pair[("eta", "theta")]["morphynet_edge_records_json"])
        self.assertEqual(len(eta_edges), 2)
        self.assertEqual(by_pair[("eta", "theta")]["morphynet_graph_connected_edge_count"], "1")
        self.assertEqual(by_pair[("eta", "theta")]["morphynet_graph_nonconnected_edge_count"], "1")
        self.assertTrue(all(row["morphynet_graph_evidence_consistency"] == "consistent" for row in selected))
        self.assertEqual(summary["stats"]["multiword_p1_p2_pairs_excluded"], 1)
        self.assertEqual(summary["stats"]["affix_like_p1_p2_pairs_excluded"], 1)
        self.assertEqual(summary["stats"]["non_p1_p2_pairs_excluded"], 3)
        self.assertEqual(summary["stats"]["self_membership_pairs_excluded"], 1)
        self.assertTrue(summary["policy"]["self_membership_pairs_excluded_from_sample"])
        self.assertTrue(summary["policy"]["self_memberships_remain_in_full_queue"])
        self.assertEqual(summary["stats"]["human_approvals"], 0)
        self.assertEqual(len(summary["source"]["sha256"]), 64)
        self.assertEqual(len(summary["graph"]["sha256"]), 64)
        self.assertEqual(summary["graph"]["total_graph_edge_count"], 4)
        self.assertEqual(summary["graph"]["selected_pairs_with_morphynet_edges"], 3)
        self.assertEqual(summary["graph"]["selected_pairs_without_morphynet_edges"], 1)
        self.assertEqual(summary["graph"]["selected_pair_status_consistency_mismatches"], 0)
        self.assertEqual(summary["oewn"]["selected_pairs_with_exact_relation"], 3)
        self.assertEqual(summary["oewn"]["selected_pairs_with_derivation"], 2)
        self.assertEqual(summary["oewn"]["selected_pairs_with_pertainym"], 1)
        self.assertEqual(summary["oewn"]["selected_pairs_with_derivation_both_directions"], 1)
        self.assertEqual(summary["source"]["input_unique_pair_count"], 10)
        self.assertIn("not an approved family graph", report)

    def test_sampling_is_deterministic_across_input_order(self):
        rows = [
            self.row(f"left{i}", f"right{i}", both=1,
                     evidence="no_morphynet_pair_match", row_id=f"row-{i}")
            for i in range(5)
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, _, _ = self.run_build(root, rows, "first", sample_per_stratum=2)
            second, _, _ = self.run_build(root, list(reversed(rows)), "second", sample_per_stratum=2)
        pairs_a = [(row["endpoint_a_casefold"], row["endpoint_b_casefold"]) for row in first]
        pairs_b = [(row["endpoint_a_casefold"], row["endpoint_b_casefold"]) for row in second]
        self.assertEqual(pairs_a, pairs_b)

    def test_duplicate_pair_is_rejected(self):
        row = self.row("alpha", "beta", both=1, evidence="no_morphynet_pair_match")
        duplicate = dict(row, endpoint_a_casefold="BETA", endpoint_b_casefold="ALPHA")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            self.write_input(source, [row, duplicate])
            graph = root / "graph.json"
            self.write_graph(graph)
            with self.assertRaisesRegex(ValueError, "Duplicate undirected pair"):
                build(SimpleNamespace(
                    input=source, graph=graph, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))


    def test_morphynet_evidence_status_must_match_counts(self):
        row = self.row("alpha", "beta", both=1, active=1,
                       evidence="no_morphynet_pair_match")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            self.write_input(source, [row])
            graph = root / "graph.json"
            self.write_graph(graph)
            with self.assertRaisesRegex(ValueError, "status/count mismatch"):
                build(SimpleNamespace(
                    input=source, graph=graph, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))



    def test_oewn_sense_pair_provenance_must_match_relation_counts(self):
        row = self.row("alpha", "beta", both=1, evidence="no_morphynet_pair_match",
                       oewn_derivation=1, oewn_a_to_b=1, oewn_sense_pairs="")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            graph = root / "graph.json"
            self.write_input(source, [row])
            self.write_graph(graph)
            with self.assertRaisesRegex(ValueError, "OEWN sense-pair provenance count"):
                build(SimpleNamespace(
                    input=source, graph=graph, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))

    def test_non_pending_oewn_decision_is_rejected(self):
        row = self.row("alpha", "beta", both=1, evidence="no_morphynet_pair_match")
        row["oewn_evidence_approved"] = "true"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            graph = root / "graph.json"
            self.write_input(source, [row])
            self.write_graph(graph)
            with self.assertRaisesRegex(ValueError, "non-pending OEWN decision"):
                build(SimpleNamespace(
                    input=source, graph=graph, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))

    def test_non_pending_or_directional_input_is_rejected(self):
        row = self.row("alpha", "beta", both=1, evidence="no_morphynet_pair_match")
        row["approved"] = "true"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.tsv.gz"
            self.write_input(source, [row])
            graph = root / "graph.json"
            self.write_graph(graph)
            with self.assertRaisesRegex(ValueError, "non-pending decision"):
                build(SimpleNamespace(
                    input=source, graph=graph, output=root / "out.tsv.gz",
                    summary=root / "summary.json", report=root / "report.md",
                    seed="seed", sample_per_stratum=1,
                ))


if __name__ == "__main__":
    unittest.main()
