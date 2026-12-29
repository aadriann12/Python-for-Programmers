import unittest

from tests import load

language = load(8, "language")


class Day08(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(language({}), "en")

    def test_null(self):
        self.assertIs(language({"lang": None}), None)

    def test_configured(self):
        self.assertEqual(language({"lang": "it"}), "it")

    def test_empty_text(self):
        self.assertEqual(language({"lang": ""}), "")
