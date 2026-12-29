[17 · Exception handling](../17_exception_handling/README.md) · [Syllabus](../../README.md#syllabus) · [19 · File handling](../19_file_handling/README.md)

# 18 · Regular expressions

**Patterns, search and validation**

In `re`, `search` finds the first match, `findall` collects all matches and `sub` replaces them. Raw strings preserve pattern backslashes. Choose `fullmatch` to validate a complete field.

## Practice · Whole-string regex validation

**Does your pattern validate the whole identifier?**

Use search for extraction and fullmatch to validate an entire field. A match object or None can be converted to a boolean. Decide exactly which alphabet the contract accepts.

## Predict the output

Java matches also consumes the entire string. Is one matching initial letter enough?

```python
import re

print(bool(re.fullmatch(r"[a-z]+", "a1")))
```

<details>
<summary>Check your prediction</summary>

```text
False
```

</details>

## Worked example

```python
import re

for item in ("42", "ref42", "４２"):
    found = re.search(r"\d{2}", item)
    valid = re.fullmatch(r"[0-9]{2}", item)
    print(item, bool(found), bool(valid))
```

Output

```text
42 True True
ref42 True False
４２ True False
```

Full-width digits count as Unicode digits. An ASCII-only consumer may reject them. Brackets describe a character class and braces specify repetitions of the preceding element.

## Today's challenge

Accept exactly two ASCII capitals, a hyphen and three ASCII digits. Return a boolean.

Complete this definition in [challenges/d18.py](../../challenges/d18.py).

```python
def ticket(text): ...
```

Try this from the `english/` directory after implementing the challenge.

```python
from challenges.d18 import ticket

print(ticket("AB-007"))
```

Expected output

```text
True
```

<details>
<summary>Show a hint</summary>

Place the hyphen outside the character classes. Count letters and digits separately.

</details>

```bash
python3 study.py 18
```

[Test cases](../../tests/d18.py) · [Reference solution](../../solutions/d18.py)



## Recall without looking

What happens with a trailing newline?

<details>
<summary>Check your answer</summary>

The newline remains unmatched and fullmatch rejects the input.

</details>

**Go further.** Capture prefix and digits in named groups. Preserve leading zeros.

[Python documentation](https://docs.python.org/3/library/re.html#re.fullmatch)

---

[17 · Exception handling](../17_exception_handling/README.md) · [Syllabus](../../README.md#syllabus) · [19 · File handling](../19_file_handling/README.md)
