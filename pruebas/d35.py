import unittest

from pruebas import cargar

evento = cargar(35, "evento")


class Dia35(unittest.TestCase):
    def test_alta(self):
        self.assertEqual(evento('{"tipo":"alta","nombre":"Ana","id":1}'), "Ana")

    def test_tipo_incorrecto(self):
        self.assertIs(evento('{"tipo":"alta","nombre":3}'), None)

    def test_lista(self):
        self.assertIs(evento("[]"), None)

    def test_sintaxis(self):
        with self.assertRaises(ValueError):
            evento("{")

    def test_otro_evento(self):
        self.assertIsNone(evento('{"tipo":"baja","nombre":"Eva"}'))
