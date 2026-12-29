import unittest

from tests import load

project_name = load(20, "project_name")


class Day20(unittest.TestCase):
    def test_name(self):
        self.assertEqual(project_name('[project]\nname="course"'), "course")

    def test_missing_name(self):
        with self.assertRaises(KeyError):
            project_name("[project]")

    def test_duplicate_names(self):
        self.assertEqual(project_name('name="root"\n[project]\nname="app"'), "app")
