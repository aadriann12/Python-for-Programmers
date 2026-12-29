import unittest

from pruebas import cargar

f = cargar(28, "decode")


class Test28(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f(200, '{"ok":true}') == {"ok": True})

    def test_2(self):
        self.assertTrue(f(204, "") is None)

    def test_3(self):
        with self.assertRaises(ValueError):
            f(404, "{}")
