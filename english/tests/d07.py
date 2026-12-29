import unittest

from tests import load

missing = load(7, "missing")


class Day07(unittest.TestCase):
    def test_order_and_duplicates(self):
        self.assertEqual(missing(["z", "a", "a"], []), ["a", "z"])

    def test_covered(self):
        self.assertEqual(missing(["x"], ["x", "y"]), [])

    def test_overlap(self):
        self.assertEqual(missing(["a", "b", "c"], ["b", "d"]), ["a", "c"])
