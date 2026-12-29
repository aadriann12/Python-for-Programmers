import unittest

from pruebas import cargar

reloj = cargar(3, "reloj")


class Dia03(unittest.TestCase):
    def test_antes_del_origen(self):
        self.assertEqual(reloj(-1), (-1, 1439))

    def test_dia_siguiente(self):
        self.assertEqual(reloj(1441), (1, 1))

    def test_medianoche(self):
        self.assertEqual(reloj(-1440), (-1, 0))
