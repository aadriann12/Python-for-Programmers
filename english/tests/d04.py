import unittest

from tests import load

mask = load(4, "mask")


class Day04(unittest.TestCase):
    def test_prefix(self):
        self.assertEqual(mask("abcde"), "***de")

    def test_single_character(self):
        self.assertEqual(mask("🐍"), "🐍")

    def test_empty(self):
        self.assertEqual(mask(""), "")

    def test_two_visible(self):
        self.assertEqual(mask("xy"), "xy")
