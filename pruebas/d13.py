import unittest

from pruebas import cargar

activos = cargar(13, "activos")


class Dia13(unittest.TestCase):
    def test_falta_marca(self):
        self.assertEqual(
            activos([{"nombre": "ANA", "activo": True}, {"nombre": "Luis"}]), ["ana"]
        )

    def test_sin_usuarios(self):
        self.assertEqual(activos([]), [])

    def test_orden_y_filtro(self):
        usuarios = [
            {"nombre": "Eva", "activo": True},
            {"nombre": "Bob", "activo": False},
            {"nombre": "Ada", "activo": True},
        ]
        self.assertEqual(activos(usuarios), ["eva", "ada"])
