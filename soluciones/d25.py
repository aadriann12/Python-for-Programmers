def factura(texto):
    import csv
    from decimal import Decimal
    from io import StringIO

    filas = csv.DictReader(StringIO(texto))
    return sum((Decimal(x["importe"]) for x in filas), Decimal(0))
