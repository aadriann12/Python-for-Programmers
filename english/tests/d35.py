import unittest

from tests import load

event = load(35, "event")


class Day35(unittest.TestCase):
    def test_signup(self):
        self.assertEqual(event('{"type":"signup","name":"Ana","id":1}'), "Ana")

    def test_wrong_type(self):
        self.assertIs(event('{"type":"signup","name":3}'), None)

    def test_list(self):
        self.assertIs(event("[]"), None)

    def test_syntax(self):
        with self.assertRaises(ValueError):
            event("{")

    def test_other_event(self):
        self.assertIsNone(event('{"type":"remove","name":"Eva"}'))
