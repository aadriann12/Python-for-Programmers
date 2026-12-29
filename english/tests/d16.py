import unittest

from tests import load

to_utc = load(16, "to_utc")


class Day16(unittest.TestCase):
    def test_date_change(self):
        self.assertEqual(
            to_utc("2025-01-01T01:00:00+02:00"), "2024-12-31T23:00:00+00:00"
        )

    def test_missing_zone(self):
        with self.assertRaises(ValueError):
            to_utc("2025-01-01")

    def test_utc(self):
        self.assertEqual(to_utc("2025-01-01T10:00:00Z"), "2025-01-01T10:00:00+00:00")
