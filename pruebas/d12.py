import unittest

from pruebas import cargar

base = cargar(12, "base")


class Dia12(unittest.TestCase):
    def test_extension_doble(self):
        self.assertEqual(base("src/app.test.py"), "app.test")

    def test_oculto(self):
        self.assertEqual(base(".env"), ".env")

    def test_carpeta_con_punto(self):
        self.assertEqual(base("v.1/archivo"), "archivo")
