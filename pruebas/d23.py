import unittest

from pruebas import cargar

f = cargar(23, "in_venv")


class Test23(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f("/env", "/usr") is True)

    def test_2(self):
        self.assertTrue(f("/usr", "/usr") is False)

    def test_3(self):
        self.assertTrue(f("C:/v", "C:/Python") is True)
