import unittest

from pruebas import cargar

numero = cargar(17, "numero")


class Dia17(unittest.TestCase):
    def test_entero(self):
        self.assertEqual(numero("42"), 42)

    def test_sufijo(self):
        self.assertIs(numero("42px"), None)

    def test_tipo_incorrecto(self):
        with self.assertRaises(TypeError):
            numero(None)

    def test_signo_y_espacios(self):
        self.assertEqual(numero(" -7 "), -7)
