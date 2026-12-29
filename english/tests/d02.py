import unittest

from tests import load

limit = load(2, "limit")


class Day02(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(limit(None), 20)

    def test_zero(self):
        self.assertEqual(limit(0), 0)

    def test_integer(self):
        self.assertEqual(limit(3), 3)

    def test_configured(self):
        self.assertEqual(limit(80), 80)
