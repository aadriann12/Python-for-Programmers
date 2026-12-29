import unittest

from pruebas import cargar

ticket = cargar(18, "ticket")


class Dia18(unittest.TestCase):
    def test_codigo_correcto(self):
        self.assertIs(ticket("AB-123"), True)

    def test_unicode(self):
        self.assertIs(ticket("AB-１２３"), False)

    def test_prefijo_sobrante(self):
        self.assertIs(ticket("XAB-123"), False)

    def test_salto_final(self):
        self.assertIs(ticket("AB-000\n"), False)
