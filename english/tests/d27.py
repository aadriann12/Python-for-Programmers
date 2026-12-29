import sqlite3
import unittest

from tests import load

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE transactions(customer TEXT, amount INTEGER)")
db.executemany(
    "INSERT INTO transactions VALUES (?, ?)",
    [("O'Neil", 10), ("O'Neil", -3), ("Luis", 5)],
)


def tearDownModule():
    db.close()


balance = load(27, "balance")


class Day27(unittest.TestCase):
    def test_quotes(self):
        self.assertEqual(balance(db, "O'Neil"), 7)

    def test_single_customer(self):
        self.assertEqual(balance(db, "Luis"), 5)

    def test_no_transactions(self):
        self.assertEqual(balance(db, "Eva"), 0)

    def test_keep_connection(self):
        balance(db, "Luis")
        self.assertEqual(db.execute("SELECT 1").fetchone(), (1,))
