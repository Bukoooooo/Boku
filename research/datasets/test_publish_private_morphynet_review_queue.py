import tempfile
import unittest
from pathlib import Path
from research.datasets.publish_private_morphynet_review_queue import FILES, build_private_zip
import zipfile
import io

class PrivateMorphyNetQueuePublicationTests(unittest.TestCase):
    def test_zip_contains_exact_expected_review_materials(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("fixture:" + relative, encoding="utf-8")
            payload = build_private_zip(root)
            with zipfile.ZipFile(io.BytesIO(payload)) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(FILES))
                for relative in FILES:
                    self.assertEqual(archive.read(relative).decode("utf-8"), "fixture:" + relative)

    def test_archive_is_deterministic_for_identical_review_materials(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in FILES:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("same:" + relative, encoding="utf-8")
            self.assertEqual(build_private_zip(root), build_private_zip(root))

    def test_missing_review_material_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                build_private_zip(Path(tmp))

if __name__ == "__main__":
    unittest.main()
