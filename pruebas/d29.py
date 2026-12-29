import unittest

from pruebas import cargar

f = cargar(29, "route")


class Test29(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f("GET", "/status") == (200, {"ok": True}))

    def test_2(self):
        self.assertTrue(f("GET", "/other") == (404, {}))

    def test_3(self):
        self.assertTrue(f("POST", "/status") == (405, {}))
