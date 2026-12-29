import unittest
from pathlib import Path

from pruebas import cargar

informe = cargar(30, "informe")


class Dia30(unittest.TestCase):
    def test_sin_pedidos(self):
        self.assertEqual(informe(iter([])), {"totales": {}, "errores": 0})

    def test_archivo_de_ejemplo(self):
        self.assertEqual(
            informe(
                iter(
                    (Path(__file__).resolve().parents[1] / "datos/pedidos.jsonl")
                    .read_text(encoding="utf-8")
                    .splitlines()
                )
            ),
            {"totales": {"Ana": 350, "Leo": 0}, "errores": 3},
        )

    def test_formatos_invalidos(self):
        self.assertEqual(
            informe(["", "null", '{"cliente":" ","importe":2}', "[]"]),
            {"totales": {}, "errores": 4},
        )

    def test_importes_invalidos(self):
        lineas = [
            '{"cliente":"X","importe":' + v + "}"
            for v in ("1.5", "false", "null", '"5"')
        ]
        self.assertEqual(informe(lineas), {"errores": 4, "totales": {}})
