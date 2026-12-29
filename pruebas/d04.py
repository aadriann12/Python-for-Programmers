import unittest

from pruebas import cargar

ocultar = cargar(4, "ocultar")


class Dia04(unittest.TestCase):
    def test_prefijo(self):
        self.assertEqual(ocultar("abcde"), "***de")

    def test_un_caracter(self):
        self.assertEqual(ocultar("🐍"), "🐍")

    def test_vacio(self):
        self.assertEqual(ocultar(""), "")

    def test_dos_visibles(self):
        self.assertEqual(ocultar("xy"), "xy")
