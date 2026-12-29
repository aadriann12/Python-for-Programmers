import unittest

from pruebas import cargar

f = cargar(22, "links")


class Test22(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f('<a href="/a">A</a><a href="/a">B</a>') == ["/a", "/a"])

    def test_2(self):
        self.assertTrue(f('<a>Hi</a><img href="b">') == [])

    def test_3(self):
        self.assertTrue(f('<A HREF="a"></A><a href=""></a>') == ["a"])
