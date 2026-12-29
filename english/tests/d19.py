import unittest
from pathlib import Path

from tests import load

count_lines = load(19, "count_lines")


class Day19(unittest.TestCase):
    def test_nonempty_lines(self):
        self.assertEqual(
            count_lines(Path(__file__).resolve().parents[1] / "data/notes.txt"), 2
        )

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            count_lines(Path(__file__).with_name("missing.txt"))

    def test_no_newline(self):
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as folder:
            path_parts = Path(folder) / "notes.txt"
            path_parts.write_text("   \n\t\nlast", encoding="utf-8")
            self.assertEqual(count_lines(path_parts), 1)
