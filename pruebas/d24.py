import unittest

from pruebas import cargar

f = cargar(24, "summary")


class Test24(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f([1, 2, 9]) == (4, 2))

    def test_2(self):
        self.assertTrue(f([1, 4]) == (2.5, 2.5))

    def test_3(self):
        self.assertTrue(f([]) is None)
