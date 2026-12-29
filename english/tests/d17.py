import unittest

from tests import load

number = load(17, "number")


class Day17(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(number("42"), 42)

    def test_suffix(self):
        self.assertIs(number("42px"), None)

    def test_wrong_type(self):
        with self.assertRaises(TypeError):
            number(None)

    def test_spaces_and_sign(self):
        self.assertEqual(number(" -7 "), -7)
