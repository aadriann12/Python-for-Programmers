import unittest
from decimal import Decimal

from pruebas import cargar

factura = cargar(34, "factura")


class Dia34(unittest.TestCase):
    def test_comas_y_decimales(self):
        self.assertEqual(factura('nombre,importe\n"a,b",0.1\nc,0.2'), Decimal("0.3"))

    def test_sin_filas(self):
        self.assertIsInstance(factura("importe"), Decimal)
        self.assertEqual(factura("importe"), Decimal(0))

    def test_tipo_decimal(self):
        self.assertIsInstance(factura("importe\n2.00"), Decimal)
