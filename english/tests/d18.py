import unittest

from tests import load

ticket = load(18, "ticket")


class Day18(unittest.TestCase):
    def test_valid(self):
        self.assertIs(ticket("AB-123"), True)

    def test_unicode(self):
        self.assertIs(ticket("AB-１２３"), False)

    def test_prefix(self):
        self.assertIs(ticket("XAB-123"), False)

    def test_newline(self):
        self.assertIs(ticket("AB-000\n"), False)
