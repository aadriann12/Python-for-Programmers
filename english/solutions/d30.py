def report(lines):
    import json

    totals = {}
    errors = 0
    for line in lines:
        try:
            order = json.loads(line)
        except ValueError:
            errors += 1
            continue
        match order:
            case {"customer": str(name), "amount": value} if (
                name.strip() and type(value) is int and value >= 0
            ):
                key = name.strip()
                totals[key] = totals.get(key, 0) + value
            case _:
                errors += 1
    return {"totals": totals, "errors": errors}
