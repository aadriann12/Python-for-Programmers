import unittest

from pruebas import cargar

Lote = cargar(32, "Lote")


class Dia32(unittest.TestCase):
    def test_vacio(self):
        self.assertEqual(list(Lote([])), [])

    def test_segundo_recorrido(self):
        lote = Lote(iter([1, 2]))
        self.assertEqual(list(lote), [1, 2])
        self.assertEqual(list(lote), [1, 2])

    def test_instantanea(self):
        datos = [1]
        lote = Lote(datos)
        datos.append(2)
        self.assertEqual(list(lote), [1])
