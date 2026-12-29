import unittest

from pruebas import cargar

f = cargar(27, "active")


class Test27(unittest.TestCase):
    def test_1(self):
        from unittest.mock import Mock

        collection = Mock()
        collection.find.return_value = iter([{"name": "Ada"}, {"name": "Lin"}])
        empty = Mock()
        empty.find.return_value = iter([])
        self.assertTrue(f(collection) == ["Ada", "Lin"])

    def test_2(self):
        from unittest.mock import Mock

        collection = Mock()
        collection.find.return_value = iter([{"name": "Ada"}, {"name": "Lin"}])
        empty = Mock()
        empty.find.return_value = iter([])
        self.assertTrue(f(empty) == [])

    def test_3(self):
        from unittest.mock import Mock

        collection = Mock()
        collection.find.return_value = iter([{"name": "Ada"}, {"name": "Lin"}])
        empty = Mock()
        empty.find.return_value = iter([])
        self.assertTrue(
            f(collection) == ["Ada", "Lin"]
            and collection.find.call_args.args
            == ({"active": True}, {"name": 1, "_id": 0})
        )
