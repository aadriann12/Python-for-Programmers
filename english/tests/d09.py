import unittest

from tests import load

valid = load(9, "valid")


class Day09(unittest.TestCase):
    def test_first(self):
        self.assertIs(valid(0, 1), True)

    def test_negative(self):
        self.assertIs(valid(-1, 2), False)

    def test_length(self):
        self.assertIs(valid(2, 2), False)

    def test_empty(self):
        self.assertIs(valid(0, 0), False)
