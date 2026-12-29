import unittest

from pruebas import cargar

en_utc = cargar(16, "en_utc")


class Dia16(unittest.TestCase):
    def test_cambia_de_fecha(self):
        self.assertEqual(
            en_utc("2025-01-01T01:00:00+02:00"), "2024-12-31T23:00:00+00:00"
        )

    def test_sin_zona(self):
        with self.assertRaises(ValueError):
            en_utc("2025-01-01")

    def test_utc(self):
        self.assertEqual(en_utc("2025-01-01T10:00:00Z"), "2025-01-01T10:00:00+00:00")
