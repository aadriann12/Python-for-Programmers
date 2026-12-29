import unittest

from pruebas import cargar

f = cargar(25, "records")


class Test25(unittest.TestCase):
    def test_1(self):
        self.assertTrue(f([("A", 0), ("B", None)]) == [{"zone": "A", "amount": 0}])

    def test_2(self):
        self.assertTrue(f([]) == [])

    def test_3(self):
        self.assertTrue(
            f([("B", 4), ("B", 2)])
            == [{"zone": "B", "amount": 4}, {"zone": "B", "amount": 2}]
        )
