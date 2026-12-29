import json
import sys
from http import HTTPStatus
from pathlib import Path
from wsgiref.simple_server import make_server

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
if "--practice" in sys.argv:
    from challenges.d29 import route
else:
    from solutions.d29 import route


def app(env, start_response):
    status, data = route(env["REQUEST_METHOD"], env["PATH_INFO"])
    headers = [("Content-Type", "application/json")]
    if status == 405:
        headers.append(("Allow", "GET"))
    start_response(f"{status} {HTTPStatus(status).phrase}", headers)
    return [json.dumps(data).encode()]


if __name__ == "__main__":
    with make_server("127.0.0.1", 8080, app) as server:
        server.serve_forever()
