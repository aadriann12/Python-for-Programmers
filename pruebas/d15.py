import unittest

from pruebas import cargar

es_id = cargar(15, "es_id")


class Dia15(unittest.TestCase):
    def test_booleano(self):
        self.assertIs(es_id(True), False)

    def test_texto(self):
        self.assertIs(es_id("1"), False)

    def test_positivo(self):
        self.assertIs(es_id(2), True)

    def test_cero(self):
        self.assertIs(es_id(0), False)

    def test_negativo(self):
        self.assertIs(es_id(-1), False)
