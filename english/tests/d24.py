import unittest

from tests import load

most_frequent = load(24, "most_frequent")


class Day24(unittest.TestCase):
    def test_tie(self):
        self.assertEqual(most_frequent(["b", "a", "a", "b"]), "b")

    def test_empty(self):
        self.assertIs(most_frequent([]), None)

    def test_characters(self):
        self.assertEqual(most_frequent("abb"), "b")

    def test_iterator(self):
        self.assertEqual(most_frequent(iter([2, 1, 1])), 1)
