import unittest

from pruebas import cargar

anotar = cargar(11, "anotar")


class Dia11(unittest.TestCase):
    def test_inicial(self):
        self.assertEqual(anotar(1), [1])

    def test_segunda_llamada(self):
        self.assertEqual(anotar(2), [2])

    def test_conserva_historial(self):
        h = []
        self.assertIs(anotar(3, historial=h), h)
        self.assertEqual(h, [3])

    def test_solo_por_nombre(self):
        with self.assertRaises(TypeError):
            anotar(1, [])

    def test_llamadas_independientes(self):
        primera = anotar("a")
        segunda = anotar("b")
        self.assertIsNot(primera, segunda)
        self.assertEqual(primera, ["a"])
