import unittest

from pruebas import cargar

proyecto = cargar(20, "proyecto")


class Dia20(unittest.TestCase):
    def test_nombre(self):
        self.assertEqual(proyecto('[project]\nname="curso"'), "curso")

    def test_sin_nombre(self):
        with self.assertRaises(KeyError):
            proyecto("[project]")

    def test_campos_homonimos(self):
        self.assertEqual(proyecto('name="raiz"\n[project]\nname="app"'), "app")
