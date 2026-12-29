import unittest
from pathlib import Path

from pruebas import cargar

contar = cargar(19, "contar")


class Dia19(unittest.TestCase):
    def test_lineas_utiles(self):
        self.assertEqual(
            contar(Path(__file__).resolve().parents[1] / "datos/notas.txt"), 2
        )

    def test_archivo_ausente(self):
        with self.assertRaises(FileNotFoundError):
            contar(Path(__file__).with_name("ausente.txt"))

    def test_sin_salto_final(self):
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "notas.txt"
            ruta.write_text("   \n\t\núltima", encoding="utf-8")
            self.assertEqual(contar(ruta), 1)
