import unittest

from pruebas import cargar

seguro = cargar(28, "seguro")


class Dia28(unittest.TestCase):
    def test_valor_invalido(self):
        self.assertIs(seguro(int)("x"), None)

    def test_por_nombre(self):
        self.assertEqual(seguro(int)("11", base=2), 3)

    def test_metadatos(self):
        self.assertEqual(seguro(len).__name__, "len")

    def test_propaga_tipo(self):
        with self.assertRaises(TypeError):
            seguro(int)(None)

    def test_conserva_resultado(self):
        self.assertEqual(seguro(sum)([1, 2], 3), 6)
