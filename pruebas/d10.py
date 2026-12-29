import unittest

from pruebas import cargar

asociar = cargar(10, "asociar")


class Dia10(unittest.TestCase):
    def test_pares(self):
        self.assertEqual(asociar("ab", [1, 2]), {"a": 1, "b": 2})

    def test_faltan_valores(self):
        with self.assertRaises(ValueError):
            asociar("ab", [1])

    def test_sobran_valores(self):
        with self.assertRaises(ValueError):
            asociar(iter("a"), iter([1, 2]))
