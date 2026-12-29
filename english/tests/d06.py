import unittest

from tests import load

path_parts = load(6, "path_parts")


class Day06(unittest.TestCase):
    def test_directories(self):
        self.assertEqual(path_parts(["a", "b", "c"]), (["a", "b"], "c"))

    def test_file_only(self):
        self.assertEqual(path_parts(("x",)), ([], "x"))

    def test_tuple(self):
        self.assertEqual(path_parts(("a", "b")), (["a"], "b"))
