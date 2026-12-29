import unittest

from pruebas import cargar

f = cargar(26, "page")


class Test26(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f("Ada") == "<h1>Ada</h1>")

    def test_2(self):
        self.assertTrue(f("<b>") == "<h1>&lt;b&gt;</h1>")

    def test_3(self):
        self.assertTrue(f("A & B") == "<h1>A &amp; B</h1>")
