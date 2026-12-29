import unittest

from tests import load

safe = load(28, "safe")


class Day28(unittest.TestCase):
    def test_invalid(self):
        self.assertIs(safe(int)("x"), None)

    def test_keyword(self):
        self.assertEqual(safe(int)("11", base=2), 3)

    def test_metadata(self):
        self.assertEqual(safe(len).__name__, "len")

    def test_propagate_type(self):
        with self.assertRaises(TypeError):
            safe(int)(None)

    def test_preserve_result(self):
        self.assertEqual(safe(sum)([1, 2], 3), 6)
