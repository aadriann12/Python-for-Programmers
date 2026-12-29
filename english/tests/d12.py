import unittest

from tests import load

stem = load(12, "stem")


class Day12(unittest.TestCase):
    def test_two_extensions(self):
        self.assertEqual(stem("src/app.test.py"), "app.test")

    def test_hidden(self):
        self.assertEqual(stem(".env"), ".env")

    def test_dotted_folder(self):
        self.assertEqual(stem("v.1/file"), "file")
