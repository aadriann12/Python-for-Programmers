import unittest

from tests import load

Order = load(21, "Order")


class Day21(unittest.TestCase):
    def test_total(self):
        self.assertEqual(Order(120, 3).total, 360)

    def test_equality(self):
        self.assertEqual(Order(1, 2), Order(1, 2))

    def test_frozen(self):
        with self.assertRaises(AttributeError):
            Order(1, 2).price = 4

    def test_fields(self):
        from dataclasses import is_dataclass

        self.assertTrue(is_dataclass(Order))
        self.assertEqual(Order(price=99, units=0).total, 0)
