def route(method, path):
    if path != "/status":
        return 404, {}
    if method != "GET":
        return 405, {}
    return 200, {"ok": True}
