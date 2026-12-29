import unittest

from pruebas import cargar

filas = cargar(5, "filas")


class Dia05(unittest.TestCase):
    def test_dimensiones(self):
        self.assertEqual(filas(3), [[], [], []])

    def test_filas_distintas(self):
        m = filas(2)
        self.assertIsNot(m[0], m[1])

    def test_mutacion_aislada(self):
        m = filas(3)
        m[1].append(9)
        self.assertEqual(m, [[], [9], []])
