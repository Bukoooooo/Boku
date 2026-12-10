import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.audit_open_english_wordnet_2025 import build


class OpenEnglishWordNetAuditTests(unittest.TestCase):
    def test_preserves_lexical_forms_sense_relations_and_synset_relations(self):
        xml = """<?xml version="1.0" encoding="UTF-8"?>
<LexicalResource>
  <Lexicon id="oewn" label="Open English WordNet 2025">
    <LexicalEntry id="act-n">
      <Lemma writtenForm="act" partOfSpeech="n"/>
      <Form writtenForm="acts"><Tag category="number">plural</Tag></Form>
      <Sense id="act-n-1" synset="syn-act"/>
    </LexicalEntry>
    <LexicalEntry id="action-n">
      <Lemma writtenForm="action" partOfSpeech="n"/>
      <Sense id="action-n-1" synset="syn-action">
        <SenseRelation relType="derivation" target="act-n-1"/>
      </Sense>
    </LexicalEntry>
    <Synset id="syn-act" partOfSpeech="n" ili="i123">
      <Definition>something done</Definition>
      <SynsetRelation relType="hypernym" target="syn-action"/>
    </Synset>
    <Synset id="syn-action" partOfSpeech="n" ili="i124">
      <Definition>the process of doing</Definition>
    </Synset>
  </Lexicon>
</LexicalResource>
"""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source.xml.gz"
            with gzip.open(source, "wt", encoding="utf-8") as stream:
                stream.write(xml)
            args = SimpleNamespace(
                input=source,
                entries_output=root / "entries.tsv.gz",
                synsets_output=root / "synsets.tsv.gz",
                sense_relations_output=root / "sense-relations.tsv.gz",
                synset_relations_output=root / "synset-relations.tsv.gz",
                summary=root / "summary.json",
                report=root / "report.md",
                source_commit="test-commit",
                source_sha256="test-sha256",
            )
            build(args)

            with gzip.open(args.entries_output, "rt", encoding="utf-8", newline="") as stream:
                entries = list(csv.DictReader(stream, delimiter="\t"))
            self.assertEqual(len(entries), 2)
            act = next(row for row in entries if row["lemma"] == "act")
            self.assertEqual(act["pos_code"], "n")
            self.assertEqual(json.loads(act["forms_json"])[0]["written_form"], "acts")
            self.assertEqual(json.loads(act["forms_json"])[0]["tags"][0]["text"], "plural")

            with gzip.open(args.sense_relations_output, "rt", encoding="utf-8", newline="") as stream:
                sense_relations = list(csv.DictReader(stream, delimiter="\t"))
            self.assertEqual(len(sense_relations), 1)
            relation = sense_relations[0]
            self.assertEqual(relation["source_lemma"], "action")
            self.assertEqual(relation["target_lemma"], "act")
            self.assertEqual(relation["relation_type"], "derivation")
            self.assertEqual(relation["relation_direction"], "source_to_target_as_encoded")
            self.assertEqual(relation["family_review_scope"], "candidate_family_evidence")
            self.assertEqual(relation["approved"], "false")

            with gzip.open(args.synset_relations_output, "rt", encoding="utf-8", newline="") as stream:
                synset_relations = list(csv.DictReader(stream, delimiter="\t"))
            self.assertEqual(len(synset_relations), 1)
            self.assertEqual(synset_relations[0]["relation_type"], "hypernym")
            self.assertEqual(synset_relations[0]["semantic_relation_only"], "true")
            self.assertEqual(synset_relations[0]["approved"], "false")

            summary = json.loads(args.summary.read_text(encoding="utf-8"))
            self.assertEqual(summary["stats"]["lexical_entries"], 2)
            self.assertEqual(summary["stats"]["synsets"], 2)
            self.assertEqual(summary["stats"]["sense_relations"], 1)
            self.assertEqual(summary["stats"]["synset_relations"], 1)
            self.assertEqual(summary["stats"]["total_relations"], 2)
            self.assertEqual(summary["stats"]["sense_relation_targets_unresolved"], 0)
            self.assertTrue(summary["policy"]["audit_only"])
            self.assertTrue(summary["policy"]["synset_relations_are_semantic_not_family_edges"])
            self.assertTrue(summary["policy"]["no_relations_are_approved_or_rejected"])


if __name__ == "__main__":
    unittest.main()
