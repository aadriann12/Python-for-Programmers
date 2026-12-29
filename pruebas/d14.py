import unittest

from pruebas import cargar

ranking = cargar(14, "ranking")


class Dia14(unittest.TestCase):
    def test_desempate(self):
        self.assertEqual(
            ranking([("b", 2), ("a", 2), ("z", 3)]), [("z", 3), ("a", 2), ("b", 2)]
        )

    def test_conserva_entrada(self):
        pares = [("b", 1), ("a", 1)]
        ranking(pares)
        self.assertEqual(pares, [("b", 1), ("a", 1)])

    def test_negativos(self):
        self.assertEqual(ranking([("a", -2), ("z", 0)]), [("z", 0), ("a", -2)])
