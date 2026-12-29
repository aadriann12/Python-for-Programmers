import unittest

from tests import load

positives = load(20, "positives")


class Day20(unittest.TestCase):
    def test_filter(self):
        self.assertEqual(list(positives([-1, 0, 2, 4])), [2, 4])

    def test_iterator(self):
        self.assertEqual(next(positives(iter([-2, 3]))), 3)

    def test_lazy(self):
        self.assertEqual(next(positives(int(x) for x in ["1", "failure"])), 1)

    def test_no_positives(self):
        self.assertEqual(list(positives([0, -2])), [])
