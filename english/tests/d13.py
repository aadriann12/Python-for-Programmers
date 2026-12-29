import unittest

from tests import load

active_names = load(13, "active_names")


class Day13(unittest.TestCase):
    def test_missing_flag(self):
        self.assertEqual(
            active_names([{"name": "ANA", "active": True}, {"name": "Luis"}]), ["ana"]
        )

    def test_empty(self):
        self.assertEqual(active_names([]), [])

    def test_filter_and_order(self):
        users = [
            {"name": "Eva", "active": True},
            {"name": "Bob", "active": False},
            {"name": "Ada", "active": True},
        ]
        self.assertEqual(active_names(users), ["eva", "ada"])
