import unittest

from pruebas import cargar

valido = cargar(9, "valido")


class Dia09(unittest.TestCase):
    def test_primero(self):
        self.assertIs(valido(0, 1), True)

    def test_negativo(self):
        self.assertIs(valido(-1, 2), False)

    def test_longitud(self):
        self.assertIs(valido(2, 2), False)

    def test_coleccion_vacia(self):
        self.assertIs(valido(0, 0), False)
