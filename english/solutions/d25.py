def records(rows):
    return [{"zone": z, "amount": a} for z, a in rows if a is not None]
