import unittest

from tests import load

clock = load(3, "clock")


class Day03(unittest.TestCase):
    def test_before_origin(self):
        self.assertEqual(clock(-1), (-1, 1439))

    def test_next_day(self):
        self.assertEqual(clock(1441), (1, 1))

    def test_midnight(self):
        self.assertEqual(clock(-1440), (-1, 0))
