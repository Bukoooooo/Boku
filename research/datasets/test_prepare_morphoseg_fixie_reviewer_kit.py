import tempfile, unittest, zipfile
from pathlib import Path
from research.datasets.prepare_morphoseg_fixie_reviewer_kit import extract_review_packet, write_guide, create_kit_zip

class ReviewerKitTests(unittest.TestCase):
    def test_extracts_only_expected_packet_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); source=root/"packet.zip"
            with zipfile.ZipFile(source,"w") as archive:
                for name in ("integrity-review.json","priority-2-review.json","priority-3-review.json","priority-4-review.json","role-review.json"):
                    archive.writestr("morphoseg-fixie-private-review/"+name,"{}")
            output=root/"packet"; extract_review_packet(source,output)
            self.assertEqual(sorted(p.name for p in output.iterdir()), sorted(["integrity-review.json","priority-2-review.json","priority-3-review.json","priority-4-review.json"]))
    def test_kit_contains_exactly_four_templates_and_guide(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); kit=root/"kit"; kit.mkdir()
            for name in ("P1-decisions-template.jsonl","P2-decisions-template.jsonl","P3-decisions-template.jsonl","P4-decisions-template.jsonl"):
                (kit/name).write_text('{"review_item_id":"opaque-id"}' + "\n",encoding="utf-8")
            write_guide(kit,"a"*64); target=root/"kit.zip"; names=create_kit_zip(kit,target)
            self.assertEqual(len(names),5)
            with zipfile.ZipFile(target) as archive:
                self.assertEqual(set(archive.namelist()),set(names))
                for name in archive.namelist():
                    self.assertNotIn("source_record_sha256",archive.read(name).decode("utf-8"))
    def test_missing_packet_tier_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); source=root/"partial.zip"
            with zipfile.ZipFile(source,"w") as archive:
                archive.writestr("morphoseg-fixie-private-review/integrity-review.json","{}")
            with self.assertRaises(ValueError): extract_review_packet(source,root/"out")

if __name__=="__main__": unittest.main()
