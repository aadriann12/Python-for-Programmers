def event(text):
    import json

    match json.loads(text):
        case {"type": "signup", "name": str(name)}:
            return name
        case _:
            return None
