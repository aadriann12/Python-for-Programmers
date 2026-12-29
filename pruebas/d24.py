import unittest

from pruebas import cargar

frecuente = cargar(24, "frecuente")


class Dia24(unittest.TestCase):
    def test_empate(self):
        self.assertEqual(frecuente(["b", "a", "a", "b"]), "b")

    def test_vacio(self):
        self.assertIs(frecuente([]), None)

    def test_caracteres(self):
        self.assertEqual(frecuente("abb"), "b")

    def test_iterador(self):
        self.assertEqual(frecuente(iter([2, 1, 1])), 1)
