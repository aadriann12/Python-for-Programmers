import unittest

from tests import load

compare = load(1, "compare")


class Day01(unittest.TestCase):
    def test_distinct_lists(self):
        self.assertEqual(compare([1], [1]), (True, False))

    def test_same_object(self):
        self.assertEqual(compare(None, None), (True, True))

    def test_mutable_alias(self):
        a = [1]
        self.assertEqual(compare(a, a), (True, True))
