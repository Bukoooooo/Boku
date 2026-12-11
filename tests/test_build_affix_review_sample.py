import unittest

from scripts.build_affix_review_sample import build_sample


def edge(edge_id, source, target, affix_type, affix, status="lexically_supported_candidate",
         review_required=False, reasons=None, tier="T2_no_exact_oewn_pair_match"):
    return {
        "edge_id": edge_id,
        "source_node_id": source + "#noun",
        "target_node_id": target + "#noun",
        "source_lemma": source,
        "target_lemma": target,
        "source_pos": "noun",
        "target_pos": "noun",
        "morpheme_type": affix_type,
        "morpheme": affix,
        "morphynet_validation_status": status,
        "morphynet_validation_review_required": review_required,
        "morphynet_validation_review_reasons": reasons or [],
        "source_endpoint_resolution": "resolved_source_annotation",
        "target_endpoint_resolution": "resolved_source_annotation",
        "cross_source_review_tier": tier,
        "source_evidence": {"source_rows": [int(edge_id[1:])]},
        "human_decision": "pending",
        "production_approved": False,
    }


class AffixReviewSampleTests(unittest.TestCase):
    def test_selected_target_keeps_all_incoming_edges(self):
        rows = [
            edge("e1", "replay", "replayable", "suffix", "able"),
            edge("e2", "play", "replayable", "prefix", "re",
                 status="review_required", review_required=True,
                 reasons=["endpoint_pos_evidence_needs_review"]),
            edge("e3", "replayable", "replayableness", "suffix", "ness",
                 status="review_required", review_required=True,
                 reasons=["endpoint_lacks_external_lexical_support"]),
        ]
        payload = build_sample(rows, sample_per_stratum=20)
        selected = {item["target_lemma"]: item for item in payload["targets"]}
        self.assertIn("replayable", selected)
        self.assertEqual(set(selected["replayable"]["all_incoming_edge_ids"]), {"e1", "e2"})
        self.assertEqual(selected["replayable"]["target_node_ids"], ["replayable#noun"])
        selected_edges = [item for item in payload["incoming_edges"]
                          if item["edge"]["target_lemma"] == "replayable"]
        self.assertEqual(len(selected_edges), 2)
        self.assertTrue(all(item["in_pilot_affix_scope"] for item in selected_edges))
        self.assertFalse(payload["policy"]["production_approved"])
        self.assertEqual(
            [item["edge"]["source_evidence"]["source_rows"] for item in selected_edges],
            [[1], [2]],
        )

    def test_target_sampling_groups_all_pos_nodes_for_one_wordcard(self):
        pilot = edge("e1", "word", "sameword", "prefix", "un")
        other = edge("e2", "same", "sameword", "suffix", "ly")
        other["target_node_id"] = "sameword#verb"
        other["target_pos"] = "verb"
        payload = build_sample([pilot, other])
        profile = payload["targets"][0]
        self.assertEqual(profile["target_lemma"], "sameword")
        self.assertEqual(profile["target_node_ids"], ["sameword#noun", "sameword#verb"])
        self.assertEqual(profile["target_pos"], ["noun", "verb"])
        self.assertEqual(set(profile["all_incoming_edge_ids"]), {"e1", "e2"})
        self.assertEqual(payload["stats"]["candidate_target_node_count"], 2)
        self.assertEqual(payload["stats"]["sampled_target_node_count"], 2)

    def test_context_edge_pos_conflict_flags_the_wordcard_but_not_pilot_bucket(self):
        pilot = edge("e1", "word", "sameword", "prefix", "un")
        context = edge("e2", "same", "sameword", "suffix", "ly",
                       status="review_required", review_required=True,
                       reasons=["endpoint_pos_evidence_needs_review"])
        payload = build_sample([pilot, context])
        profile = payload["targets"][0]
        self.assertEqual(profile["primary_stratum"], "pos_or_morphology_conflict")
        self.assertEqual(profile["validation_bucket"], "clean_candidate")
        self.assertEqual(profile["validation_bucket_scope"], "pilot_affix_edges_only")

    def test_context_affix_creates_competing_segmentation_flag(self):
        pilot = edge("e1", "word", "sameword", "prefix", "un")
        context = edge("e2", "same", "sameword", "suffix", "ly")
        payload = build_sample([pilot, context])
        profile = payload["targets"][0]
        self.assertEqual(profile["primary_stratum"], "competing_affix_segmentations")
        self.assertEqual(profile["all_incoming_affixes"], ["prefix:un", "suffix:ly"])

    def test_clean_and_review_required_are_separate_buckets(self):
        rows = [
            edge("e1", "kind", "kindness", "suffix", "ness"),
            edge("e2", "unkind", "unkindness", "suffix", "ness",
                 status="review_required", review_required=True,
                 reasons=["endpoint_lacks_external_lexical_support"]),
        ]
        payload = build_sample(rows, sample_per_stratum=20)
        buckets = {(item["stratum"], item["validation_bucket"])
                   for item in payload["sampling"]["strata"]}
        self.assertIn(("lower_risk_comparison", "clean_candidate"), buckets)
        self.assertIn(("lower_risk_comparison", "review_required"), buckets)
        self.assertEqual(payload["stats"]["sampled_non_review_required_edge_count"], 1)
        self.assertEqual(payload["stats"]["sampled_review_required_edge_count"], 1)

    def test_multiple_parent_target_is_sampled_as_one_target(self):
        rows = [
            edge("e1", "kind", "kindness", "suffix", "ness"),
            edge("e2", "kindly", "kindness", "suffix", "ness"),
        ]
        payload = build_sample(rows)
        profile = payload["targets"][0]
        self.assertEqual(profile["primary_stratum"], "same_affix_multiple_parents")
        self.assertEqual(profile["pilot_parent_node_ids"], ["kind#noun", "kindly#noun"])
        self.assertEqual(payload["stats"]["sampled_target_count"], 1)
        self.assertEqual(payload["stats"]["sampled_incoming_edge_count"], 2)

    def test_unresolved_base_shape_reason_is_anomaly(self):
        row = edge("e1", "crticial", "uncritical", "prefix", "un",
                   status="review_required", review_required=True,
                   reasons=["prefix_relation_base_not_found_in_target"])
        payload = build_sample([row])
        self.assertEqual(payload["targets"][0]["primary_stratum"], "source_or_endpoint_anomaly")

    def test_source_anomaly_takes_precedence_and_is_flagged(self):
        row = edge("e1", "pre", "preword", "prefix", "pre",
                   status="review_required", review_required=True,
                   reasons=["endpoint_lacks_external_lexical_support"],
                   tier="T3_unresolved_lemma_or_pos")
        row["source_endpoint_resolution"] = "placeholder_node"
        payload = build_sample([row])
        self.assertEqual(payload["targets"][0]["primary_stratum"], "source_or_endpoint_anomaly")
        self.assertTrue(payload["targets"][0]["secondary_flags"]["source_or_endpoint_anomaly"])

    def test_sampling_is_stable_when_input_order_changes(self):
        rows = [
            edge(f"e{i}", f"base{i}", f"target{i}", "suffix", "ness")
            for i in range(1, 35)
        ]
        first = build_sample(rows, seed="fixed", sample_per_stratum=8)
        second = build_sample(list(reversed(rows)), seed="fixed", sample_per_stratum=8)
        self.assertEqual(first["sampling"], second["sampling"])
        self.assertEqual(first["targets"], second["targets"])

    def test_review_status_string_overrides_inconsistent_boolean(self):
        row = edge("e1", "un", "unword", "prefix", "un",
                   status="review_required", review_required=False)
        payload = build_sample([row])
        self.assertEqual(payload["targets"][0]["validation_bucket"], "review_required")
        self.assertEqual(payload["stats"]["sampled_pilot_review_required_edge_count"], 1)

    def test_duplicate_edge_ids_fail_closed(self):
        row = edge("e1", "kind", "kindness", "suffix", "ness")
        with self.assertRaisesRegex(ValueError, "duplicate edge_id"):
            build_sample([row, dict(row)])

    def test_non_pilot_incoming_edges_are_retained_for_context(self):
        rows = [
            edge("e1", "kind", "unkind", "prefix", "un"),
            edge("e2", "unkind", "unkindness", "suffix", "ness"),
            edge("e3", "un", "unkind", "prefix", "non"),
        ]
        payload = build_sample(rows)
        profile = next(item for item in payload["targets"]
                       if item["target_lemma"] == "unkind")
        self.assertIn("e3", profile["all_incoming_edge_ids"])
        retained = [item for item in payload["incoming_edges"]
                    if item["edge"]["edge_id"] == "e3"]
        self.assertEqual(len(retained), 1)
        self.assertFalse(retained[0]["in_pilot_affix_scope"])


if __name__ == "__main__":
    unittest.main()
