[27 · Python with MongoDB](../27_python_with_mongodb/README.md) · [Syllabus](../../README.md#syllabus) · [29 · Building APIs](../29_building_apis/README.md)

# 28 · Consuming APIs

**Requests, HTTP status and JSON**

A client sends GET to read a resource. Check the status before parsing the body. A 200 may contain JSON, a 204 has no body and a 404 indicates absence. Separate transport and decoding for offline tests.

## Predict the output

```python
import json
from urllib.request import Request

request = Request("https://example.org/items", headers={"Accept": "application/json"})
print(request.get_method(), json.loads('{"items":[1,2]}'))
```

<details>
<summary>Check your prediction</summary>

```text
GET {'items': [1, 2]}
```

</details>

## Daily challenge

Return decoded JSON for 200, None for 204 and raise ValueError for other statuses.

[challenges/d28.py](../../challenges/d28.py)

```python
def decode(status, body): ...
```

<details>
<summary>Show a hint</summary>

Branch on status before calling json.loads.

</details>

```bash
python3 study.py 28
```

[Tests](../../tests/d28.py) · [Solution](../../solutions/d28.py)

## Review

Does constructing Request send it?

<details>
<summary>Answer</summary>

No. The example parses a local response. For live requests use urlopen with a timeout and handle HTTPError.

</details>

**Optional practice** · [35 · JSON and pattern matching](../35_json_and_pattern_matching/README.md)

---

[27 · Python with MongoDB](../27_python_with_mongodb/README.md) · [Syllabus](../../README.md#syllabus) · [29 · Building APIs](../29_building_apis/README.md)
