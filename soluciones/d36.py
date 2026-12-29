def saldo(db, cliente):
    sql = "SELECT COALESCE(SUM(importe), 0) FROM movimientos WHERE cliente = ?"
    return db.execute(sql, (cliente,)).fetchone()[0]
