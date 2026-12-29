import unittest
from decimal import Decimal

from tests import load

invoice = load(25, "invoice")


class Day25(unittest.TestCase):
    def test_commas_and_decimals(self):
        self.assertEqual(invoice('name,amount\n"a,b",0.1\nc,0.2'), Decimal("0.3"))

    def test_empty(self):
        self.assertIsInstance(invoice("amount"), Decimal)
        self.assertEqual(invoice("amount"), Decimal(0))

    def test_decimal_type(self):
        self.assertIsInstance(invoice("amount\n2.00"), Decimal)
