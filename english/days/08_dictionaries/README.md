[07 · Sets](../07_sets/README.md) · [Syllabus](../../README.md#syllabus) · [09 · Conditionals](../09_conditionals/README.md)

# 08 · Dictionaries

**Keys, values and safe lookups**

Dictionaries map unique keys to values in insertion order. `d[k] = v` updates an entry. `for k, v in d.items():` visits pairs. `k in d` checks keys.

## Practice · Dictionaries and absence

**How do you distinguish a missing key from an explicit value?**

A preference can be unspecified, disabled with None or set to text. Indexing is useful when absence violates a contract. The get method supplies an alternative for missing keys without modifying the dictionary.

## Predict the output

Compare get with Java getOrDefault and PHP’s null coalescing operator. What happens to an explicit null?

```python
print({"x": None}.get("x", 5), {}.get("x", 5))
```

<details>
<summary>Check your prediction</summary>

```text
None 5
```

</details>

## Worked example

```python
missing = object()
for profile in ({}, {"language": None}, {"language": "ca"}):
    value = profile.get("language", missing)
    print("inherit" if value is missing else value)
```

Output

```text
inherit
None
ca
```

A fresh object is a unique sentinel. Use it when absence needs separate handling. A fixed fallback can go directly into get. That argument is evaluated even when the key exists.

## Today's challenge

Read the lang key. Default to "en" only when missing.

Complete this definition in [challenges/d08.py](../../challenges/d08.py).

```python
def language(profile): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d08 import language

print(language({"lang": None}))
```

Expected output

```text
None
```

<details>
<summary>Show a hint</summary>

Check how your code handles an empty string.

</details>

```bash
python3 study.py 8
```

[Test cases](../../tests/d08.py) · [Reference solution](../../solutions/d08.py)



## Recall without looking

When would adding or "en" change a preference?

<details>
<summary>Check your answer</summary>

It would replace explicit None and empty strings, among other falsy values.

</details>

**Go further.** Search user, team and system preferences in order. Stop at the first key present even when its value is None.

[Python documentation](https://docs.python.org/3/library/stdtypes.html#dict.get)

---

[07 · Sets](../07_sets/README.md) · [Syllabus](../../README.md#syllabus) · [09 · Conditionals](../09_conditionals/README.md)
