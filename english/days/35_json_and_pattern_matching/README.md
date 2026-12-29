[34 · CSV and money](../34_csv_and_money/README.md) · [Syllabus](../../README.md#syllabus) · [36 · SQLite parameters](../36_sqlite_parameters/README.md)

# 35 · JSON and pattern matching

**How do you dispatch JSON events?**

Separate syntax from structure. First json.loads converts text to Python values. Then match selects the first matching case. Literals require specific values and a string class pattern captures a string.

## Predict the output

Compare JSON.parse and json_decode. Observe Python's representation of null and booleans.

```python
import json

print(json.loads("[null,true,0]"))
```

<details>
<summary>Check your prediction</summary>

```text
[None, True, 0]
```

</details>

## Worked example

```python
import json


def label(text):
    match json.loads(text):
        case {"action": "open", "path": str(r)} if r:
            return r
        case _:
            return "unknown"


print(label('{"action":"open","path":"/start","id":9}'))
print(label('{"action":"open","path":3}'))
```

Output

```text
/start
unknown
```

The guard runs after extracting the path. Additional dictionary keys are accepted. The wildcard handles other valid documents. Broken syntax fails before pattern matching starts.

## Today's challenge

For a JSON object with type "signup" and a string name, return the name. Return None for other valid shapes and propagate syntax errors.

Complete this definition in [challenges/d35.py](../../challenges/d35.py).

```python
def event(text): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d35 import event

print(event('{"type": "signup", "name": "Ada"}'))
```

Expected output

```text
Ada
```

<details>
<summary>Show a hint</summary>

Any string name is valid, including the empty string. Decide whether you need the guard.

</details>

```bash
python3 study.py 35
```

[Test cases](../../tests/d35.py) · [Reference solution](../../solutions/d35.py)



## Recall without looking

Are JSON null and truncated JSON equivalent?

<details>
<summary>Check your answer</summary>

Null is valid and becomes None. Truncation can raise JSONDecodeError, a subclass of ValueError.

</details>

**Go further.** Handle removal events with exact integer IDs while rejecting booleans.

[Python documentation](https://docs.python.org/3/reference/compound_stmts.html#the-match-statement)

---

[34 · CSV and money](../34_csv_and_money/README.md) · [Syllabus](../../README.md#syllabus) · [36 · SQLite parameters](../36_sqlite_parameters/README.md)
