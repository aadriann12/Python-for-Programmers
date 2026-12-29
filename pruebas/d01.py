import unittest

from pruebas import cargar

comparar = cargar(1, "comparar")


class Dia01(unittest.TestCase):
    def test_listas_distintas(self):
        self.assertEqual(comparar([1], [1]), (True, False))

    def test_mismo_objeto(self):
        self.assertEqual(comparar(None, None), (True, True))

    def test_alias_mutable(self):
        a = [1]
        self.assertEqual(comparar(a, a), (True, True))
