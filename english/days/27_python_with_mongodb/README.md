[26 · Python web development](../26_python_web_development/README.md) · [Syllabus](../../README.md#syllabus) · [28 · Consuming APIs](../28_consuming_apis/README.md)

# 27 · Python with MongoDB

**Documents, collections and queries**

MongoDB groups documents into collections. PyMongo represents a document as a dictionary. `find` takes a filter and projection and returns a cursor. Practice with a simulated collection. For a database of your own install `python -m pip install pymongo` and use a test collection.

## Predict the output

```python
from unittest.mock import Mock

collection = Mock()
collection.find.return_value = iter([{"name": "Ada"}])
rows = collection.find({"active": True}, {"name": 1, "_id": 0})
print(list(rows))
```

<details>
<summary>Check your prediction</summary>

```text
[{'name': 'Ada'}]
```

</details>

## Daily challenge

Find documents with active equal to True. Project only name, exclude _id and return names in cursor order.

[challenges/d27.py](../../challenges/d27.py)

```python
def active(collection): ...
```

<details>
<summary>Show a hint</summary>

Call collection.find with two dictionaries and iterate over the cursor once.

</details>

```bash
python3 study.py 27
```

[Tests](../../tests/d27.py) · [Solution](../../solutions/d27.py)

## Review

What does the test double verify?

<details>
<summary>Answer</summary>

The query sent and cursor handling. Server behavior needs an integration test with MongoDB.

</details>

**Optional practice** · [36 · SQLite parameters](../36_sqlite_parameters/README.md)

## Optional local integration

With MongoDB running locally and PyMongo installed, pass an existing collection to the same function. The query only reads data.

```python
from pymongo import MongoClient
from challenges.d27 import active

with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000) as client:
    print(active(client["course"]["users"]))
```

---

[26 · Python web development](../26_python_web_development/README.md) · [Syllabus](../../README.md#syllabus) · [28 · Consuming APIs](../28_consuming_apis/README.md)
