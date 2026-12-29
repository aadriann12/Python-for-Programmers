import unittest

from tests import load

rows = load(5, "rows")


class Day05(unittest.TestCase):
    def test_size(self):
        self.assertEqual(rows(3), [[], [], []])

    def test_distinct_rows(self):
        m = rows(2)
        self.assertIsNot(m[0], m[1])

    def test_independent_changes(self):
        m = rows(3)
        m[1].append(9)
        self.assertEqual(m, [[], [9], []])
