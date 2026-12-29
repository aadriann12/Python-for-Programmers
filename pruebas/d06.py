import unittest

from pruebas import cargar

ruta = cargar(6, "ruta")


class Dia06(unittest.TestCase):
    def test_directorios(self):
        self.assertEqual(ruta(["a", "b", "c"]), (["a", "b"], "c"))

    def test_solo_archivo(self):
        self.assertEqual(ruta(("x",)), ([], "x"))

    def test_tupla_de_entrada(self):
        self.assertEqual(ruta(("a", "b")), (["a"], "b"))
