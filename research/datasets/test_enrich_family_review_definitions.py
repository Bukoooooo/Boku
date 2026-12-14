import csv
import json
import tempfile
import unittest
from pathlib import Path

from enrich_family_review_definitions import enrich_shortlist, load_oewn_definitions


class FamilyReviewDefinitionEnrichmentTests(unittest.TestCase):
    def test_definitions_attach_to_candidate_and_actual_family_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oewn = root / "oewn"
            oewn.mkdir()
            (oewn / "noun.act.json").write_text(
                json.dumps({
                    "synset1": {
                        "partOfSpeech": "n",
                        "definition": ["a deed or action"],
                        "members": ["act%1:04:00::"],
                    },
                    "synset2": {
                        "partOfSpeech": "n",
                        "definition": ["the quality of being acceptable"],
                        "members": ["acceptability%1:07:00::"],
                    },
                }),
                encoding="utf-8",
            )
            (oewn / "verb.act.json").write_text(
                json.dumps({
                    "synset3": {
                        "partOfSpeech": "v",
                        "definition": ["perform an action"],
                        "members": ["act%2:36:00::"],
                    }
                }),
                encoding="utf-8",
            )
            definitions = load_oewn_definitions(oewn)
            self.assertEqual(len(definitions["act"]), 2)

            shortlist = root / "shortlist.csv"
            with shortlist.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=["family_base", "candidate_word", "oewn_pos_values"])
                writer.writeheader()
                writer.writerow({"family_base": "act", "candidate_word": "acceptability", "oewn_pos_values": "n"})
            crosscheck = root / "crosscheck.csv"
            with crosscheck.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "candidate_word", "known_anchor", "anchor_status",
                    "anchor_family_bases", "oewn_derivation_pair_match",
                ])
                writer.writeheader()
                writer.writerow({
                    "candidate_word": "acceptability", "known_anchor": "act",
                    "anchor_status": "curated_family_anchor",
                    "anchor_family_bases": "act",
                    "oewn_derivation_pair_match": "same_direction",
                })
            output, summary_path = root / "enriched.csv", root / "summary.json"
            summary = enrich_shortlist(shortlist, crosscheck, oewn, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["shortlist_rows_enriched"], 1)
            self.assertEqual(rows[0]["oewn_matched_anchor_words"], "act")
            self.assertIn("quality of being acceptable", rows[0]["oewn_candidate_definitions"])
            self.assertIn("a deed or action", rows[0]["oewn_matched_anchor_definitions"])
            self.assertFalse(summary["automatic_import"])


if __name__ == "__main__":
    unittest.main()
