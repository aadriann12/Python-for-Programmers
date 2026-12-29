def invoice(text):
    import csv
    from decimal import Decimal
    from io import StringIO

    rows = csv.DictReader(StringIO(text))
    return sum((Decimal(x["amount"]) for x in rows), Decimal(0))
