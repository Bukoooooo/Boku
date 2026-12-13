import tempfile
import unittest
from pathlib import Path
from research.datasets.safe_output_path import ensure_distinct_output_path, ensure_distinct_output_paths


class SafeOutputPathTests(unittest.TestCase):
    def test_distinct_path_allowed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.jsonl"
            source.write_text("{}\n", encoding="utf-8")
            self.assertEqual(ensure_distinct_output_path(root / "out.json", [source]),
                             (root / "out.json").resolve())

    def test_output_paths_must_be_distinct(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first = root / "first.json"
            second = root / "second.json"
            checked = ensure_distinct_output_paths([first, second], [])
            self.assertEqual(checked, [first.resolve(), second.resolve()])
            with self.assertRaises(ValueError):
                ensure_distinct_output_paths([first, first], [])

    def test_output_must_not_overwrite_protected_input(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "schema.json"
            source.write_text("{}\\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                ensure_distinct_output_paths([source, Path(directory) / "report.json"], [source])

    def test_exact_path_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.jsonl"
            source.write_text("{}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "resolve to a protected input"):
                ensure_distinct_output_path(source, [source])

    def test_symlink_alias_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.jsonl"
            source.write_text("{}\n", encoding="utf-8")
            alias = root / "alias.jsonl"
            try:
                alias.symlink_to(source)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are unavailable on this filesystem")
            with self.assertRaises(ValueError):
                ensure_distinct_output_path(alias, [source])

    def test_hard_link_alias_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.jsonl"
            source.write_text("{}\n", encoding="utf-8")
            alias = root / "alias.jsonl"
            try:
                alias.hardlink_to(source)
            except (OSError, NotImplementedError):
                self.skipTest("Hard links are unavailable on this filesystem")
            with self.assertRaisesRegex(ValueError, "refer to a protected input"):
                ensure_distinct_output_path(alias, [source])


if __name__ == "__main__":
    unittest.main()
