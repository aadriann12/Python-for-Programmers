import sqlite3
import unittest

from pruebas import cargar

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE movimientos(cliente TEXT, importe INTEGER)")
db.executemany(
    "INSERT INTO movimientos VALUES (?, ?)",
    [("O'Neil", 10), ("O'Neil", -3), ("Luis", 5)],
)


def tearDownModule():
    db.close()


saldo = cargar(36, "saldo")


class Dia36(unittest.TestCase):
    def test_comillas(self):
        self.assertEqual(saldo(db, "O'Neil"), 7)

    def test_cliente_unico(self):
        self.assertEqual(saldo(db, "Luis"), 5)

    def test_sin_movimientos(self):
        self.assertEqual(saldo(db, "Eva"), 0)

    def test_conserva_conexion(self):
        saldo(db, "Luis")
        self.assertEqual(db.execute("SELECT 1").fetchone(), (1,))
