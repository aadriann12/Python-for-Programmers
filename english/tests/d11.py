import unittest

from tests import load

record = load(11, "record")


class Day11(unittest.TestCase):
    def test_initial(self):
        self.assertEqual(record(1), [1])

    def test_second_call(self):
        self.assertEqual(record(2), [2])

    def test_preserve_history(self):
        h = []
        self.assertIs(record(3, history=h), h)
        self.assertEqual(h, [3])

    def test_keyword_only(self):
        with self.assertRaises(TypeError):
            record(1, [])

    def test_independent_calls(self):
        first = record("a")
        second = record("b")
        self.assertIsNot(first, second)
        self.assertEqual(first, ["a"])
