import unittest

from pruebas import cargar

Pedido = cargar(21, "Pedido")


class Dia21(unittest.TestCase):
    def test_total(self):
        self.assertEqual(Pedido(120, 3).total, 360)

    def test_igualdad(self):
        self.assertEqual(Pedido(1, 2), Pedido(1, 2))

    def test_congelado(self):
        with self.assertRaises(AttributeError):
            Pedido(1, 2).precio = 4

    def test_campos(self):
        from dataclasses import is_dataclass

        self.assertTrue(is_dataclass(Pedido))
        self.assertEqual(Pedido(precio=99, unidades=0).total, 0)
