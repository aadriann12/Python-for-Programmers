import unittest

from pruebas import cargar

idioma = cargar(8, "idioma")


class Dia08(unittest.TestCase):
    def test_ausente(self):
        self.assertEqual(idioma({}), "es")

    def test_nulo(self):
        self.assertIs(idioma({"lang": None}), None)

    def test_configurado(self):
        self.assertEqual(idioma({"lang": "it"}), "it")

    def test_texto_vacio(self):
        self.assertEqual(idioma({"lang": ""}), "")
