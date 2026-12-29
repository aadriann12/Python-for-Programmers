import unittest

from tests import load

ranking = load(14, "ranking")


class Day14(unittest.TestCase):
    def test_tie(self):
        self.assertEqual(
            ranking([("b", 2), ("a", 2), ("z", 3)]), [("z", 3), ("a", 2), ("b", 2)]
        )

    def test_preserve_input(self):
        pairs = [("b", 1), ("a", 1)]
        ranking(pairs)
        self.assertEqual(pairs, [("b", 1), ("a", 1)])

    def test_negatives(self):
        self.assertEqual(ranking([("a", -2), ("z", 0)]), [("z", 0), ("a", -2)])
