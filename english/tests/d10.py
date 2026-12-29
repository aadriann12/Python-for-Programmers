import unittest

from tests import load

pair = load(10, "pair")


class Day10(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(pair("ab", [1, 2]), {"a": 1, "b": 2})

    def test_missing_values(self):
        with self.assertRaises(ValueError):
            pair("ab", [1])

    def test_extra_values(self):
        with self.assertRaises(ValueError):
            pair(iter("a"), iter([1, 2]))
