def decode(status, body):
    import json

    if status == 204:
        return None
    if status != 200:
        raise ValueError(status)
    return json.loads(body)
