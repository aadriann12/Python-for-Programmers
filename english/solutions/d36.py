def balance(db, customer):
    sql = "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE customer = ?"
    return db.execute(sql, (customer,)).fetchone()[0]
