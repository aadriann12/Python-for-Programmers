import unittest

from tests import load

Batch = load(22, "Batch")


class Day22(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(list(Batch([])), [])

    def test_second_pass(self):
        batch = Batch(iter([1, 2]))
        self.assertEqual(list(batch), [1, 2])
        self.assertEqual(list(batch), [1, 2])

    def test_snapshot(self):
        data = [1]
        batch = Batch(data)
        data.append(2)
        self.assertEqual(list(batch), [1])
