import csv
import json
import tempfile
import unittest
from pathlib import Path

from extract_oewn_review_evidence import extract_evidence


class OEWNReviewEvidenceTests(unittest.TestCase):
    def test_extracts_candidate_anchor_and_family_base_senses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oewn = root / "oewn"
            oewn.mkdir()
            entries = {
                "active": {
                    "a": {
                        "sense": [{
                            "id": "active%3:00:00::",
                            "synset": "active.a.01",
                            "definition": "Being in a state of action.",
                            "examples": ["An active role."],
                            "derivation": ["act%1:04:00::"],
                        }]
                    }
                },
                "act": {
                    "n": {
                        "sense": [{
                            "id": "act%1:04:00::",
                            "synset": "act.n.01",
                            "definition": "Something done.",
                            "examples": [],
                            "derivation": ["active%3:00:00::"],
                        }]
                    }
                }
            }
            (oewn / "entries-a.json").write_text(json.dumps(entries), encoding="utf-8")
            (oewn / "adj.01.json").write_text(json.dumps({
                "active.a.01": {
                    "definition": ["Being in a state of action."],
                    "examples": ["An active role."],
                    "members": ["active"],
                    "partOfSpeech": "a",
                    "ili": "i12345",
                }
            }), encoding="utf-8")
            (oewn / "noun.01.json").write_text(json.dumps({
                "act.n.01": {
                    "definition": ["Something done."],
                    "examples": [],
                    "members": ["act"],
                    "partOfSpeech": "n",
                }
            }), encoding="utf-8")
            template = root / "template.csv"
            with template.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "source_kind", "candidate_words", "known_anchors", "curated_family_bases",
                ])
                writer.writeheader()
                writer.writerow({
                    "source_kind": "morphynet",
                    "candidate_words": "active",
                    "known_anchors": "act",
                    "curated_family_bases": "act",
                })
            output, summary_path = root / "evidence.csv", root / "summary.json"
            summary = extract_evidence(template, oewn, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                row = next(csv.DictReader(handle))
            candidate = json.loads(row["oewn_candidate_senses_json"])
            anchor = json.loads(row["oewn_anchor_senses_json"])
            family = json.loads(row["oewn_family_base_senses_json"])
            self.assertEqual(summary["review_rows_enriched"], 1)
            self.assertEqual(summary["unique_candidate_terms_with_oewn_entries"], 1)
            self.assertEqual(summary["candidate_sense_records"], 1)
            self.assertEqual(summary["sense_records_with_definitions"], 3)
            self.assertEqual(candidate[0]["definition"], "Being in a state of action.")
            self.assertEqual(anchor[0]["sense_id"], "act%1:04:00::")
            self.assertEqual(family[0]["synset"], "act.n.01")
            self.assertEqual(candidate[0]["derivation_targets"], ["act"])
            self.assertEqual(candidate[0]["examples"], ["An active role."])
            self.assertEqual(candidate[0]["synset_part_of_speech"], "a")
            self.assertEqual(candidate[0]["ili"], "i12345")
            self.assertFalse(summary["automatic_import"])


    def test_uses_synset_glosses_when_entry_sense_has_no_definition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            oewn = root / "oewn"
            oewn.mkdir()
            entries = {
                "active": {
                    "a": {
                        "sense": [{
                            "id": "active%3:00:00::",
                            "synset": "active.a.01",
                            "derivation": ["act%1:04:00::"],
                        }]
                    }
                }
            }
            (oewn / "entries-a.json").write_text(json.dumps(entries), encoding="utf-8")
            synsets = {
                "active.a.01": {
                    "partOfSpeech": "a",
                    "definition": [{"text": "Engaged in action; not passive."}],
                    "examples": [{"text": "An active participant."}],
                    "members": ["active%3:00:00::"],
                }
            }
            (oewn / "adj.1.json").write_text(json.dumps(synsets), encoding="utf-8")
            template = root / "template.csv"
            with template.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "source_kind", "candidate_words", "known_anchors", "curated_family_bases",
                ])
                writer.writeheader()
                writer.writerow({
                    "source_kind": "morphynet",
                    "candidate_words": "active",
                    "known_anchors": "act",
                    "curated_family_bases": "act",
                })
            output, summary_path = root / "evidence.csv", root / "summary.json"
            summary = extract_evidence(template, oewn, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                row = next(csv.DictReader(handle))
            candidate = json.loads(row["oewn_candidate_senses_json"])
            self.assertEqual(candidate[0]["definition"], "Engaged in action; not passive.")
            self.assertEqual(candidate[0]["definitions"], ["Engaged in action; not passive."])
            self.assertEqual(candidate[0]["examples"], ["An active participant."])
            self.assertEqual(summary["synset_files_inspected"], 1)
            self.assertEqual(summary["sense_records_with_definitions"], 1)
            self.assertEqual(summary["sense_records_with_examples"], 1)

if __name__ == "__main__":
    unittest.main()
