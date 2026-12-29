[28 · Consuming APIs](../28_consuming_apis/README.md) · [Syllabus](../../README.md#syllabus) · [30 · Conclusions and final project](../30_conclusions_and_final_project/README.md)

# 29 · Building APIs

**Endpoints, methods and responses**

Define the contract first. GET /status returns a JSON object with status 200. Unknown routes return 404 and unsupported methods on known routes return 405. WSGI connects the logic to a local server.

## Predict the output

```python
import json
from http import HTTPStatus

print(HTTPStatus(200).phrase, json.dumps({"ok": True}))
```

<details>
<summary>Check your prediction</summary>

```text
OK {"ok": true}
```

</details>

## Daily challenge

Return a status and dictionary pair. GET /status returns 200 and {"ok": True}. Use 404 for an unknown path and 405 for an unsupported method, both with empty dictionaries.

[challenges/d29.py](../../challenges/d29.py)

```python
def route(method, path): ...
```

<details>
<summary>Show a hint</summary>

Check the path first and then the method.

</details>

```bash
python3 study.py 29
```

[Tests](../../tests/d29.py) · [Solution](../../solutions/d29.py)

## Review

Why return a dictionary before serializing?

<details>
<summary>Answer</summary>

The logic can be tested offline. The HTTP adapter handles encoding and headers.

</details>

[Local server](server.py) · From the course directory run `python3 days/29_building_apis/server.py` and visit http://127.0.0.1:8080/status. The default uses the reference. Add `--practice` to run your own code. Stop with Ctrl+C.

**Optional practice** · [38 · Asynchronous concurrency](../38_asynchronous_concurrency/README.md)

---

[28 · Consuming APIs](../28_consuming_apis/README.md) · [Syllabus](../../README.md#syllabus) · [30 · Conclusions and final project](../30_conclusions_and_final_project/README.md)
