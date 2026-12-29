import unittest

from pruebas import cargar

positivos = cargar(20, "positivos")


class Dia20(unittest.TestCase):
    def test_filtrado(self):
        self.assertEqual(list(positivos([-1, 0, 2, 4])), [2, 4])

    def test_iterador(self):
        self.assertEqual(next(positivos(iter([-2, 3]))), 3)

    def test_consumo_perezoso(self):
        self.assertEqual(next(positivos(int(x) for x in ["1", "fallo"])), 1)

    def test_sin_positivos(self):
        self.assertEqual(list(positivos([0, -2])), [])
