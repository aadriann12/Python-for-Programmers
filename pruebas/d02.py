import unittest

from pruebas import cargar

limite = cargar(2, "limite")


class Dia02(unittest.TestCase):
    def test_ausencia(self):
        self.assertEqual(limite(None), 20)

    def test_cero(self):
        self.assertEqual(limite(0), 0)

    def test_entero(self):
        self.assertEqual(limite(3), 3)

    def test_positivo_configurado(self):
        self.assertEqual(limite(80), 80)
