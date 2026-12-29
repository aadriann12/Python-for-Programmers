import unittest

from tests import load

is_id = load(15, "is_id")


class Day15(unittest.TestCase):
    def test_boolean(self):
        self.assertIs(is_id(True), False)

    def test_text(self):
        self.assertIs(is_id("1"), False)

    def test_positive(self):
        self.assertIs(is_id(2), True)

    def test_zero(self):
        self.assertIs(is_id(0), False)

    def test_negative(self):
        self.assertIs(is_id(-1), False)
