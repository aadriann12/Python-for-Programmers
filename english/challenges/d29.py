"""Return a status and dictionary pair. GET /status returns 200 and {"ok": True}. Use 404 for an unknown path and 405 for an unsupported method, both with empty dictionaries."""


def route(method, path):
    raise NotImplementedError
