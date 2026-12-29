import unittest

from pruebas import cargar

faltan = cargar(7, "faltan")


class Dia07(unittest.TestCase):
    def test_orden_y_duplicados(self):
        self.assertEqual(faltan(["z", "a", "a"], []), ["a", "z"])

    def test_cubiertos(self):
        self.assertEqual(faltan(["x"], ["x", "y"]), [])

    def test_solapamiento(self):
        self.assertEqual(faltan(["a", "b", "c"], ["b", "d"]), ["a", "c"])
