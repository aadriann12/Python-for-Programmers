def ticket(texto):
    import re

    return bool(re.fullmatch(r"[A-Z]{2}-[0-9]{3}", texto))
