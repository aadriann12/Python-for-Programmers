def evento(texto):
    import json

    match json.loads(texto):
        case {"tipo": "alta", "nombre": str(nombre)}:
            return nombre
        case _:
            return None
